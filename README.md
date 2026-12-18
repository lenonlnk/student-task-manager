# Student Task Manager

**Plan your semester. Finish what matters.** A web application that keeps every assignment, lab, exam and project deadline in one place, organised by subject. Its Kanban board has a personal **work-in-progress (WIP) limit**, so students finish work instead of starting too much.

*Course project for **Team Project of IT Systems** ("Crafting Value with Modern Teams"), Opole University of Technology · Lenon Kadozora · lecturer Dr. Imad · 2026.*

![Dashboard](docs/05-engineering/screenshots/03-dashboard.png)

| | |
|---|---|
| **Stack** | Python 3.10+ · Django 5.2 LTS · HTML5 / CSS3 / vanilla JavaScript · SQLite (default) or MySQL 8 / MariaDB |
| **Quality** | 136 automated tests · 98 % line+branch coverage · CI on 3 Python versions + MySQL + browser E2E |
| **Method** | Scrum + Kanban (Scrumban), spec-first loop. The full dossier is in [`docs/`](docs/README.md) |

## Features

- **Accounts:** sign up, log in/out, change password. Each student sees **only their own data**.
- **Subjects** with colours (Databases, Networks, …).
- **Tasks** with type (assignment, exam, lab…), priority, deadline, estimated hours and notes. One-click *done*.
- **Task list** with search, filters (status, subject, priority, type, overdue / this week / no deadline), sorting and pages.
- **Dashboard:** overdue work, what is due in 7 days, finished this week, **workload vs weekly capacity**, progress per subject, and **flow metrics** (WIP, throughput, lead time, cycle time).
- **Kanban board:** drag and drop or buttons. Starting a task beyond your WIP limit is refused by the server.
- **Calendar** of deadlines (month view, quick add), and **export to Google / Outlook / Apple Calendar** (`.ics` with a reminder the day before), plus CSV export.
- **Settings:** WIP limit and weekly capacity. **Admin panel** for administrators.
- Works **offline** (no CDN), responsive down to phone size, accessible (labels, keyboard alternative to drag and drop, WCAG AA contrast).

## Quick start

You need **Python 3.10 or newer** ([python.org/downloads](https://www.python.org/downloads/)). On Windows, tick **"Add python.exe to PATH"** during installation.

### Windows: one click
Double-click **`start.bat`** (or run it in a terminal). The first run creates a virtual environment, installs Django, creates the database with demo data and opens http://127.0.0.1:8000.

### macOS / Linux
```bash
./start.sh
```

### Demo accounts (created by the start script / `python manage.py seed_demo`)

| User | Password | Purpose |
|---|---|---|
| `demo` | `demo12345` | A student with 6 subjects and 17 tasks (overdue, due soon, in progress, done) |
| `anna` | `anna12345` | A second student, to show that data is private |
| `admin` | `admin12345` | Administrator: http://127.0.0.1:8000/admin/ |

These accounts are for local demos only. The command refuses to run when `DJANGO_DEBUG=false`.

### Manual setup (any OS)
```bash
python -m venv .venv
# Windows:  .venv\Scripts\activate        macOS/Linux:  source .venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py seed_demo        # optional demo data
python manage.py runserver        # open http://127.0.0.1:8000
```
Your own administrator: `python manage.py createsuperuser`.
Refresh the demo dates before a presentation: `python manage.py seed_demo`.

## Running the tests

```bash
pip install -r requirements-dev.txt
python manage.py test                          # 136 tests; the browser test is skipped unless E2E=1
coverage run manage.py test && coverage report # coverage, fails below 90 %
ruff check . && ruff format --check .          # code standard
```
Optional browser end-to-end test (real Chromium):
```bash
pip install -r requirements-e2e.txt && python -m playwright install chromium
# macOS/Linux:  E2E=1 python manage.py test tasks.tests.test_e2e_browser
# Windows cmd:  set E2E=1 && python manage.py test tasks.tests.test_e2e_browser
```

## Using MySQL instead of SQLite

1. `pip install -r requirements-mysql.txt`
2. Create a database: `CREATE DATABASE student_tasks CHARACTER SET utf8mb4;`
3. Copy `.env.example` to `.env` and set `DB_ENGINE=mysql`, `DB_NAME`, `DB_USER`, `DB_PASSWORD`, `DB_HOST`, `DB_PORT`
4. `python manage.py migrate` (and optionally `seed_demo`)

See [ADR-0002](docs/02-specs/decisions/ADR-0002-sqlite-default-mysql-optional.md). The full test suite passes on MariaDB 10.11, and CI runs it on MySQL 8.4.

## Configuration

All settings come from environment variables or a `.env` file (see [`.env.example`](.env.example)): `DJANGO_DEBUG`, `DJANGO_SECRET_KEY`, `DJANGO_ALLOWED_HOSTS`, `DJANGO_TIME_ZONE`, `DJANGO_SECURE_COOKIES`, `DB_*`. For any public deployment: set `DJANGO_DEBUG=false` and a long random `DJANGO_SECRET_KEY`, use MySQL, and serve over HTTPS with `DJANGO_SECURE_COOKIES=true`.

## Project structure

```
config/      settings (environment-driven), URLs, WSGI/ASGI
accounts/    profile (WIP limit, capacity), sign-up, settings, admin
tasks/       subjects & tasks: models, forms, views, JSON API, business rules (services.py),
             metrics, iCalendar export, demo-data command, tests/
templates/   HTML templates          static/   CSS, JavaScript, logo
docs/        project dossier (start at docs/README.md)
scripts/     traceability matrix generator, GitHub issue creator, chart renderer
.github/     CI and release workflows, Dependabot, PR and issue templates
```

## Documentation

The repository is the dossier. Start at **[docs/README.md](docs/README.md)**: it links every artifact (charter, discovery, SRS, user stories, change proposals, ADRs, backlog, CPM schedule, risk register, architecture, test report, CI/CD, weekly reports, AI log) to the course concept it documents.

## Use of AI

This project was built with the help of an AI assistant (Claude by Anthropic), as the course allows. Every use is recorded in [docs/07-ai/ai-usage-log.md](docs/07-ai/ai-usage-log.md), including the errors it made and how they were caught. The student is responsible for every artifact.

## License

[MIT](LICENSE) © 2026 Lenon Kadozora
