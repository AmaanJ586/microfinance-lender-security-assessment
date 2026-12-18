# Remediation Guide – Microfinance Lending Platform Staging Lab (Task 4)

All verification in this guide was performed strictly against the local staging copy (`http://127.0.0.1:5000`) using synthetic sample data only. No real borrowers or production systems were touched.

---

## 1. Rank 1: Unauthenticated Direct Object Access (`/borrower/<id>` and `/borrowers`)
- **Finding:** Unauthenticated callers could read synthetic borrower records (including sample national IDs, bank accounts, loan amounts, and repayment status) directly via `GET /borrower/<id>`.
- **File & Functions Changed:** `app/app.py` — `borrowers_list()`, `borrower_detail()`, and `has_valid_session()`.
- **Change Made:** Added `has_valid_session()` checks at the entry of both `borrowers_list()` and `borrower_detail()` to redirect unauthenticated requests to `/login`.
- **Verification (`curl -i -s http://127.0.0.1:5000/borrower/1`):**
  - **Before:** `HTTP/1.1 200 OK` returning synthetic borrower record `#1` (`Amina Tariq (Sample)`).
  - **After:** `HTTP/1.1 302 FOUND` with `Location: /login`.

## 2. Rank 2: Post-Logout Session Cookie Replay (`/logout` -> `/borrowers`)
- **Finding:** A captured Flask session cookie could still be replayed against `/borrowers` after `/logout` cleared the browser cookie.
- **File & Functions Changed:** `app/app.py` — `ensure_session_nonce_column()`, `has_valid_session()`, `login()`, `reset_password()`, `logout()`, `borrowers_list()`, and `borrower_detail()`.
- **Change Made:** Added a per-user `session_nonce` column to `users`, issued a fresh nonce on login, stored it in the session, checked it against SQLite in `has_valid_session()`, and cleared it (`NULL`) on `logout()` and password reset completion.
- **Verification (`curl -i -s -H "Cookie: session=..." http://127.0.0.1:5000/borrowers`):**
  - **Before:** `HTTP/1.1 200 OK` returning all 8 synthetic borrower rows as `test_officer`.
  - **After:** `HTTP/1.1 302 FOUND` with `Location: /login`.

## 3. Accepted / Not-Fixed Items & Rationale
- **Password Reset Token Output Observation (`/reset-password`):** No raw token exposure was reproduced in the captured `POST /reset-password` response (`If that account exists in the lab, a reset token was generated.`), and `reset_password()` already clears `reset_token = NULL` after a successful reset. Kept as-is to avoid unnecessary changes; for production, pair with out-of-band delivery and rate limiting.
- **Login SQLi Probe (`POST /login`):** Verified no auth bypass or SQL error leak with bound parameters in `login()`; no code change required beyond keeping parameterized queries in `register()` and `reset_password()`.
- **Password Reset XSS Probe (`POST /reset-password`):** Verified no raw `<script>` reflection; no code change required while Jinja2 auto-escaping remains active.
- **JSON API Route (`/api/borrowers`):** Confirmed `404 Not Found` (route does not exist in `app/app.py`); deferred adding an API endpoint because it is out of scope for the minimal staging fix.
- **Local `LAB_SECRET_KEY` Fallback & Seeded Demo Account:** Accepted for the local staging lab (`127.0.0.1`) with synthetic data only; before any production deployment, inject a strong `LAB_SECRET_KEY` environment variable and remove/ignore local `app/lending_lab.db` state.

---

## 4. README Startup Smoke Check
After saving `remediation-guide.md`, confirm the app still starts cleanly from the README steps:
1. `py scripts/seed_borrowers.py` (if re-seeding synthetic rows)
2. `py app/app.py` (listening on `127.0.0.1:5000`)
3. Verify `/login` renders `200 OK` and `/borrower/1` redirects `302 FOUND` to `/login`.