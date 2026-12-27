# Changelog

All notable changes are documented here. Format: [Keep a Changelog](https://keepachangelog.com/en/1.1.0/); versions follow [Semantic Versioning](https://semver.org/).

## [Unreleased]
### Added
- Search also matches the subject name (US-14, [CP-007](docs/02-specs/changes/CP-007-search-by-subject-name.md))

## [1.0.0] — 2026-12-18
### Added
- Accounts, authentication, password change, per-student data isolation, admin panel (CP-001)
- Subjects with a fixed colour palette (CP-002)
- Tasks with type, priority, deadline, estimate; edit, delete, one-click done; list with search, filters, sorting, pagination (CP-003)
- Kanban board with drag and drop, move buttons and a server-enforced personal WIP limit; settings for WIP limit and weekly capacity (CP-004)
- Dashboard with overdue / due-soon / throughput tiles, workload vs capacity, progress per subject and flow metrics (CP-005)
- Calendar month view with quick add; iCalendar (.ics) export with reminders; CSV export (CP-006)
- `seed_demo` command; one-click start scripts; CI (lint, tests on 3 Python versions, MySQL, browser E2E) and release workflow
### Fixed
- CI: `coverage` 7.16 on Python 3.10, because 7.17+ needs Python 3.11 (found by the first CI run on GitHub)
### Security
- CSRF on all state-changing requests, PBKDF2 password hashing, safe redirects, security headers, owner-scoped queries
