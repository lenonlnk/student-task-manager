# Product Backlog

Concepts: **Product Backlog** and its commitment, the **Product Goal**; **ordering / MoSCoW**; **story points**

> **Product Goal:** *Help a student see every deadline in one place and finish work instead of starting too much.*

The Product Owner orders the backlog by **value to the Product Goal, risk reduction and dependencies**, not only by MoSCoW. The board (GitHub Projects) mirrors this list. `python scripts/create_github_issues.py` creates the issues from it.

## Delivered — release v1.0.0 (2026-12-18)

| Order | ID | Item | SP | MoSCoW | Why at this position | Change proposal | Status |
|---|---|---|---|---|---|---|---|
| 1 | US-01 | Register and log in | 3 | Must | Everything else depends on accounts and privacy | CP-001 | ✅ verified |
| 2 | US-02 | Manage subjects | 2 | Must | Tasks reference subjects | CP-002 | ✅ verified |
| 3 | US-03 | Create a task | 3 | Must | Core capture | CP-003 | ✅ verified |
| 4 | US-05 | Mark done / re-open | 1 | Must | Cheapest way to feel progress | CP-003 | ✅ verified |
| 5 | US-04 | Edit and delete a task | 2 | Must | Keep data accurate | CP-003 | ✅ verified |
| 6 | US-08 | Kanban board with WIP limit | 8 | Must | Key differentiator; tests hypothesis H2; highest technical risk (JS + API), so done early | CP-004 | ✅ verified |
| 7 | US-07 | Dashboard | 5 | Must | Tests hypothesis H1 | CP-005 | ✅ verified |
| 8 | US-11 | Personal settings (WIP, capacity) | 2 | Should | Makes US-07 and US-08 personal | CP-004 | ✅ verified |
| 9 | US-06 | Search, filter, sort | 5 | Should | Needed once a student has 20+ tasks | CP-003 | ✅ verified |
| 10 | US-10 | Export deadlines (.ics / CSV) | 3 | Should | Reminders without a notification service (H3) | CP-006 | ✅ verified |
| 11 | US-09 | Calendar | 3 | Should | Busy weeks visible in advance | CP-006 | ✅ verified |
| 12 | US-13 | Administration panel | 1 | Should | Almost free with Django | CP-001 | ✅ verified |
| 13 | US-12 | Flow metrics | 3 | Could | Cheap once the timestamps exist; measures H2 | CP-005 | ✅ verified |
| — | TS-01 | Demo data command | 1 | Should | De-risks the demo (R7) | CP-001 | ✅ verified |
| | | **Total v1.0** | **42** | | | | *pending client acceptance* |

## Next — candidates for Sprint 2 and later

| Order | ID | Item | SP | MoSCoW | Note |
|---|---|---|---|---|---|
| 14 | US-14 | Search also matches the subject name | 1 | Should | [CP-007](../02-specs/changes/CP-007-search-by-subject-name.md), proposed; first loop done by the student |
| 15 | — | *Changes requested by the client at the Sprint Review* | ? | — | Enter as change proposals; the PO re-orders the backlog |
| 16 | US-20 | Polish user interface | 3 | Could | Most users are Polish students |
| 17 | US-15 | Dark mode | 2 | Could | |
| 18 | US-17 | Subtasks / checklist | 5 | Could | |
| 19 | US-16 | E-mail reminders | 5 | Could | Only if H3 fails (students ignore the .ics) |
| — | US-18 | Group projects shared between students | 13 | Won't (this time) | Would need per-project permissions |
| — | US-19 | Installable mobile app (PWA) | 13 | Won't (this time) | |
| — | US-21 | Pomodoro timer | 3 | Won't (this time) | Does not serve the Product Goal |
| — | US-22 | Import deadlines from the university LMS | 13 | Won't (this time) | External API dependency |

## Definition of Ready (an item may be pulled into a sprint when…)

- [ ] It is written as a user story with a persona and a "so that"
- [ ] It has Given/When/Then acceptance criteria
- [ ] It is estimated (≤ 8 SP; larger items are split)
- [ ] Its change proposal exists in `docs/02-specs/changes/`
- [ ] Dependencies are done or planned in the same sprint
