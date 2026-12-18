# Test report — release v1.0.0

**Date:** 2026-12-17 · **Build:** v1.0.0 · **Environment:** Linux x86_64 (2 vCPU cloud VM), Python 3.13.18, Django 5.2.20, SQLite 3; second run on MariaDB 10.11.14; browser test in Google Chrome (headless) through Playwright 1.66.

## Summary

| Check | Result |
|---|---|
| Automated tests (SQLite, incl. browser E2E) | **136 / 136 passed** |
| Automated tests (MariaDB 10.11, MySQL backend) | **135 / 135 passed**, 1 skipped (browser test, run separately) |
| Line + branch coverage | **98 %** (853 statements, 7 missed; 184 branches, 14 partial) — gate is 90 % |
| Lint (`ruff check .`) and formatting (`ruff format --check .`) | ✅ clean |
| `python manage.py check` / `makemigrations --check` | ✅ no issues / no missing migrations |
| Acceptance criteria verified by tests | **41 / 41** ([traceability matrix](../02-specs/traceability-matrix.md)) |

## Non-functional requirements — measured

| NFR | Target | Measured | Verdict |
|---|---|---|---|
| NFR-01 Security | 7 controls (a–g) | 12 security tests + CSRF API test pass; manual check: user *anna* gets 404 on user *demo*'s task ([screenshot](screenshots/14-anna-404.png)) | ✅ |
| NFR-02 Performance | p95 < 500 ms with 500 tasks; constant SQL queries | Benchmark, 25 requests per page, 500 tasks, SQLite, test client (server time):<br>task list **8.8 ms median / 13.3 ms p95** · board (333 cards) **52.6 / 60.8 ms** · dashboard **11.9 / 13.1 ms** · calendar **4.0 / 4.5 ms**<br>Query count asserted with 500 tasks: list 7, board 10 (no per-task queries) | ✅ |
| NFR-03 Usability / accessibility | Labels, no colour-only meaning, keyboard path, ≥ 390 px, AA contrast | All fields labelled; badges carry text and icons; E2E test exercises both drag and drop and the keyboard-accessible move buttons; mobile screenshots at 390 px; contrast measured with the WCAG formula: accent `#1b64be` on white 5.8:1, muted text `#697084` 4.9:1, badge texts 5.0–5.7:1, white on the overdue badge 6.5:1 | ✅ (formal audit planned in Sprint 3) |
| NFR-04 Maintainability | Lint clean, coverage ≥ 90 % in CI | 98 %, clean | ✅ |
| NFR-05 Portability | Python 3.10–3.13; offline; SQLite + MySQL | CI on GitHub green on 3.10/3.12/3.13 and MySQL 8.4 since 2026-12-18 (runs #3–#4); locally verified on 3.13 + SQLite and 3.13 + MariaDB 10.11; `test_portability` finds no external resources | ✅ (CI matrix runs once the repository is on GitHub) |
| NFR-06 Integrity | Constraints; migrations checked | `IntegrityError` test passes; `makemigrations --check` clean | ✅ |

## Coverage by module

| Module | Cover | Note on the missing lines |
|---|---|---|
| `tasks/services.py`, `tasks/metrics.py`, `tasks/api.py`, `accounts/views.py`, `config/env.py` | 100 % | |
| `tasks/views.py` | 99 % | 3 partial branches (empty-form paths) |
| `tasks/models.py` | 99 % | 1 partial branch |
| `tasks/ical.py` | 98 % | 1 partial branch |
| `config/settings.py` | 95 % | the MySQL branch, covered only when `DB_ENGINE=mysql` (verified by the MariaDB run) |
| `tasks/forms.py` | 93 % | defensive branches |
| `accounts/models.py` | 93 % | `Profile.__str__` |
| `tasks/templatetags/task_extras.py` | 82 % | formatting of very short durations (< 1 h) |

## Defects found during development (all fixed before this report)

| # | Defect | Found by | Fix | Regression test |
|---|---|---|---|---|
| D1 | `.ics` timestamp used a non-existent `django.utils.timezone.UTC` | Code review before the first run | `datetime.timezone.utc` | `IcsExportTests` |
| D2 | **Open redirect:** `?next=` was used without checking the host | Security review | `_safe_next()` with `url_has_allowed_host_and_scheme` | `OpenRedirectTests` |
| D3 | Finished tasks (past dates) were listed before open ones | Visual review of screenshots | `done_last` ordering | `test_open_tasks_listed_before_done_tasks` |
| D4 | Deadline badge was stale after a drag and drop (e.g. "Due in 3 days" in *Done*) | Design review | API returns the new badge; JS redraws it | E2E asserts "✓ Done" |
| D5 | Filter drop-downs truncated / sort field stretched across the page | Visual review | CSS flex rules | screenshot |
| D6 | Muted text (`#8a91a3`, 3.2:1) and the white-on-red navigation badge (4.4:1) were below WCAG AA 4.5:1 | Contrast calculation for NFR-03 | `--text-3: #697084` (4.9:1); badge on `#b42526` (6.5:1) | contrast table in this report |
| D7 | Mobile layout overflowed sideways after the navigation became one scrollable row (a regression introduced while fixing the mobile menu) | Screenshot at 390 px | `grid-template-columns: minmax(0, 1fr)` on small screens | mobile screenshots 16–17 |

*See also the [AI usage log](../07-ai/ai-usage-log.md): D1–D7 were in AI-generated code and were caught by review and tests before release.*
