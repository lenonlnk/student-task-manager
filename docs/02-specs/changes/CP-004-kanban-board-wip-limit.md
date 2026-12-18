# CP-004 — Kanban board with a personal WIP limit, and settings

| | |
|---|---|
| **Status** | ✅ Verified — waiting for client acceptance; archive after the Sprint Review |
| **Loop stage** | propose ✓ → spec delta ✓ → tasks ✓ → implement ✓ → verify ✓ → archive ☐ |
| **Stories** | US-08 Board with WIP limit · US-11 Personal settings |
| **Release** | v1.0.0 (2026-12-17) |
| **Decisions** | [ADR-0003](../decisions/ADR-0003-wip-limit-enforced-server-side.md) |

## Why
The customer journey map's biggest pain point in stage 3 is *starting too much*. A board with a firm WIP limit is the product's key differentiator and tests hypothesis H2.

## Spec delta
**ADDED** FR-10 (three columns; drag and drop **and** buttons; subject filter; Done shows the last 8), FR-11 (WIP limit on every path, a task in progress never counts against itself), FR-14 (WIP 1–10, capacity 1–80 h).
**ADDED** JSON endpoint `POST /api/tasks/<id>/status/` (200 / 400 / 401 / 404 / 409).
**ADDED** AC-08.1 … AC-08.5, AC-11.1, AC-11.2.

## Tasks
- [x] T-004.1 Single business rule `ensure_wip_allows()` + `move_task()` used by form, board and API — `tasks/services.py`
- [x] T-004.2 JSON API with CSRF protection and owner check — `tasks/api.py`
- [x] T-004.3 Board page with three columns, WIP indicator, subject filter — `templates/tasks/board.html`
- [x] T-004.4 Drag and drop + move buttons + toast messages; badge refreshed from the server — `static/js/board.js`
- [x] T-004.5 WIP check in the edit form — `TaskForm.clean()`
- [x] T-004.6 Settings page for WIP limit and capacity — `accounts/views.py::settings_view`
- [x] T-004.7 Browser E2E test (Playwright) — `tasks/tests/test_e2e_browser.py`

## Verification (2026-12-17)
- `test_services.WipLimitTests` (10), `test_api.StatusApiTests` (9), `test_views.BoardTests` (4), WIP cases in `TaskFormTests` (2), `test_accounts.SettingsTests` (4) — **all passing**.
- Real-browser E2E (Chrome): drag to *In progress* → WIP 2/2 → second start refused with a toast, card stays in *To do* → finish one → start succeeds — **passing**.
- Acceptance journey `test_acceptance.StudentJourneyTests` covers the pull behaviour end to end.
