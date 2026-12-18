# Test strategy

Concepts: **Testing phase of the SDLC**, **test pyramid**, **acceptance testing**, **coverage gate**, **Continuous Integration**

## Test pyramid

```
                 ▲  1 browser E2E test (Playwright, real Chrome)        ← slow, few
                ▲▲  1 acceptance "student journey" test
              ▲▲▲▲  security (12), performance (3), portability (1) tests
          ▲▲▲▲▲▲▲▲  integration tests: views (32), API (9), export (7)
    ▲▲▲▲▲▲▲▲▲▲▲▲▲▲  unit tests: models (18), services (10), forms (15), metrics (7), accounts (13), config (4), seed (3)  ← fast, many
```

Most tests are fast unit and integration tests run with Django's test client. A few slow tests prove the whole system works the way a user experiences it.

| Level | What it proves | Files | Count |
|---|---|---|---|
| **Unit** | Rules in isolation: WIP limit, deadlines, timestamps, metrics, validation, .env loader | `test_models`, `test_services`, `test_forms`, `test_metrics`, `test_accounts`, `config/tests/test_env`, `test_seed` | 70 |
| **Integration** | Request → view → template → database; JSON API status codes; file exports | `test_views`, `test_api`, `test_export` | 48 |
| **System / non-functional** | Security (NFR-01), performance with 500 tasks (NFR-02), offline (NFR-05) | `test_security`, `test_performance`, `test_portability` | 16 |
| **Acceptance** | The full demo journey: register → subject → tasks → WIP limit → dashboard → export → logout | `test_acceptance` | 1 |
| **End-to-end (browser)** | Real JavaScript: drag and drop, buttons, 409 toast, badge update | `test_e2e_browser` (runs when `E2E=1`) | 1 |
| | | **Total** | **136** |

## How the acceptance criteria are verified

Every Given/When/Then criterion has at least one test whose `def` line carries its ID (`# AC-08.3`). `scripts/build_traceability.py` reads these tags and regenerates the [traceability matrix](../02-specs/traceability-matrix.md). A criterion without a test is listed as ❌, so gaps are visible immediately.

## Running the tests

```bash
python manage.py test                       # everything except the browser test
coverage run manage.py test && coverage report   # with coverage (fails below 90 %)
coverage html                               # browsable report in htmlcov/index.html

# optional browser test
pip install -r requirements-e2e.txt && python -m playwright install chromium
E2E=1 python manage.py test tasks.tests.test_e2e_browser          # macOS / Linux
set E2E=1 && python manage.py test tasks.tests.test_e2e_browser    # Windows cmd
```

## Entry and exit criteria

* **Entry:** the change proposal has acceptance criteria (Definition of Ready).
* **Exit (Definition of Done):** all tests green on Python 3.10, 3.12, 3.13 and on MySQL; coverage ≥ 90 %; E2E green; lint clean.

## Manual checks that remain

Visual review at desktop and mobile widths (screenshots in [screenshots/](screenshots/)); importing the `.ics` file into a phone calendar (hypothesis H3); the usability session with three students (Sprint 3).
