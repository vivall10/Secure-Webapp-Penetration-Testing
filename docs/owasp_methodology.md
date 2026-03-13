## OWASP-Based Testing Methodology – VulnBank

This project follows an **OWASP-aligned approach** to web application penetration testing. The goal is to demonstrate a structured, repeatable methodology, not just a collection of exploits.

### 1. Planning and Scope

- Define what is in scope:
  - VulnBank web application (`http://127.0.0.1:5000`) in a controlled lab.
  - No external systems or production data.
- Confirm:
  - Rules of engagement.
  - Time windows for testing.
  - Reporting expectations and deliverables.

### 2. Reconnaissance

Referenced in `pentest/reconnaissance.md`.

- Activities:
  - Map application endpoints via manual browsing and proxy history.
  - Fingerprint technologies (Flask, SQLite, session cookies).
  - Identify authentication flows and key forms (login, transfer, search).

OWASP alignment:

- Information Gathering (OTG-INFO-001 to OTG-INFO-010).

### 3. Vulnerability Scanning

Referenced in `pentest/vulnerability_scanning.md`.

- Activities:
  - Use intercepting proxy (Burp/ZAP) for manual tampering.
  - Apply targeted automated scripts for:
    - SQL injection (`scripts/sql_injection_test.py`).
    - XSS (`scripts/xss_test.py`).
    - Authentication weaknesses (`scripts/authentication_bypass_test.py`).

OWASP alignment:

- Input Validation Testing (OTG-INPVAL-001 to OTG-INPVAL-020).
- Authentication Testing (OTG-AUTHN-001 to OTG-AUTHN-010).
- Session Management Testing (OTG-SESS-001 to OTG-SESS-010).

### 4. Exploitation

Referenced in `pentest/exploitation.md`.

- Objectives:
  - Confirm the practical exploitability of identified weaknesses.
  - Demonstrate realistic attacker workflows, not just isolated payloads.
- Focus areas in this project:
  - SQL injection for authentication bypass.
  - Reflected and stored XSS vectors.
  - Weak authentication (default/master credentials, lack of rate limiting).
  - Business logic and input validation issues in transfer operations.

OWASP alignment:

- Business Logic Testing (OTG-BUSLOGIC-001 to OTG-BUSLOGIC-010).
- Authorization Testing (OTG-AUTHZ-001 to OTG-AUTHZ-010).

### 5. Post-Exploitation and Validation

- Confirm:
  - What data and actions are accessible after exploitation.
  - Whether privilege escalation or lateral movement is possible.
- In this training project:
  - Validate that an attacker can:
    - View balances and transaction histories.
    - Initiate transfers and manipulate balances.
    - Execute JavaScript in victim browsers.

### 6. Reporting

Referenced in `pentest/reporting.md` and `reports/`.

- Deliverables:
  - Executive summary for leadership.
  - Detailed vulnerability report.
  - Risk assessment using CVSS-style severity.
- Mapping to OWASP:
  - Emphasis on aligning findings with **OWASP Top 10**.
  - Clear remediation recommendations tied to secure coding practices.

### 7. Remediation and Re-Testing

- Work with development and operations teams to:
  - Implement fixes (parameterized queries, strong auth, proper validation/encoding).
  - Harden configuration (headers, debug off, logs, monitoring).
- Perform **re-testing** to confirm vulnerabilities are resolved and no regressions are introduced.

---

This methodology demonstrates a realistic, OWASP-informed process that you can reference in interviews and consulting engagements as evidence of both **technical depth** and **structured security practice**.

