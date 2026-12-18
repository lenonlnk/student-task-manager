# Software Requirements Specification (SRS) — Student Task Manager

| | |
|---|---|
| **Version** | 1.0 — *verified, pending client acceptance* (includes CP-001 … CP-006) |
| **Date** | 2026-12-17 |
| **Concepts** | SRS, functional requirements, non-functional requirements (measurable) |
| **Traceability** | [traceability-matrix.md](../traceability-matrix.md) |

## 1. Introduction

### 1.1 Purpose
This document specifies what the Student Task Manager does (functional requirements) and how well it must do it (non-functional requirements). It is the *living specification* of the spec-first loop: it changes only through change proposals in [`../changes/`](../changes/).

### 1.2 Scope
A web application in which a student records study tasks (assignments, labs, exams, projects, reading) per subject. The student plans them on a Kanban board with a personal work-in-progress limit, sees deadlines on a dashboard and calendar, and exports them to an external calendar. Administrators manage accounts through an admin panel.

### 1.3 Definitions

| Term | Meaning |
|---|---|
| Task | A unit of study work with a status (To do, In progress, Done), priority, type, optional deadline and estimate |
| Subject | A course the student attends; groups tasks; has a colour |
| WIP limit | The maximum number of a student's tasks that may be *In progress* at the same time (1–10, default 3) |
| Capacity | The hours per week a student can spend on study tasks (1–80, default 20) |
| Lead time | Time from task creation to Done |
| Cycle time | Time from the first start (In progress) to Done |
| Throughput | Number of tasks finished in a period (here: last 7 days) |
| Overdue | An open task (not Done) whose due date is before today |
| Due soon | An open task due today or within the next 3 days |

### 1.4 References
Course handouts (SDLC & methodologies; Scrum; Planning, estimation & risk; Requirements & engineering tools), [vision](../../01-discovery/vision.md), [MVP](../../01-discovery/mvp.md), RFC 5545 (iCalendar), OWASP Top 10.

## 2. Overall description

### 2.1 Users and roles

| Role | Description | Access |
|---|---|---|
| Visitor | Not logged in | Landing page, registration, login |
| Student | Registered user | Own subjects, tasks, board, dashboard, calendar, exports, settings — **only their own data** |
| Administrator | Staff user | Django admin panel for all users, subjects and tasks |

### 2.2 Operating environment
Server: Python 3.10–3.13, Django 5.2 LTS; database SQLite (default) or MySQL 8 / MariaDB 10.5+. Client: current Chrome, Edge, Firefox or Safari, desktop or mobile (≥ 360 px wide). No internet connection needed at runtime.

### 2.3 Constraints
No paid services; one developer; must run offline on a presentation laptop; open-source licence (MIT).

### 2.4 Assumptions
Each student uses their own account; the time zone is Europe/Warsaw (configurable); deadlines are whole days.

## 3. Functional requirements

| ID | Requirement | Story | Priority |
|---|---|---|---|
| FR-01 | The system shall let a visitor register with a unique username, a unique e-mail address and a password entered twice; the password must pass the password policy (≥ 8 characters, not common, not only digits, not similar to the username). After registration the user is logged in. | US-01 | Must |
| FR-02 | The system shall authenticate users with username and password, log them out via a POST request, and redirect anonymous users who open a protected page to the login page. | US-01 | Must |
| FR-03 | The system shall let a logged-in user change their password. | US-01 | Should |
| FR-04 | The system shall let a student create, rename, recolour and delete subjects. Subject names are unique per student (case-insensitive). Deleting a subject keeps its tasks, which then have no subject. A new subject gets the next colour of a fixed palette. | US-02 | Must |
| FR-05 | The system shall let a student create a task with title (required, max 120 characters), subject (optional, own subjects only), type, priority, status, due date (optional, not in the past for a new or changed date), estimated hours (1–100) and description. | US-03 | Must |
| FR-06 | The system shall show task details and let the student edit a task and delete it after a confirmation step. | US-04 | Must |
| FR-07 | The system shall let the student mark a task as done, or re-open it, with one action. | US-05 | Must |
| FR-08 | The system shall list the student's tasks with full-text search (title, description), filters (status, subject, priority, type, deadline window: overdue / next 7 days / none) and sorting (deadline, priority, newest, title), with open tasks before finished ones, 12 per page. | US-06 | Should |
| FR-09 | The system shall show a dashboard with: open, overdue, due-in-7-days and finished-in-7-days counts; completion percentage; overdue, upcoming and in-progress lists; planned hours for the next 7 days against weekly capacity (ok < 80 %, warning 80–100 %, critical > 100 %); progress per subject. | US-07 | Must |
| FR-10 | The system shall show a Kanban board with the columns To do, In progress and Done, where a task can be moved by drag and drop **and** by buttons. It can be filtered by subject; the Done column shows the 8 most recently finished tasks. | US-08 | Must |
| FR-11 | The system shall refuse any move of a task *into* In progress that would exceed the student's WIP limit, on every path (board, edit form, API), and explain how to proceed. A task already in progress never counts against itself. | US-08 | Must |
| FR-12 | The system shall show a month calendar (Monday first) of the student's deadlines with navigation between months and a quick way to add a task due on a chosen day. | US-09 | Should |
| FR-13 | The system shall export the student's open tasks with a due date as an iCalendar file (all-day events with a reminder one day before) and all tasks as CSV. | US-10 | Should |
| FR-14 | The system shall let the student set a personal WIP limit (1–10) and weekly capacity (1–80 hours). | US-11 | Should |
| FR-15 | The system shall record when a task is first started and when it is finished, and compute current WIP, throughput (7 days) and average lead and cycle time (30 days). | US-12 | Could |
| FR-16 | The system shall provide an administration panel, available only to staff users, to manage users, profiles, subjects and tasks. | US-13 | Should |
| FR-17 | The system shall provide a command that creates demo accounts and realistic demo data for presentations, and that refuses to run in production (DEBUG off) unless forced. | TS-01 | Should |

## 4. Non-functional requirements

Each NFR is **measurable** and has a **verification method**. The results are in [test-report.md](../../05-engineering/test-report.md).

| ID | Quality | Requirement (measurable) | Verification | Result v1.0 |
|---|---|---|---|---|
| NFR-01 | **Security** | (a) Every data page requires authentication. (b) A student can never read or change another student's data: such requests return 404. (c) All state-changing requests are CSRF-protected. (d) Passwords are stored as salted PBKDF2-SHA256 hashes and checked by the password policy. (e) `next` redirects only go to the same site. (f) Logout only via POST. (g) Headers: X-Frame-Options DENY, nosniff, Referrer-Policy same-origin. | `tasks/tests/test_security.py` (11 tests), CSRF test in `test_api.py` | ✅ all pass |
| NFR-02 | **Performance** | With **500 tasks** for one student, the main pages answer in **< 500 ms (p95)** server-side, with a **constant number of SQL queries** (no N+1). | `test_performance.py` (query counts + time budget); benchmark of 25 requests per page | ✅ p95: list 13 ms, board 61 ms, dashboard 13 ms |
| NFR-03 | **Usability and accessibility** | Every form field has a label; status is never shown by colour alone (text + icon); drag and drop has a keyboard/touch alternative; visible focus outline and skip link; layout works from 390 px wide; normal text contrast ≥ 4.5:1 (WCAG 2.1 AA). | E2E test drives the board through buttons; review checklist; screenshots at 390 px; contrast measured: accent `#1b64be` on white 5.8:1, muted text 4.9:1, badge texts 5.0–5.7:1 | ✅ |
| NFR-04 | **Maintainability** | Layered code (views → forms/services → models); the coding standard is enforced automatically (Ruff lint + format); **≥ 90 % line+branch coverage**, enforced in CI. | CI jobs *lint* and *test* (`coverage report` fails under 90 %) | ✅ 98 % coverage, lint clean |
| NFR-05 | **Portability** | Runs on Windows, macOS and Linux with Python 3.10–3.13; works **offline** (no CDN, web fonts or external calls); SQLite by default, MySQL 8 / MariaDB supported by configuration only. | CI matrix 3.10 / 3.12 / 3.13; CI job on MySQL 8.4; full suite run locally on MariaDB 10.11; no external URLs in templates | ✅ |
| NFR-06 | **Reliability and data integrity** | Database constraints protect integrity (unique subject name per student, foreign keys with CASCADE / SET NULL); migrations are versioned and CI fails if a model change has no migration; workflow timestamps are kept consistent by the model on every save. | `test_models.py`, `makemigrations --check` in CI, AC-02.3, AC-12.1 tests | ✅ |

## 5. External interfaces

* **User interface:** server-rendered HTML pages ([screenshots](../../05-engineering/screenshots/)).
* **JSON API (internal, used by the board):** `POST /api/tasks/<id>/status/` with `{"status": "todo" | "in_progress" | "done"}` → `200` (task + WIP), `400` invalid, `401` not logged in, `404` not your task, `409` WIP limit. See [architecture.md](../../05-engineering/architecture.md#6-json-api).
* **Files:** `GET /export/deadlines.ics` (text/calendar, RFC 5545), `GET /export/tasks.csv` (UTF-8 with BOM for Excel).

## 6. Data requirements

Entities USER, PROFILE, SUBJECT, TASK. The ERD and field rules are in [architecture.md](../../05-engineering/architecture.md#3-data-model).
