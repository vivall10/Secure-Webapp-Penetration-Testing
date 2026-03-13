## Security Testing Workflow – VulnBank

This document describes an end-to-end **penetration testing workflow** for the VulnBank training application, suitable as a reference for real-world security assessments.

### 1. Environment Setup

- Clone or create the project locally.
- Create and activate a Python virtual environment.
- Install dependencies:

  ```bash
  pip install -r requirements.txt
  ```

- Start the vulnerable Flask application:

  ```bash
  python -m vulnerable_app.app
  ```

- Verify the app is reachable at `http://127.0.0.1:5000`.

### 2. Baseline Functional Walkthrough

- Manually log in using demo credentials (e.g. `alice/alice123`).
- Explore:
  - `/login` – authentication flow.
  - `/dashboard` – balance and recent transactions.
  - `/transfer` – funds transfer functionality.
  - `/search` – query-based search UI.
- Note user-visible features and any error messages for later use.

### 3. Proxy-Assisted Exploration

- Configure browser to use **Burp Suite** or **OWASP ZAP** as an intercepting proxy.
- Browse the application and observe:
  - Requests and responses (parameters, cookies, headers).
  - Navigation paths and hidden endpoints (via proxy history/site map).
- Send interesting requests to:
  - **Repeater** (for iterative tampering).
  - **Scanner** (for automated checks, in a controlled lab environment).

### 4. Targeted Test Execution (Scripts)

With the app running:

- **SQL injection tests**:

  ```bash
  python scripts/sql_injection_test.py --base-url http://127.0.0.1:5000
  ```

- **XSS tests**:

  ```bash
  python scripts/xss_test.py --base-url http://127.0.0.1:5000
  ```

- **Authentication bypass tests**:

  ```bash
  python scripts/authentication_bypass_test.py --base-url http://127.0.0.1:5000
  ```

Use console output to confirm whether bypasses and reflections are detected. Cross-check with proxy logs and browser observations.

### 5. Manual Deep-Dive Testing

- Refine payloads and confirm exploitation paths discovered by scripts and proxy tools:
  - Tautology-based SQL injection in login.
  - XSS payloads in search and transfer note fields.
  - Weak/default passwords and master password behavior.
  - Negative or malformed transfer amounts and non-existent recipients.

- Document:
  - Exact requests and responses.
  - Screenshots where helpful (e.g. successful XSS pop-ups, dashboards after auth bypass).

### 6. Mapping to OWASP Top 10

- For each confirmed issue, determine its OWASP category:
  - A03: Injection (SQLi, XSS).
  - A07: Identification and Authentication Failures.
  - A04/A05: Insecure Design / Security Misconfiguration.
  - A02: Cryptographic Failures (e.g. plaintext passwords).

- Record mappings in the vulnerability report to show alignment with common risk frameworks.

### 7. Reporting

- Populate:
  - `reports/executive_summary.md` with a non-technical overview.
  - `reports/vulnerability_report.md` with technical detail and PoCs.
  - `reports/risk_assessment.md` with severity and prioritization.

- Ensure each vulnerability entry includes:
  - Description
  - Impact
  - Exploitation steps
  - Screenshots/evidence (referenced paths)
  - Recommended remediation

### 8. Remediation Planning and Re-Testing

- Propose mitigation steps (see `docs/mitigation_strategies.md`).
- After fixes, re-run:
  - Manual checks via proxy.
  - Automated scripts.
  - Regression tests focusing on previous weak points.

---

This workflow illustrates a professional, repeatable approach to web application penetration testing, making the project suitable as a **portfolio artifact** for cybersecurity consulting, IT audit, and risk management roles.

