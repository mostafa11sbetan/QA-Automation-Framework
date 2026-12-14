# QA Automation Framework

A learning project for web test automation using Python, Pytest and Playwright. The target is [SauceDemo](https://www.saucedemo.com/), a public application intended for testing practice.

## Phase 1 — Login testing

| Scenario | Expected result |
| --- | --- |
| Valid credentials | Inventory page opens |
| Wrong password | Credentials error |
| Locked account | Locked account error |
| Empty username | Username required |
| Empty password | Password required |

Five test cases are defined. Runtime results have not yet been verified.

## Run locally

Requires Python 3.10+ and Git.

```bash
git clone https://github.com/mostafa11sbetan/QA-Automation-Framework.git
cd QA-Automation-Framework
python -m venv .venv
```

Activate the environment on Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Or on macOS/Linux:

```bash
source .venv/bin/activate
```

Then run:

```bash
python -m pip install -r requirements.txt
python -m playwright install chromium
python -m pytest -v --headed
```

Remove `--headed` to run without opening a visible browser.

## Learning goals

Practice positive and negative testing, parameterized test cases, stable element locators, and assertions. The initial scaffold is AI-assisted and intended for hands-on study and verification.

## Planned phases

- Inventory and cart workflows
- Checkout validation
- API testing
- CI and test reports

The credentials in the login tests are publicly supplied demo credentials.
