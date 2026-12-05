# Enterprise E2E Automation

A Python-based end-to-end test automation demonstrator designed to validate application workflows across browser UI, REST APIs, and a local test database.

## Engineering scope

The framework is being developed incrementally around:
- **UI automation:** Playwright with the Page Object Model.
- **API testing:** reusable HTTP clients and contract/negative testing.
- **Database validation:** isolated SQLite test data and integrity checks.
- **Test orchestration:** Pytest fixtures, markers, and reporting.
- **CI/CD:** GitHub Actions for repeatable regression execution.
- **Optional AI assistance:** failure-log categorization with a deterministic local fallback.

This repository is a demonstrator. It does not represent production infrastructure or professional project delivery.

## Architecture boundaries

The demo browser application, mock/public API, and local SQLite ledger are independent components. Tests will verify each boundary explicitly; the local ledger will not be described as the demo application's production database.

## Repository layout

```text
enterprise-e2e-automation/
├── .github/workflows/       # CI workflows (added in the CI stage)
├── config/                  # Runtime configuration
├── src/                     # Reusable framework components (added incrementally)
├── tests/                   # API, UI, and integration tests (added incrementally)
├── docs/                    # Architecture and test strategy (added incrementally)
├── .env.example
├── .gitignore
├── pytest.ini
├── requirements.txt
└── README.md
```

Only implemented, executable modules and meaningful documentation will be committed. Future components will be added when they contain working code or substantive documentation; empty placeholder files are intentionally excluded.

## Prerequisites

- Python 3.11 or newer
- Git
- Internet access for installing dependencies and running tests against configured demo services

## Setup

### 1. Create and activate a virtual environment

**Windows PowerShell**
```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
```

**macOS / Linux**
```bash
python3.11 -m venv .venv
source .venv/bin/activate
```

### 2. Install dependencies

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 3. Configure environment

Copy `.env.example` to `.env` and adjust values for the selected test environment. `.env` is ignored by Git.

### 4. Verify the foundation

```bash
python -c "from config.settings import get_settings; print(get_settings().environment)"
pytest --version
```

## Configuration precedence

Runtime settings use environment variables when provided and otherwise fall back to `config/config.yaml`. Secrets must be supplied through environment variables; never commit credentials or tokens.

## Development stages

1. Foundation and configuration
2. REST API client and API tests
3. Playwright page objects and database validation
4. Integrated workflow tests and optional failure triage
5. CI execution, reports, and traceability documentation

## Current implementation status

**Stage 1 — Foundation:** initial repository documentation, dependency manifest, environment template, Pytest configuration, and runtime settings.

Later-stage modules are not represented as completed until implemented and verified.
