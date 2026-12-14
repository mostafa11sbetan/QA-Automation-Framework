# QA Automation Framework

An AI-assisted learning portfolio project for practicing automated software testing using Python, Playwright, Pytest and Requests. Tests use two public training services: [SauceDemo](https://www.saucedemo.com/) for UI and [JSONPlaceholder](https://jsonplaceholder.typicode.com/) for REST API testing.

## Coverage

| Area | Cases |
| --- | ---: |
| Login (positive and negative) | 5 |
| Inventory and sorting | 3 |
| Shopping cart | 2 |
| Checkout and required fields | 4 |
| REST API status codes and response data | 4 |
| **Total** | **18** |

See the [test plan](docs/test-plan.md). Test cases are implemented; execution results must be verified locally or in CI. JSONPlaceholder simulates writes and does not persist new posts.

## Design

- Page Object Model for reusable UI interactions
- Pytest fixtures for isolated test setup
- Parameterized negative test scenarios
- Playwright assertions and stable data-test locators
- API response status and payload checks
- HTML reports and failure screenshots/traces

## Run locally

Requires Python 3.10+ and Git.

```bash
git clone https://github.com/mostafa11sbetan/QA-Automation-Framework.git
cd QA-Automation-Framework
python -m venv .venv
```

Windows PowerShell (activation is optional; commands below call the venv directly):

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m playwright install chromium
.\.venv\Scripts\python.exe -m pytest -v --html=reports/report.html --self-contained-html --screenshot=only-on-failure --tracing=retain-on-failure
```

macOS/Linux:

```bash
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m playwright install chromium
python -m pytest -v --html=reports/report.html --self-contained-html --screenshot=only-on-failure --tracing=retain-on-failure
```

Use `--headed` to see browser execution, `-m api` for API tests only, or `-m "not api"` for browser tests only. Open `reports/report.html` in your browser.

## Continuous integration

[![QA tests](https://github.com/mostafa11sbetan/QA-Automation-Framework/actions/workflows/qa.yml/badge.svg)](https://github.com/mostafa11sbetan/QA-Automation-Framework/actions/workflows/qa.yml)

GitHub Actions runs the suite on pushes to main and pull requests, or manually via **Actions → QA tests → Run workflow**. Download the `qa-test-results` artifact from a completed run to inspect HTML and JUnit reports and available failure traces.

## Learning and attribution

This is a practice scaffold built with AI assistance for hands-on learning, execution, debugging and extension by the repository owner. No professional QA experience or confirmed pass rate is implied. Demo credentials are public and no real customer data is used.
