# CP-001 — Accounts, authentication, privacy and administration

| | |
|---|---|
| **Status** | ✅ Verified — waiting for client acceptance; archive after the Sprint Review |
| **Loop stage** | propose ✓ → spec delta ✓ → tasks ✓ → implement ✓ → verify ✓ → archive ☐ |
| **Stories** | US-01 Register and log in · US-13 Administration panel |
| **Release** | v1.0.0 (2026-12-18) |
| **Decisions** | [ADR-0001](../decisions/ADR-0001-django-lts-server-rendered.md) |

## Why
Tasks are personal data. Without accounts there is no privacy and no way to use the tool on different computers. "Private by design" is part of the value proposition ([BMC](../../01-discovery/business-model-canvas.md)).

## Spec delta (against `specs/srs.md`)
**ADDED** functional requirements: FR-01 registration, FR-02 login/logout/protected pages, FR-03 password change, FR-16 admin panel, FR-17 demo data command.
**ADDED** non-functional requirement: NFR-01 Security (authentication, data isolation, CSRF, PBKDF2, no open redirect, POST logout, security headers).
**ADDED** acceptance criteria: AC-01.1 … AC-01.4, AC-13.1.

## Tasks
- [x] T-001.1 `Profile` model created automatically per user (signal) — `accounts/models.py`, `accounts/signals.py`
- [x] T-001.2 Sign-up form with unique e-mail and password validators — `accounts/forms.py`
- [x] T-001.3 Login, logout (POST), password change views and templates — `accounts/urls.py`, `templates/registration/`
- [x] T-001.4 `login_required` on every data view; all queries filtered by `owner=request.user` — `tasks/views.py`
- [x] T-001.5 Safe `next` redirects (`url_has_allowed_host_and_scheme`) — `tasks/views.py::_safe_next`
- [x] T-001.6 Security headers and cookie settings — `config/settings.py`
- [x] T-001.7 Admin registration with profile inline — `accounts/admin.py`, `tasks/admin.py`
- [x] T-001.8 `seed_demo` command (refuses to run when DEBUG is off) — `tasks/management/commands/seed_demo.py`

## Verification (2026-12-17)
- `accounts/tests/test_accounts.py` — 13 tests (sign-up, login, logout, settings, password change)
- `tasks/tests/test_security.py` — 12 tests (login required on 10 URLs, data isolation on GET/POST/lists/exports, CSRF, PBKDF2, weak password, open redirect, admin access, headers)
- `tasks/tests/test_seed.py` — 3 tests
- Result: **all passing** (SQLite and MariaDB 10.11). Manual check: logged in as `anna`, opened `/tasks/1/` of user `demo` → 404 ([screenshot](../../05-engineering/screenshots/14-anna-404.png)).
