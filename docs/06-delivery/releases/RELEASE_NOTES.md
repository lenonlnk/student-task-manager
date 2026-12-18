# Student Task Manager v1.0.0 — MVP

**Release date:** 2026-12-18 · **Status:** verified (136 tests, 98 % coverage), pending client acceptance

## What's new
- Accounts: register, log in/out, change password; private data per student; admin panel for staff
- Subjects with colours (fixed, colour-blind-checked palette)
- Tasks: type, priority, deadline, estimate, description; edit, delete, one-click done/re-open
- Task list: search, 5 filters, 4 sort orders, pagination
- Dashboard: overdue, due in 7 days, finished this week, workload vs weekly capacity, flow metrics, progress per subject
- **Kanban board with a personal WIP limit**: drag and drop or buttons; enforced by the server (HTTP 409)
- Month calendar with quick add; **export deadlines to Google/Outlook/Apple Calendar (.ics)** with a reminder; CSV export
- Settings: WIP limit (1–10) and weekly capacity (1–80 h)
- Demo data command for presentations

## Quality
136 automated tests (unit, integration, API, security, performance, acceptance, browser E2E), 98 % line+branch coverage, Ruff lint/format clean, tested on SQLite and MariaDB 10.11. Works offline; Python 3.10–3.13.

## Install
See the README: `start.bat` (Windows) / `./start.sh` (macOS, Linux), then log in as `demo` / `demo12345`.

## Known limitations
- The `.ics` export is a snapshot (export again after changing deadlines).
- SQLite is meant for a single user or a small demo; use MySQL for a shared deployment.
