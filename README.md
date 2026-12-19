# Enterprise E2E Automation

> **Superseded:** the current QA and security work is in [ai-security-lab](https://github.com/vinaykumarhm07-ux/ai-security-lab). This repo is kept as an early demonstrator.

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
├── .env.example
├── .gitignore
├── config/                         # Runtime configuration
├── src/
│   ├── __init__.py
│   └── utils/
│       ├── __init__.py
│       └── inventory_data_factory.py     # Deterministic test inventory data
├── tests/
│   └── unit/
│       └── test_inventory_data_factory.py
├── LICENSE
├── pytest.ini
├── README.md
└── requirements.txt
```

Only implemented, executable modules and meaningful documentation are committed. Future components will be added when they contain working code or substantive documentation; empty placeholder files are intentionally excluded.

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

### 5. Run the test-data utility unit tests

```bash
python -m pytest tests/unit/test_inventory_data_factory.py -q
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

**Foundation:** repository documentation, dependency manifest, environment template, Pytest configuration, and validated runtime settings are present.

**Supporting QA utility:** `src/utils/inventory_data_factory.py` provides deterministic inventory records, filtering, safe handling of missing fields, and ordered unique-status extraction. Its isolated unit tests cover fresh test data, filtering, invalid thresholds, copy isolation, and deduplication.

This utility is groundwork for later test layers. It does not constitute browser automation, live API testing, database integration, or CI/CD implementation; those remain future stages.
