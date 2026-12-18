# CP-006 — Calendar view, .ics and CSV export

| | |
|---|---|
| **Status** | ✅ Verified — waiting for client acceptance; archive after the Sprint Review |
| **Loop stage** | propose ✓ → spec delta ✓ → tasks ✓ → implement ✓ → verify ✓ → archive ☐ |
| **Stories** | US-09 Calendar · US-10 Export deadlines |
| **Release** | v1.0.0 (2026-12-18) |
| **Decisions** | [ADR-0004](../decisions/ADR-0004-calendar-export-instead-of-notifications.md) |

## Why
Moment of truth 3: reminders must reach the phone. Exporting to the student's existing calendar gives reminders without building a notification service (hypothesis H3).

## Spec delta
**ADDED** FR-12 (month grid, Monday first, navigation, quick add), FR-13 (.ics with all-day events and a 1-day reminder; CSV with BOM for Excel).
**ADDED** AC-09.1 … AC-10.4.

## Tasks
- [x] T-006.1 Calendar view with `calendar.monthdatescalendar`, previous/next month across years — `tasks/views.py::calendar_view`
- [x] T-006.2 Quick add: "+" opens the form with `?due_date=` pre-filled
- [x] T-006.3 RFC 5545 writer: text escaping, 75-octet line folding (UTF-8 safe), VALARM −P1D — `tasks/ical.py`
- [x] T-006.4 CSV export with UTF-8 BOM — `export_csv`

## Verification (2026-12-17)
- `test_views.CalendarTests` (4), `test_export` (7) — **all passing**.
- Independent check: the `.ics` exported from the demo account was parsed with the third-party `icalendar` library. Result: **12 events for 12 open tasks with a deadline, 0 date mismatches, every event has a VALARM of −1 day**.
- Still to do by the student (hypothesis H3): import the file into a phone calendar (Google / Outlook) and confirm that the reminder appears.
