## Risk Assessment – VulnBank Web Application

This document summarizes key vulnerabilities using a **CVSS-style** severity model and provides a prioritized view of risk.

> Note: Scores are illustrative and approximate, focusing on relative severity for this training scenario.

### Rating scale

- **Critical** – Requires immediate remediation; high impact and easy exploitation.
- **High** – Significant risk; should be remediated as a priority.
- **Medium** – Important to fix; may require context-aware prioritization.
- **Low/Informational** – Hardening opportunities and best practices.

---

## VULN-001 – SQL Injection in Authentication

- **Category**: OWASP A03 – Injection
- **CVSS-style factors**:
  - Attack Vector: Network (remote over HTTP)
  - Attack Complexity: Low (simple payloads)
  - Privileges Required: None
  - User Interaction: None
  - Confidentiality Impact: High
  - Integrity Impact: High
  - Availability Impact: Medium
- **Overall severity**: **Critical**

**Risk narrative**  
Unauthenticated attackers can bypass login entirely, impersonate users, and gain access to sensitive account data and operations. Combined with other flaws, this enables full application compromise.

**Priority**: Remediate immediately.

---

## VULN-002 – Cross-Site Scripting (XSS)

- **Category**: OWASP A03/A08 – Injection / XSS
- **CVSS-style factors**:
  - Attack Vector: Network (browser-based)
  - Attack Complexity: Low (simple payloads)
  - Privileges Required: Varies (some pages require auth)
  - User Interaction: Required (victim must load attack URL / view page)
  - Confidentiality Impact: High (session theft, data exposure)
  - Integrity Impact: High (DOM manipulation, actions on behalf of user)
  - Availability Impact: Low–Medium (possible defacement, UI breakage)
- **Overall severity**: **High**

**Risk narrative**  
XSS allows attackers to execute arbitrary JavaScript in victim browsers, potentially stealing session tokens, altering transactions, or presenting phishing interfaces. In financial applications, this can directly lead to fraud and data leakage.

**Priority**: High – remediate after SQL injection and alongside auth hardening.

---

## VULN-003 – Weak Authentication & Master Password

- **Category**: OWASP A07 – Identification & Authentication Failures
- **CVSS-style factors**:
  - Attack Vector: Network
  - Attack Complexity: Low (default/master credentials)
  - Privileges Required: None
  - User Interaction: None
  - Confidentiality Impact: High
  - Integrity Impact: High
  - Availability Impact: Low–Medium
- **Overall severity**: **High**

**Risk narrative**  
Default weak passwords and a hard-coded master password trivialize account takeover. Attackers do not need sophisticated tooling to compromise high-value accounts, undermining trust in the platform.

**Priority**: High – address together with SQL injection and XSS.

---

## VULN-004 – Business Logic & Input Validation Flaws

- **Category**: OWASP A04/A05 – Insecure Design / Security Misconfiguration
- **CVSS-style factors**:
  - Attack Vector: Network (requires authenticated user)
  - Attack Complexity: Low (simple crafted values)
  - Privileges Required: Low (basic user account)
  - User Interaction: None
  - Confidentiality Impact: Low–Medium
  - Integrity Impact: High (financial data manipulation)
  - Availability Impact: Low
- **Overall severity**: **Medium**

**Risk narrative**  
While limited to authenticated users, the ability to manipulate balances with negative amounts or invalid recipients threatens financial integrity and auditability. In real environments, this could lead to fraud or significant reconciliation overhead.

**Priority**: Medium – fix after critical/high issues, but before going to production.

---

## VULN-005 – Insecure Configuration & Missing Security Headers

- **Category**: OWASP A05 – Security Misconfiguration
- **CVSS-style factors**:
  - Attack Vector: Network
  - Attack Complexity: Low
  - Privileges Required: None
  - User Interaction: None
  - Confidentiality/Integrity/Availability Impact: Low
- **Overall severity**: **Low / Informational**

**Risk narrative**  
Security headers and configuration hardening are important for a defense-in-depth posture. While individually less severe, weak configuration can compound the impact of other vulnerabilities.

**Priority**: Low – implement as part of general hardening.

---

## Consolidated risk view

1. **Critical**
   - VULN-001 – SQL Injection in Authentication
2. **High**
   - VULN-002 – Cross-Site Scripting (XSS)
   - VULN-003 – Weak Authentication & Master Password
3. **Medium**
   - VULN-004 – Business Logic & Input Validation
4. **Low / Informational**
   - VULN-005 – Insecure Configuration & Headers

This prioritization can guide remediation planning, resource allocation, and scheduling of follow-up validation testing.

