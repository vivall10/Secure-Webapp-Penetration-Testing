# Secure Web Application Penetration Testing – OWASP Based Security Assessment

Professional, portfolio-grade penetration testing project demonstrating an **end-to-end OWASP-aligned security assessment** against a **simulated vulnerable banking web application**.

This repository intentionally includes insecure code patterns for **educational and demonstration purposes only**. Do **not** deploy the vulnerable application to the public internet.

## Project overview

This project models a real consulting-style workflow:

- **Build a target**: a small Flask banking app with realistic, intentional vulnerabilities
- **Assess the target** using OWASP principles: recon → scanning → exploitation → reporting
- **Document and report** findings with business-friendly risk language and technical proof-of-concepts

## Screenshots (placeholders)

- Login page: `docs/screenshots/login.png`
- Account dashboard: `docs/screenshots/dashboard.png`
- Transaction page: `docs/screenshots/transfer.png`
- Example reflected XSS: `docs/screenshots/xss.png`

## Project architecture

- `vulnerable_app/`: intentionally vulnerable Flask application (SQLite-backed)
- `pentest/`: OWASP-based methodology notes for each phase
- `scripts/`: automated test scripts simulating attacker activity (SQLi, XSS, auth bypass)
- `reports/`: professional penetration testing report + executive summary + risk assessment
- `docs/`: OWASP Top 10 overview, workflow docs, and mitigation guidance

## Tools used (representative)

- **Burp Suite**: intercepting proxy, manual testing, repeater/intruder-style workflows
- **OWASP ZAP**: DAST scanning, spidering, passive/active scan concepts
- **Nmap**: basic service discovery in broader real-world engagements
- **Python**: scripting and automation for repeatable test cases

## Skills demonstrated

- **Web application penetration testing**
- **OWASP vulnerability analysis**
- **Security reporting**
- **Risk assessment**

## Quick start

### Prerequisites

- Python 3.10+ recommended

### Install dependencies

From the repository root:

```bash
python -m venv .venv
# Windows:
.venv\\Scripts\\activate
# macOS/Linux:
source .venv/bin/activate

pip install -r requirements.txt
```

### Run the vulnerable app

```bash
python -m vulnerable_app.app
```

Then open `http://127.0.0.1:5000`.

### Default demo users

The database seeds a few users on first run. See `vulnerable_app/database.py` for seeded credentials.

## Run the penetration testing scripts

Start the vulnerable app first, then in a separate terminal:

```bash
python scripts/sql_injection_test.py --base-url http://127.0.0.1:5000
python scripts/xss_test.py --base-url http://127.0.0.1:5000
python scripts/authentication_bypass_test.py --base-url http://127.0.0.1:5000
```

## Important notes

- The application is **intentionally insecure** to demonstrate exploitation techniques and reporting.
- Scripts are safe “simulation” scripts intended for **local-only** usage against this repo’s app.

## License

MIT — see `LICENSE`.

