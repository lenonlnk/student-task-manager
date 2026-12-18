# CP-003 — Task management, list, search and filters

| | |
|---|---|
| **Status** | ✅ Verified — waiting for client acceptance; archive after the Sprint Review |
| **Loop stage** | propose ✓ → spec delta ✓ → tasks ✓ → implement ✓ → verify ✓ → archive ☐ |
| **Stories** | US-03 Create · US-04 Edit/delete · US-05 Done/re-open · US-06 Search, filter, sort |
| **Release** | v1.0.0 (2026-12-17) |

## Why
Capturing and finding tasks is the core of the product; without it no hypothesis can be tested.

## Spec delta
**ADDED** FR-05 (fields and validation: title required, own subjects only, due date not in the past for new/changed dates, estimate 1–100 h), FR-06, FR-07, FR-08 (search, 5 filters, 4 sort orders, open before done, 12 per page).
**ADDED** AC-03.1 … AC-06.4.
**ADDED** NFR-02 (500 tasks, p95 < 500 ms, constant query count): the list uses `select_related("subject")` and pagination.

## Tasks
- [x] T-003.1 `Task` model, choices (status, priority, type), indexes on (owner, status) and (owner, due date) — `tasks/models.py`
- [x] T-003.2 Query helpers `for_user`, `open`, `overdue`, `due_within`, `by_deadline` — `TaskQuerySet`
- [x] T-003.3 `TaskForm` with the deadline rule and owner-scoped subject choices — `tasks/forms.py`
- [x] T-003.4 CRUD views + confirm-delete + one-click done/re-open (POST) — `tasks/views.py`
- [x] T-003.5 List with search, filters, sorting, pagination (`{% querystring %}`) — `task_list`
- [x] T-003.6 Deadline badges with text + icon (never colour alone) — `Task.deadline_badge()`
- [x] T-003.7 Performance tests with 500 tasks — `tasks/tests/test_performance.py`

## Verification (2026-12-17)
- `test_forms.TaskFormTests` (10), `test_views.TaskCrudTests` (9), `test_views.TaskListTests` (7), `test_models.DeadlineTests` (4), `test_models.QuerySetTests` (4), `test_performance` (3) — **all passing**.
- Benchmark with 500 tasks: task list median **8.8 ms**, p95 **13.3 ms** ([test-report.md](../../05-engineering/test-report.md)).
