# CP-005 — Dashboard and flow metrics

| | |
|---|---|
| **Status** | ✅ Verified — waiting for client acceptance; archive after the Sprint Review |
| **Loop stage** | propose ✓ → spec delta ✓ → tasks ✓ → implement ✓ → verify ✓ → archive ☐ |
| **Stories** | US-07 Dashboard · US-12 Flow metrics |
| **Release** | v1.0.0 (2026-12-18) |

## Why
Moment of truth 1 in the journey map: *"what is burning?"* must be answered in one look (hypothesis H1). The flow metrics (H2) let the student, and the product team, measure whether the WIP limit actually shortens cycle time.

## Spec delta
**ADDED** FR-09 (tiles, lists, workload meter with ok / warning / critical levels, progress by subject), FR-15 (timestamps; WIP, throughput 7 d, average lead and cycle time 30 d).
**ADDED** NFR-06 part: `started_at` / `completed_at` maintained by the model on every save.
**ADDED** AC-07.1 … AC-07.4, AC-12.1, AC-12.2.

## Tasks
- [x] T-005.1 Workflow timestamps in `Task.save()` (including `update_fields`) — `tasks/models.py`
- [x] T-005.2 `summary()`, `workload()`, `subject_progress()`, `flow_metrics()` — `tasks/metrics.py`
- [x] T-005.3 Dashboard template: 4 tiles, overdue / upcoming / in progress, workload meter, flow metrics, progress by subject — `templates/tasks/dashboard.html`
- [x] T-005.4 Overdue badge in the navigation (context processor) — `tasks/context_processors.py`
- [x] T-005.5 Empty state with onboarding steps for new users

## Verification (2026-12-17)
- `test_metrics` (7), `test_views.DashboardTests` (2), `test_models.TaskTimestampTests` (6) — **all passing**.
