# Scope and Authorisation Statement – Microfinance Lending Platform (Staging Lab)

**Date:** 2026-12-17 (Issued prior to any security testing)
**Assessor / Intern:** Amaan Jahangir
**Engagement / Reference:** Ezitech – Security Assessment of a Microfinance Lending Platform (Case Study CS-501)
**Target Environment:** Local staging copy only (`http://127.0.0.1:5000`, SQLite database `app/lending_lab.db`)
**Data Policy:** Synthetic / generated sample data only. No real borrower records, national identity numbers, bank details, or production systems exist or are used in this lab.

## 1. Authorised Target (In Scope)
- Only the locally built staging web application running on the assessor's own machine (`127.0.0.1` / `localhost`) with synthetic sample data.
- Five core application flows in the staging copy:
  1. Registration
  2. Login
  3. Password reset
  4. Logout
  5. Borrower record page

## 2. Rules of Engagement
- Every test, script, and verification check runs strictly inside this isolated local lab (`127.0.0.1`).
- Only generated sample borrower records are loaded and queried.
- All findings, fixes, runbooks, and monitoring guidance are written to support a four-developer engineering team.

## 3. Out of Bounds
- **External or production targets:** Any external domain, IP address, cloud service, third-party API, or live/production microfinance system is strictly out of bounds.
- **Real personal or financial data:** Real national IDs, bank account numbers, real customer PII, or external leaked datasets are strictly prohibited.
- **Destructive actions outside the lab:** Commands or scripts that modify, scan, or disrupt anything outside the project directory on `127.0.0.1` are strictly out of bounds.