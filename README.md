# Microfinance Lending Platform – Staging Lab (Task 1)

**Scope & Authorization:** See [scope-and-authorization.md](scope-and-authorization.md) (dated `2026-12-17`, issued prior to any testing; names `http://127.0.0.1:5000` as the sole in-scope target and lists out-of-bounds actions).

**Findings Register (Task 2):** See [findings-register.md](findings-register.md) for findings ranked by what an attacker gains along with exact `curl` requests and responses.

**Remediation Guide (Task 4):** See [remediation-guide.md](remediation-guide.md) for the `app/app.py` fixes, before/after `curl` proof, and accepted-risk notes.

**Incident Runbook (Task 5):** See [incident-runbook.md](incident-runbook.md) for roles, containment steps, evidence handling, board communication, and the local staging.

**Monitoring Playbook (Task 6):** See [monitoring-playbook.md](monitoring-playbook.md) for alert rules, KPIs, and response procedures.

**Final Report (Task 6):** See [final-report.md](final-report.md) for the executive summary, ranked findings, and handover links.

**Demo Recording (2–3 min):** [microfinance-lender-security-assessment-demo.mp4](microfinance-lender-security-assessment-demo.mp4)

> **Synthetic Data & Lab Isolation Notice:** All data in this lab—including sample borrowers, national IDs, bank accounts, and user accounts—is **generated sample data only**. No real borrower records or production systems exist in this repository or environment, and all testing stays strictly within the local lab (`127.0.0.1`).

---

## Setup and Run Locally

1. Install dependencies:
```bash
pip install -r requirements.txt
```
2. Seed synthetic borrower records into the local SQLite database (`app/lending_lab.db`):
```bash
py scripts/seed_borrowers.py
```

3. Start the staging web application (bound strictly to `127.0.0.1:5000`):
```bash
py app/app.py
```

4. Open `http://127.0.0.1:5000` in your local browser to exercise the five core flows:
   
   - Registration (`/register`)
   - Login (`/login`) — seeded lab account: `officer_demo` / `SamplePass123!`
   - Password Reset (`/reset-password`)
   - Logout (`/logout`)
   - Borrower Record Page (`/borrowers` and `/borrower/<id>`)

## Proof of Localhost-Only Binding
**Command run while `app/app.py` is running:**
```bash
netstat -ano | grep 5000
```

Recorded output showing listening on `127.0.0.1:5000` only:
```
TCP    127.0.0.1:5000         0.0.0.0:0              LISTENING       21640
```

### Lab Boundary

- All Task 2 authentication, session, logout, and borrower record identifier tests were executed solely against the local staging copy (`http://127.0.0.1:5000`) using synthetic sample data only.
- No test or script in this repository targets any external system, cloud host, third-party API, or live/production microfinance platform.
- All records in `app/lending_lab.db` are synthetic placeholder entries created by `scripts/seed_borrowers.py`.