# Incident Response Runbook – Microfinance Lending Platform (Task 5)

**Scope & Lab Boundary:** Rehearsed strictly against the local staging copy (`http://127.0.0.1:5000`) using synthetic sample data only. No real borrowers, external hosts, or production systems are involved.

## 1. Roles & Escalation (4-Developer Team)
- **Incident Commander (IC) — Lead Backend Dev:** Owns severity calls, containment approval, and recovery sign-off.
- **Comms & Board Lead — Product / Engineering Manager:** Drafts board/regulator updates and tracks borrower-impact facts.
- **Evidence & Forensics Lead — Dev B (Auth/DB):** Freezes logs, snapshots SQLite/DB state, and computes SHA-256 hashes.
- **Containment & Patch Lead — Dev C/D (App/Infra):** Revokes sessions, rotates `LAB_SECRET_KEY` / credentials, and ships hotfixes.

## 2. Detection & Triage
1. Confirm trigger: unauthorized `200 OK` on `/borrowers` or `/borrower/<id>`, anomalous login/reset bursts, or replayed post-logout cookie.
2. **Decision Point (SEV-1 vs SEV-2):** If national IDs, bank accounts, or repayment histories may have been exposed—or auth bypass/cookie replay succeeds—declare **SEV-1** and move immediately to Containment.

## 3. Containment
1. Revoke all active sessions in SQLite before restarting the app:
   ```bash
   sqlite3 app/lending_lab.db "UPDATE users SET session_nonce = NULL;"
   ```
2. Block offending source IP/token at reverse proxy or stop the affected process (`py app/app.py`) if active exfiltration is suspected.
3. **Decision Point:** Keep service offline until `has_valid_session()` and `borrower_detail()` guards are verified.

## 4. Evidence Handling & Preservation
1. Capture exact reproduction commands and HTTP headers/bodies before mutating app code.
2. Copy `app/lending_lab.db` and server console logs to an isolated evidence folder (do not commit raw dumps or live cookies to Git).
3. Record SHA-256 hashes (`sha256sum`) and UTC timestamps for every preserved artifact, and keep `rehearsal/` in `.gitignore`.

## 5. Communications (Internal & Board)
- **Within 1 hour (Internal):** Notify IC, Comms Lead, and all 4 developers with confirmed vs. unconfirmed facts.
- **Board / Executive Brief (Facts Only):**
  - What happened & current status (contained / investigating).
  - Borrower impact (count of affected accounts—or confirmed `0` synthetic-only in lab).
  - Immediate actions taken (session revocation, key rotation, patch status).
  - Next update timestamp (avoid speculation or blame).

## 6. Recovery & Verification
1. Deploy minimal fix in `app/app.py`, restart from README steps, and re-seed/verify schema (`ensure_session_nonce_column()`).
2. Re-run `curl` checks (`GET /borrower/1` -> `302`, replayed cookie on `/borrowers` -> `302`).
3. Monitor for 24 hours and schedule post-incident retrospective.


## Appendix A: Rehearsal Log
| Step | Action Taken | Start–End (UTC) | Duration | Evidence Captured |
| --- | --- | --- | --- | --- |
| 1 | Detection & drill start timestamp | `08:19:03–08:19:03` | `<1m` | `.rehearsal/drill_start.txt` (`53d2003245750dafe2d0ec6c9bea55d5dceb5c58b9e3e429896f47ff16b36346`) |
| 2 | Containment & access check (`GET /borrower/1`) | `08:19:03–08:20:11` | `~1m 08s` | `.rehearsal/borrower1_check.txt` (`56004c4f1ad64ab0b220ca0fb4cd6eaa9fd59c9d7cd68ebd4f973eb98086159f`, `302 FOUND` -> `/login`) |
| 3 | Replay simulation (`GET /borrowers` with cookie) | `08:20:11–08:20:36` | `~25s` | `.rehearsal/replay_check.txt` (`4345566ffbddc24bbb04e8bde0159c5e7cd498366e280d385fbed4c7bd287274`, `302 FOUND` -> `/login`) |
| 4 | Evidence hashing & board-brief review | `08:20:36–08:21:30` | `~1m` | `.rehearsal/SHA256SUMS` |
| 5 | Recovery & runbook gap updates | `08:21:30–08:23:00` | `~1.5m` | Updated `incident-runbook.md` |

## Appendix B: Gaps Found in Rehearsal & Fixes Applied
1. **Missing bulk session-revocation command:** Added the exact `sqlite3 app/lending_lab.db "UPDATE users SET session_nonce = NULL;"` step in Section 3.
2. **Missing checksum & ignore guidance:** Added `sha256sum` capture and `.rehearsal/` gitignore guidance in Section 4.