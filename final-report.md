cat <<'EOF' > final-report.md
# Final Security Assessment Report – Microfinance Lending Platform (Task 6)

## Executive Summary
This assessment evaluated the isolated local staging copy (`http://127.0.0.1:5000`) using synthetic sample data only; no real borrowers, external targets, or production systems were touched. Two high-impact access/session issues were confirmed and remediated in `app/app.py`, input/API probes showed no exploitable injection in the current build, and lightweight JSON alert rules were added to `app/alerts.log`. Before production release, the four-developer team must inject a strong `LAB_SECRET_KEY`, keep `app/alerts.log` and `app/lending_lab.db` out of Git, and add rate limiting plus out-of-band password resets.

## Ranked Findings Summary
| Rank | Finding | Attacker Gain | Status & Fix |
| --- | --- | --- | --- |
| 1 | Unauthenticated borrower record access (`/borrower/<id>`, `/borrowers`) | Read synthetic borrower IDs, bank accounts, loans | Fixed via `has_valid_session()` (`302` -> `/login`) |
| 2 | Post-logout session cookie replay | Reuse captured session after logout/reset | Fixed via `session_nonce` rotation & revocation |
| 3 | Auth/API input probes & missing `/api/borrowers` | None reproduced (`404` / no SQLi or XSS) | Verified; monitored by `ALERT-03` & `ALERT-04` |
| 4 | Local `LAB_SECRET_KEY` fallback & seeded demo user | Forged cookies if env var unset in prod | Accepted for lab; required env rotation before prod |

## Handover Links
- Remediation Guide: [remediation-guide.md](remediation-guide.md)
- Incident Runbook: [incident-runbook.md](incident-runbook.md)
- Monitoring Playbook: [monitoring-playbook.md](monitoring-playbook.md)
EOF