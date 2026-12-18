# ADR-0002 — SQLite by default, MySQL/MariaDB by configuration

**Status:** Accepted · **Date:** 2026-12-17

## Context
The app must start with **zero setup** on the presentation laptop and on the lecturer's machine (NFR-05; risk R7 "demo failure"). The course example used MySQL, and a university deployment would use a server database.

## Options
1. MySQL only: realistic, but every user must install and configure a MySQL server before the first run.
2. **SQLite by default, MySQL via environment variables:** zero setup, same code, server database available by configuration.
3. PostgreSQL: excellent, but not the database used in the course.

## Decision
Option 2. `DB_ENGINE=sqlite` (default) or `DB_ENGINE=mysql` with `DB_NAME`, `DB_USER`, `DB_PASSWORD`, `DB_HOST`, `DB_PORT` in `.env` (see `.env.example`). No raw SQL in the code: everything goes through the Django ORM, so both engines behave the same. Metrics are computed in Python for the same reason.

## Consequences
* ➕ `start.bat` works on a fresh laptop; demo risk R7 reduced.
* ➕ Portability is **proven, not assumed**: a CI job runs the whole suite on MySQL 8.4, and the suite was run locally on MariaDB 10.11 (all tests passed, 2026-12-17).
* ➖ SQLite is not meant for many simultaneous writers; a real multi-user deployment must use MySQL (documented in the README).
