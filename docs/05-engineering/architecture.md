# Architecture and code walkthrough

Concepts: **Design phase of the SDLC**, **layered (three-tier) architecture**, **ADRs**. This page also serves as a **study guide for the defense**: it explains where everything is and why.

## 1. Three-tier architecture (Django's Model–View–Template)

![Architecture](img/architecture.png)

| Layer | Technology | Responsibility | Code |
|---|---|---|---|
| Presentation | HTML5 templates, CSS3, vanilla JS | Pages rendered on the server; `board.js` adds drag and drop | `templates/`, `static/` |
| Application | Python 3, Django 5.2 LTS | Routing, authentication, validation, business rules, metrics, export | `config/`, `accounts/`, `tasks/` |
| Data | SQLite or MySQL/MariaDB via the Django ORM | Persistent storage with constraints and indexes | `*/models.py`, `*/migrations/` |

Django calls its pattern **MVT**: the *Model* (data and rules about data), the *View* (a Python function that handles a request) and the *Template* (HTML). It is the MVC idea under different names.

## 2. Use cases

![UML use case diagram: the Student and the Administrator with ten use cases inside the system boundary, an «include» to Check the WIP limit, and the calendar app as an external actor](img/usecases.png)

UML notation: actors are stick figures, use cases are ellipses inside the system boundary. *Move a task on the Kanban board* always **«include»s** *Check the WIP limit* (AC-08.3). The calendar app is a secondary actor: it receives the exported `.ics` file. The diagram is drawn by `scripts/make_charts.py`; run it again after changing `USE_CASES`.

## 3. Data model

![Entity–relationship diagram](img/erd.png)

| Entity | Key rules (where they are enforced) |
|---|---|
| USER | Django's built-in user; password stored as a PBKDF2-SHA256 hash |
| PROFILE | One per user, created by a `post_save` signal (`accounts/signals.py`); `wip_limit` 1–10, `weekly_capacity_hours` 1–80 (validators) |
| SUBJECT | `UniqueConstraint(owner, name)` in the database; case-insensitive duplicate check in `SubjectForm`; colour must match `#RRGGBB` |
| TASK | `subject` uses `ON DELETE SET NULL` (deleting a subject keeps its tasks); indexes on (owner, status) and (owner, due_date) for fast dashboard and list queries; `started_at` / `completed_at` maintained in `Task.save()` |

## 4. Task workflow (state machine)

![Task states](img/states.png)

* `started_at` is set the **first** time a task enters *In progress* (or *Done* directly) and never changes afterwards, so cycle time starts at the first start.
* `completed_at` is set when the task enters *Done* and **cleared** when it is re-opened.
* Entering *In progress* is guarded by the WIP rule in `tasks/services.py` ([ADR-0003](../02-specs/decisions/ADR-0003-wip-limit-enforced-server-side.md)).

## 5. Request flow — example: dragging a card on the board

1. The browser runs `static/js/board.js`. On `drop` it calls `fetch("/api/tasks/42/status/", {method: "POST", body: '{"status":"in_progress"}'})` and sends the CSRF token in the `X-CSRFToken` header (read from `<meta name="csrf-token">` in `base.html`).
2. Django's `CsrfViewMiddleware` checks the token. `config/urls.py` → `tasks/urls.py` routes the request to `tasks/api.py::update_status`.
3. The view checks the user is logged in (else **401**) and loads the task **with `owner=request.user`**, so another student's task id gives **404**.
4. `services.move_task()` validates the status (**400** if unknown) and calls `ensure_wip_allows()`. If the user already has `wip_limit` tasks in progress, it raises `WipLimitExceeded` and the view returns **409** with a readable message.
5. Otherwise `task.save()` runs `sync_status_timestamps()` and writes to the database. The view returns **200** with the task, its new deadline badge and the WIP counter.
6. `board.js` moves the card in the DOM, updates the counters and the badge, and shows a toast. On 409 it shakes the column and shows the error toast. The card does not move.

## 6. JSON API

| Method & URL | Body | Responses |
|---|---|---|
| `POST /api/tasks/<id>/status/` | `{"status": "todo" \| "in_progress" \| "done"}` | `200 {"ok": true, "task": {...,"badge": {...}}, "wip": {"count", "limit"}}` · `400` invalid JSON or status · `401` not logged in · `404` not your task · `405` not POST · `409` WIP limit reached |

## 7. Security design (NFR-01)

| Threat (OWASP-style) | Control | Test |
|---|---|---|
| Broken access control / IDOR (guessing another task's id) | Every query filtered by `owner=request.user`; `get_object_or_404(..., owner=request.user)` | `DataIsolationTests` (4) |
| Unauthenticated access | `@login_required` on every data view; API returns 401 | `AuthenticationRequiredTests` |
| Cross-site request forgery | Django CSRF middleware; token in every form and in the API header | `CsrfTests`, `test_csrf_token_required` |
| Weak or leaked passwords | PBKDF2-SHA256 with salt; 4 password validators | `PasswordStorageTests` |
| Open redirect via `?next=` | `url_has_allowed_host_and_scheme()` in `_safe_next()` | `OpenRedirectTests` |
| Clickjacking, MIME sniffing | `X-Frame-Options: DENY`, `nosniff`, `Referrer-Policy: same-origin` | `SecurityHeaderTests` |
| Cross-site scripting | Django auto-escaping in templates; `board.js` builds text with `textContent`, never `innerHTML` | code review |
| Secrets in the repository | `SECRET_KEY` and DB passwords from the environment / `.env` (git-ignored) | `.gitignore`, review checklist |

## 8. Code map — "where is…?"

| Question at the defense | Answer (file → function) |
|---|---|
| Where is the WIP limit enforced? | `tasks/services.py` → `ensure_wip_allows()`, used by `TaskForm.clean()` and `api.update_status()` |
| How do you stop students seeing each other's tasks? | Every view filters by `owner=request.user` (`tasks/views.py`); proven by `test_security.py` |
| How are lead time and cycle time computed? | `Task.lead_time` / `Task.cycle_time` properties; averages in `tasks/metrics.py::flow_metrics()` |
| How is the .ics file built? | `tasks/ical.py::build_calendar()`: escaping (`escape_text`) and 75-octet folding (`fold_line`) per RFC 5545 |
| Where are the overdue / due-soon rules? | `Task.is_overdue`, `Task.is_due_soon`, `Task.deadline_badge()` in `tasks/models.py`; querysets `overdue()` and `due_within()` |
| How does the database switch to MySQL? | `config/settings.py` reads `DB_ENGINE` and friends from the environment / `.env` ([ADR-0002](../02-specs/decisions/ADR-0002-sqlite-default-mysql-optional.md)) |
| Where are the demo accounts created? | `tasks/management/commands/seed_demo.py` (refuses to run with `DEBUG=False`) |
| How does the board work without a mouse? | Move buttons on every card (`board.html`), handled by the same `moveCard()` in `board.js` |

## 9. Directory structure

```
student-task-manager/
├── config/            settings (env-driven), root URLs, WSGI/ASGI, .env loader
├── accounts/          Profile model, sign-up, settings, password change, admin
├── tasks/             Subject & Task models, forms, views, JSON API, services (rules),
│   │                  metrics, iCalendar writer, template tags, seed_demo command
│   └── tests/         unit, integration, API, security, performance, export, acceptance, E2E
├── templates/         base layout, pages, partials (no inline secrets, autoescaped)
├── static/            app.css (design tokens), app.js, board.js, logo.svg
├── docs/              the dossier (this folder)
├── scripts/           traceability-matrix generator, GitHub issue creator
├── .github/           CI and release workflows, Dependabot, PR and issue templates
└── start.bat / start.sh   one-click start (venv, install, migrate, demo data, run)
```
