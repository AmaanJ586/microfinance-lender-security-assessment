import json
import logging
import os
import secrets
import sqlite3
from flask import Flask, g, redirect, render_template_string, request, session, url_for
from werkzeug.security import check_password_hash, generate_password_hash

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "lending_lab.db")
ALERT_LOG_PATH = os.path.join(BASE_DIR, "alerts.log")

app = Flask(__name__)
app.secret_key = os.environ.get("LAB_SECRET_KEY", "lab-dev-secret-change-me")

alert_logger = logging.getLogger("lab_alerts")
if not alert_logger.handlers:
    alert_logger.setLevel(logging.INFO)
    fh = logging.FileHandler(ALERT_LOG_PATH, encoding="utf-8")
    fh.setFormatter(logging.Formatter("%(message)s"))
    alert_logger.addHandler(fh)


def emit_alert(rule_id, severity, reason):
    payload = {
        "rule": rule_id,
        "severity": severity,
        "path": request.path,
        "method": request.method,
        "remote_addr": request.remote_addr,
        "reason": reason,
    }
    alert_logger.info(json.dumps(payload))


def _has_probe_marker(value):
    lowered = (value or "").lower()
    return any(token in lowered for token in ("'", " or ", "--", "<script", "onerror="))


LAYOUT = """
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <title>{{ title }} | Microfinance Staging Lab</title>
  <style>
    body { font-family: Arial, sans-serif; max-width: 820px; margin: 2rem auto; padding: 0 1rem; line-height: 1.5; }
    nav { display: flex; gap: 1rem; padding-bottom: 0.75rem; border-bottom: 1px solid #ccc; margin-bottom: 1.5rem; flex-wrap: wrap; }
    .banner { background: #fff8e6; border: 1px solid #e0b400; padding: 0.6rem 0.9rem; margin-bottom: 1.2rem; font-size: 0.9rem; }
    .msg { padding: 0.6rem 0.9rem; margin-bottom: 1rem; border-radius: 4px; }
    .ok { background: #e8f7ee; border: 1px solid #2e8540; }
    .err { background: #fdecea; border: 1px solid #b52b27; }
    form { display: flex; flex-direction: column; gap: 0.6rem; max-width: 420px; }
    input, button { padding: 0.5rem; font-size: 1rem; }
    table { width: 100%; border-collapse: collapse; margin-top: 1rem; }
    th, td { border: 1px solid #ddd; padding: 0.5rem; text-align: left; }
    code { background: #f4f4f4; padding: 0.1rem 0.3rem; }
  </style>
</head>
<body>
  <div class="banner">
    <strong>Lab Notice:</strong> Isolated local staging copy (<code>127.0.0.1</code>) using synthetic sample data only. No real borrowers or production systems.
  </div>
  <nav>
    <a href="{{ url_for('borrowers_list') }}">Borrower Records</a>
    {% if session.get('user_id') %}
      <span>Signed in as <strong>{{ session.get('username') }}</strong></span>
      <a href="{{ url_for('logout') }}">Logout</a>
    {% else %}
      <a href="{{ url_for('login') }}">Login</a>
      <a href="{{ url_for('register') }}">Register</a>
    {% endif %}
    <a href="{{ url_for('reset_password') }}">Reset Password</a>
  </nav>
  {% if message %}
    <div class="msg {{ 'err' if is_error else 'ok' }}">{{ message }}</div>
  {% endif %}
  {{ body | safe }}
</body>
</html>
"""


def get_db():
    if "db" not in g:
        g.db = sqlite3.connect(DB_PATH)
        g.db.row_factory = sqlite3.Row
    return g.db


@app.teardown_appcontext
def close_db(error):
    db = g.pop("db", None)
    if db is not None:
        db.close()


def ensure_session_nonce_column(db):
    cols = {r[1] for r in db.execute("PRAGMA table_info(users)").fetchall()}
    if "session_nonce" not in cols:
        db.execute("ALTER TABLE users ADD COLUMN session_nonce TEXT")
        db.commit()


def has_valid_session():
    user_id = session.get("user_id")
    nonce = session.get("session_nonce")
    if not user_id:
        emit_alert("ALERT-01", "HIGH", "Unauthenticated access attempt to protected borrower route")
        return False
    if not nonce:
        emit_alert("ALERT-02", "HIGH", "Session cookie missing nonce")
        return False

    db = get_db()
    ensure_session_nonce_column(db)
    row = db.execute(
        "SELECT session_nonce FROM users WHERE id = ?", (user_id,)
    ).fetchone()
    if not row or not row["session_nonce"] or row["session_nonce"] != nonce:
        emit_alert("ALERT-02", "HIGH", "Stale or replayed session cookie rejected")
        session.clear()
        return False
    return True


def init_db():
    db = sqlite3.connect(DB_PATH)
    db.executescript(
        """
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL,
            reset_token TEXT,
            session_nonce TEXT
        );

        CREATE TABLE IF NOT EXISTS borrowers (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            full_name TEXT NOT NULL,
            sample_national_id TEXT NOT NULL,
            sample_bank_account TEXT NOT NULL,
            loan_amount INTEGER NOT NULL,
            repayment_status TEXT NOT NULL,
            notes TEXT NOT NULL
        );
        """
    )
    ensure_session_nonce_column(db)
    existing_user = db.execute("SELECT id FROM users WHERE username = ?", ("officer_demo",)).fetchone()
    if not existing_user:
        db.execute(
            "INSERT INTO users (username, password_hash) VALUES (?, ?)",
            ("officer_demo", generate_password_hash("SamplePass123!")),
        )
    db.commit()
    db.close()


def render_page(title, body_html, message=None, is_error=False):
    rendered_body = render_template_string(body_html)
    return render_template_string(
        LAYOUT,
        title=title,
        body=rendered_body,
        message=message,
        is_error=is_error,
    )


@app.errorhandler(404)
def handle_404(error):
    if request.path.startswith("/api/"):
        emit_alert("ALERT-04", "LOW", "Probe against non-existent API endpoint")
    return render_page("Not Found", "<h1>Not Found</h1>", message="Page not found.", is_error=True), 404


@app.route("/")
def index():
    if has_valid_session():
        return redirect(url_for("borrowers_list"))
    return redirect(url_for("login"))


@app.route("/register", methods=["GET", "POST"])
def register():
    message = None
    is_error = False
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")
        if not username or not password:
            message = "Username and password are required."
            is_error = True
        else:
            db = get_db()
            try:
                db.execute(
                    "INSERT INTO users (username, password_hash) VALUES (?, ?)",
                    (username, generate_password_hash(password)),
                )
                db.commit()
                return redirect(url_for("login", registered="1"))
            except sqlite3.IntegrityError:
                message = "That username already exists in the lab database."
                is_error = True

    form_html = """
    <h1>Register</h1>
    <form method="post">
      <label>Username <input type="text" name="username" required></label>
      <label>Password <input type="password" name="password" required></label>
      <button type="submit">Create Account</button>
    </form>
    """
    return render_page("Register", form_html, message=message, is_error=is_error)


@app.route("/login", methods=["GET", "POST"])
def login():
    message = "Registration complete. Please log in." if request.args.get("registered") == "1" else None
    is_error = False
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")
        if _has_probe_marker(username):
            emit_alert("ALERT-03", "MEDIUM", "SQLi/XSS probe marker in login username")
        db = get_db()
        ensure_session_nonce_column(db)
        user = db.execute(
            "SELECT id, username, password_hash FROM users WHERE username = ?",
            (username,),
        ).fetchone()
        if user and check_password_hash(user["password_hash"], password):
            nonce = secrets.token_hex(16)
            db.execute("UPDATE users SET session_nonce = ? WHERE id = ?", (nonce, user["id"]))
            db.commit()
            session.clear()
            session["user_id"] = user["id"]
            session["username"] = user["username"]
            session["session_nonce"] = nonce
            return redirect(url_for("borrowers_list"))
        message = "Invalid username or password."
        is_error = True

    form_html = """
    <h1>Login</h1>
    <p>Sample loan officer account: <code>officer_demo</code> / <code>SamplePass123!</code></p>
    <form method="post">
      <label>Username <input type="text" name="username" required></label>
      <label>Password <input type="password" name="password" required></label>
      <button type="submit">Log In</button>
    </form>
    """
    return render_page("Login", form_html, message=message, is_error=is_error)


@app.route("/reset-password", methods=["GET", "POST"])
def reset_password():
    message = None
    is_error = False

    if request.method == "POST":
        action = request.form.get("action", "request_token")
        username = request.form.get("username", "").strip()
        if _has_probe_marker(username) or _has_probe_marker(request.form.get("token", "")):
            emit_alert("ALERT-03", "MEDIUM", "Probe marker in password reset input")
        db = get_db()
        user = db.execute("SELECT id, username FROM users WHERE username = ?", (username,)).fetchone()

        if action == "request_token":
            if user:
                issued_token = secrets.token_urlsafe(12)
                db.execute("UPDATE users SET reset_token = ? WHERE id = ?", (issued_token, user["id"]))
                db.commit()
                message = f"Sample lab reset token generated for {username}: {issued_token}"
            else:
                message = "If that account exists in the lab, a reset token was generated."
        elif action == "apply_reset":
            token = request.form.get("token", "").strip()
            new_password = request.form.get("new_password", "")
            matched = db.execute(
                "SELECT id FROM users WHERE username = ? AND reset_token = ? AND reset_token IS NOT NULL",
                (username, token),
            ).fetchone()
            if matched and new_password:
                db.execute(
                    "UPDATE users SET password_hash = ?, reset_token = NULL, session_nonce = NULL WHERE id = ?",
                    (generate_password_hash(new_password), matched["id"]),
                )
                db.commit()
                message = "Password updated in lab database. You can now log in."
            else:
                message = "Invalid username, reset token, or password."
                is_error = True

    form_html = """
    <h1>Reset Password</h1>
    <h2>Step 1: Request Lab Reset Token</h2>
    <form method="post">
      <input type="hidden" name="action" value="request_token">
      <label>Username <input type="text" name="username" required></label>
      <button type="submit">Generate Sample Reset Token</button>
    </form>
    <h2>Step 2: Apply Reset Token</h2>
    <form method="post">
      <input type="hidden" name="action" value="apply_reset">
      <label>Username <input type="text" name="username" required></label>
      <label>Reset Token <input type="text" name="token" required></label>
      <label>New Password <input type="password" name="new_password" required></label>
      <button type="submit">Update Password</button>
    </form>
    """
    return render_page("Reset Password", form_html, message=message, is_error=is_error)


@app.route("/logout")
def logout():
    user_id = session.get("user_id")
    if user_id:
        db = get_db()
        ensure_session_nonce_column(db)
        db.execute("UPDATE users SET session_nonce = NULL WHERE id = ?", (user_id,))
        db.commit()
    session.clear()
    return redirect(url_for("login"))


@app.route("/borrowers")
def borrowers_list():
    if not has_valid_session():
        return redirect(url_for("login"))
    db = get_db()
    rows = db.execute(
        "SELECT id, full_name, sample_national_id, loan_amount, repayment_status FROM borrowers ORDER BY id"
    ).fetchall()
    table_rows = "".join(
        f"<tr><td><a href='/borrower/{r['id']}'>{r['id']}</a></td>"
        f"<td>{r['full_name']}</td>"
        f"<td>{r['sample_national_id']}</td>"
        f"<td>${r['loan_amount']}</td>"
        f"<td>{r['repayment_status']}</td></tr>"
        for r in rows
    )
    body_html = f"""
    <h1>Sample Borrower Records</h1>
    <p>All entries below are synthetic sample data generated for local staging tests.</p>
    <table>
      <thead>
        <tr><th>ID</th><th>Name</th><th>Sample ID</th><th>Loan</th><th>Repayment</th></tr>
      </thead>
      <tbody>{table_rows}</tbody>
    </table>
    """
    return render_page("Borrower Records", body_html)


@app.route("/borrower/<int:borrower_id>")
def borrower_detail(borrower_id):
    if not has_valid_session():
        return redirect(url_for("login"))

    db = get_db()
    row = db.execute(
        "SELECT id, full_name, sample_national_id, sample_bank_account, loan_amount, repayment_status, notes "
        "FROM borrowers WHERE id = ?",
        (borrower_id,),
    ).fetchone()
    if not row:
        return render_page("Not Found", "<h1>Borrower Record Not Found</h1>", message="Record not found.", is_error=True), 404

    body_html = f"""
    <h1>Borrower Record #{row['id']}</h1>
    <p><strong>Full Name (Sample):</strong> {row['full_name']}</p>
    <p><strong>Sample National ID:</strong> {row['sample_national_id']}</p>
    <p><strong>Sample Bank Account:</strong> {row['sample_bank_account']}</p>
    <p><strong>Loan Amount (Sample):</strong> ${row['loan_amount']}</p>
    <p><strong>Repayment Status:</strong> {row['repayment_status']}</p>
    <p><strong>Notes:</strong> {row['notes']}</p>
    <p><a href="{{ url_for('borrowers_list') }}">Back to all sample borrowers</a></p>
    """
    return render_page(f"Borrower #{row['id']}", body_html)


if __name__ == "__main__":
    init_db()
    app.run(host="127.0.0.1", port=5000, debug=False)