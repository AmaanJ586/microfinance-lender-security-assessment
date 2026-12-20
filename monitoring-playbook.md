cat <<'EOF' > monitoring-playbook.md
# Monitoring Playbook – Microfinance Lending Platform (Task 6)

**Scope:** Local staging verification only (`http://127.0.0.1:5000`, synthetic sample data). Written for the four-developer team.

## Alert Rules & Replay Verification
All rules emit JSON lines to `app/alerts.log`:

| Rule ID | Signal | Trigger in `app/app.py` | Replay Check |
| --- | --- | --- | --- |
| `ALERT-01` | `UNAUTH_BORROWER_ACCESS` | `has_valid_session()` missing `user_id` on `/borrowers` or `/borrower/<id>` | `curl -i -s http://127.0.0.1:5000/borrower/1` (`302` -> `/login`) |
| `ALERT-02` | `SESSION_NONCE_REPLAY` | `has_valid_session()` missing/mismatched `session_nonce` | Replay old cookie on `/borrowers` (`302` -> `/login`) |
| `ALERT-03` | `AUTH_INPUT_PROBE` | `_has_probe_marker()` on `/login` or `/reset-password` | `POST /login` with `admin' OR 1=1--` |
| `ALERT-04` | `MISSING_API_PROBE` | `handle_404()` for `/api/*` | `curl -i -s http://127.0.0.1:5000/api/borrowers` (`404`) |

## KPIs to Watch
1. **Unauthorized Borrower Access Rate (`ALERT-01` / hour):** Target `0` outside scans; investigate any burst from one IP.
2. **Stale/Replayed Session Count (`ALERT-02` / day):** Target `0` post-rotation; any hit after a reset triggers containment.
3. **Malformed Auth/API Probe Rate (`ALERT-03` + `ALERT-04` / hour):** Confirm `0` HTTP `500` responses; throttle repeat sources.
4. **Mean Time to Revoke (MTTR-Session):** Target `< 15m` from alert to `sqlite3 app/lending_lab.db "UPDATE users SET session_nonce = NULL;"`.

## Alert Procedures
- **`ALERT-01` / `ALERT-02`:** Confirm `302` redirect (no `200` leak), inspect `app/alerts.log` for source IP/user, and follow `incident-runbook.md` Section 3 if repeated or paired with `200 OK`.
- **`ALERT-03`:** Verify parameterized SQL queries and Jinja2 auto-escaping are intact; block abusive IP at reverse proxy if sustained.
- **`ALERT-04`:** Confirm no accidental `/api/*` route was exposed; log path and check for automated enumeration.
EOF