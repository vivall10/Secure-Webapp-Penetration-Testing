## Mitigation Strategies – VulnBank Vulnerabilities

This document explains how to remediate the intentional vulnerabilities in the VulnBank training app and how similar issues should be addressed in real-world systems.

---

## 1. Mitigating SQL Injection (VULN-001)

### Problem

User input is concatenated directly into SQL queries, allowing attackers to alter query logic.

### Strategy

- **Use parameterized queries** or an ORM:
  - Replace string building with prepared statements:

    ```python
    cur.execute(
        "SELECT id, username, password, balance FROM users WHERE username = ? AND password = ?",
        (username, password),
    )
    ```

- **Centralize data access**:
  - Implement a data access layer with safe query patterns enforced by default.

- **Input validation and error handling**:
  - Validate expected formats (e.g., usernames with known character sets).
  - Do not disclose raw database errors to end users.

---

## 2. Mitigating Cross-Site Scripting (XSS) (VULN-002)

### Problem

Untrusted data is rendered into HTML using constructs like `|safe`, allowing script execution in the browser.

### Strategy

- **Default to escaping**:
  - Remove `|safe` for user-supplied content unless it has been sanitized.
  - Let the template engine escape content by default.

- **Context-appropriate encoding**:
  - HTML-encode data in element bodies.
  - Attribute-encode data in attributes.
  - Avoid embedding untrusted data directly into JavaScript.

- **Input validation and sanitization**:
  - For rich text needs, use a sanitizer that removes `<script>` tags and dangerous attributes.

- **Content Security Policy (CSP)**:
  - Configure CSP to limit where scripts can be loaded from and to disallow `unsafe-inline` where feasible.

---

## 3. Hardening Authentication (VULN-003)

### Problem

Weak default credentials, a master password, plaintext password storage, and lack of brute-force protection make account takeover trivial.

### Strategy

- **Credential hygiene**:
  - Remove master/backdoor passwords from the codebase.
  - Disable default credentials; require initial password changes.

- **Secure password storage**:
  - Store passwords using strong hashing algorithms (e.g. bcrypt, Argon2) with per-user salts.
  - Use established libraries instead of custom crypto.

- **Account lockout and rate limiting**:
  - Implement limits on failed login attempts.
  - Use exponential backoff or temporary lockouts.

- **Multi-factor authentication (MFA)**:
  - For higher-risk or high-value accounts, enable MFA where feasible.

- **Monitoring and alerting**:
  - Log failed login attempts and unusual activity.
  - Alert on spikes indicative of credential stuffing or brute force.

---

## 4. Fixing Business Logic & Input Validation (VULN-004)

### Problem

Transfer operations accept negative amounts and invalid recipients, and do not enforce sufficient funds.

### Strategy

- **Server-side validation**:
  - Ensure `amount` is:
    - Numeric.
    - Positive.
    - Within defined upper/lower bounds.
  - Verify that `to_user` exists and is authorized to receive funds.

- **Business rules enforcement**:
  - Check that the sender has sufficient funds before approving a transfer.
  - Enforce transaction limits and risk-based checks (e.g. unusual patterns).

- **Transactional integrity**:
  - Use database transactions to ensure debits and credits succeed or fail together.
  - Log and audit transfers with immutable records for investigation.

---

## 5. Configuration Hardening and Secure Defaults (VULN-005)

### Problem

Debug-style settings and missing security headers increase exposure.

### Strategy

- **Production configuration**:
  - Disable debug mode.
  - Use strong, unique secret keys managed via environment variables or a secrets manager.

- **Security headers**:
  - Add:
    - `Strict-Transport-Security` (HSTS).
    - `X-Frame-Options` or `frame-ancestors` (CSP).
    - `X-Content-Type-Options: nosniff`.
    - `Referrer-Policy`.
    - A robust `Content-Security-Policy`.

- **Secure deployment practices**:
  - Enforce HTTPS.
  - Restrict access to admin interfaces and management endpoints.
  - Keep dependencies and platforms patched and up to date.

---

## 6. Embedding Security into the SDLC

Beyond fixing individual issues, real-world organizations should:

- **Define secure coding standards** aligned with OWASP guidelines.
- **Integrate security reviews** into code review and QA processes.
- **Use automated tooling**:
  - Static application security testing (SAST).
  - Dynamic application security testing (DAST).
  - Dependency scanning (SCA).
- **Schedule regular penetration tests** and red-team exercises.

These practices help prevent regressions and ensure that lessons from this training application translate into more secure production systems.

