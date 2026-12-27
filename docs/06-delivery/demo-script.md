# Final demo script (≈ 8 minutes) and backup plan

Concept: **Sprint Review / final demo**. Rehearse at least twice on the presentation laptop (risk R7).

## Before the presentation (the day before)
1. `start.bat` (Windows; it opens the browser by itself) or `./start.sh` (macOS/Linux; then open http://127.0.0.1:8000).
2. **Refresh the demo data** so that dates are relative to the demo day: `python manage.py seed_demo` (or delete `db.sqlite3` and run `start.bat` again).
3. Prepare tabs: (1) the app, logged in as **demo / demo12345**; (2) a private window for **anna / anna12345**; (3) `/admin/` as **admin / admin12345**; (4) the GitHub repository with the green CI run; (5) the slide deck.
4. Offline check: switch Wi-Fi off and reload. Everything must still work (no CDN).

## The story (who, problem, solution)
> "Ola, a 3rd-year student, has 7 courses. Her deadlines are spread across e-mail, the course platform and Messenger, and she starts five things at once. This is the tool I built for her."

| Time | Step | What to show and say | Concept |
|---|---|---|---|
| 0:00 | Landing page → log in as *demo* | "Private by design: every page needs a login; passwords are hashed with PBKDF2." | NFR-01 |
| 0:40 | **Dashboard** | Overdue tile (2), due in 7 days, workload 15 h of 20 h capacity, flow metrics, progress per subject. "This answers *what is burning?* in one look, hypothesis H1." | MVP, personas, CJM |
| 1:40 | **Board** | Drag *Problem set 7* to *In progress* → WIP 3/3. Then press *Start* on another card → **refused** with a message. "The WIP limit is enforced on the server, HTTP 409, so it cannot be bypassed." | Kanban, WIP, ADR-0003 |
| 2:40 | Finish a task → start the other one | "Stop starting, start finishing: a pull system." Point at the *Done* badge. | Flow |
| 3:10 | **Tasks list** | Search "networks": three *Computer Networks* tasks appear, although none has the word in its title; before CP-007 the same search found nothing. "This is the change I made myself, through the whole loop." Then filter *Overdue*, sort by priority, open a task: lead and cycle time. | US-06, US-14 (CP-007), flow metrics |
| 3:50 | **New task** with a past date | The validation message "cannot be in the past" = acceptance criterion AC-03.3. | Acceptance criteria |
| 4:20 | **Calendar** → *Add to my calendar (.ics)* | "No notification server needed: deadlines go into Google/Outlook with a reminder the day before." | ADR-0004 |
| 5:00 | **anna's window** | Anna sees only her own task. Copy the address of one of demo's tasks (e.g. `/tasks/23/`; ids change after every `seed_demo`) from the first window into anna's window → 404: the task exists, it just isn't hers. | Data isolation |
| 5:30 | **Admin panel** | The administrator role (persona Ewa). | US-13 |
| 6:00 | **GitHub**: pull request #23 and the Actions tab | My CP-007 pull request: 6 green checks, then merged; US-14 moved to *Done* on the board. Actions: lint → tests on 3 Python versions → MySQL → browser E2E. "No merge without green CI." | CI/CD, DoD, Kanban |
| 6:45 | **Repository docs/** | `docs/README.md` concept index → one change proposal → the traceability matrix. | Spec-first loop |
| 7:20 | AI log | "AI generated most of the code. I logged every use, verified everything with tests, and here is what it got wrong." | GenAI (W10) |
| 7:50 | Close | "The MVP is done; next sprint I act on your feedback as the client." | Scrum |

## Backup plan
* **App does not start:** use the screenshots in `docs/05-engineering/screenshots/` in the same order (they are also in the slide deck).
* **No internet:** nothing changes; only the GitHub tab needs internet. Show the CI configuration file (`.github/workflows/ci.yml`) and the local test run instead: `python manage.py test`.
* **Projector resolution too low:** zoom the browser to 90 %; the layout is responsive.
