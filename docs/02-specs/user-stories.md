# User stories and acceptance criteria

Concepts: **User stories (INVEST)**, **Acceptance criteria (Given / When / Then)**, **Story points**, **MoSCoW**

Format: *As a … I want … so that …*. Each story is checked against **INVEST** (Independent, Negotiable, Valuable, Estimable, Small, Testable). Each acceptance criterion has an ID (`AC-xx.y`) and is verified by at least one automated test named in [traceability-matrix.md](traceability-matrix.md). Points use the Fibonacci scale ([estimation.md](../03-plan/estimation.md)).

**Summary:** 13 stories in release v1.0.0 · 41 SP · 41 acceptance criteria · all verified by automated tests on 2026-12-17.

---

### US-01 Register and log in — 3 SP · Must · CP-001
*As a* student *I want* to create an account and log in *so that* my tasks are private and available on any computer.

- **AC-01.1** Given I am on the sign-up page, when I submit a unique username, a unique e-mail and a valid password twice, then my account is created, I am logged in and I am taken to *Subjects*.
- **AC-01.2** Given an account already uses my e-mail address, when I sign up with it, then I see "An account with this e-mail address already exists" and no account is created.
- **AC-01.3** Given I enter a wrong password, when I log in, then I see an error and I stay logged out.
- **AC-01.4** Given I am not logged in, when I open any page with data (dashboard, tasks, board, calendar, subjects, exports, settings), then I am redirected to the login page.

### US-02 Manage subjects — 2 SP · Must · CP-002
*As a* student *I want* to add my courses as subjects with a colour *so that* I can group and recognise tasks by course.

- **AC-02.1** Given a new name, when I add a subject, then it appears in my list with the next palette colour pre-selected.
- **AC-02.2** Given I already have "Databases", when I add "databases", then I get an error (names are unique per student, case-insensitive).
- **AC-02.3** Given a subject with tasks, when I delete it after confirming, then the subject is gone and its tasks are kept without a subject.

### US-03 Create a task — 3 SP · Must · CP-003
*As a* student *I want* to record a task with subject, type, priority, deadline and estimate *so that* nothing I have to do is forgotten.

- **AC-03.1** Given valid data, when I save, then the task is created for me and I see a confirmation.
- **AC-03.2** Given an empty or whitespace-only title, when I save, then I see an error and nothing is saved.
- **AC-03.3** Given a due date in the past, when I create the task, then I see "The due date cannot be in the past."
- **AC-03.4** Given another student's subject id, when I submit it, then the form rejects it (I can only choose my own subjects).

### US-04 Edit and delete a task — 2 SP · Must · CP-003
*As a* student *I want* to change or remove a task *so that* my list stays accurate.

- **AC-04.1** Given my task, when I edit and save it, then the changes are stored and I return to the task page.
- **AC-04.2** Given an overdue task, when I edit it without changing its past due date, then saving works.
- **AC-04.3** Given my task, when I choose *Delete*, then I must confirm first; only the confirmation deletes it.

### US-05 Mark done / re-open — 1 SP · Must · CP-003
*As a* student *I want* to tick a task off with one click *so that* finishing feels quick and rewarding.

- **AC-05.1** Given an open task, when I mark it done, then its status is Done and its completion time is recorded.
- **AC-05.2** Given a finished task, when I re-open it, then its status is To do and the completion time is cleared.

### US-06 Search, filter and sort tasks — 5 SP · Should · CP-003
*As a* student with many tasks *I want* to search and filter *so that* I can find what matters right now.

- **AC-06.1** Given tasks, when I search for a word, then tasks whose title or description contains it are listed.
- **AC-06.2** Given filters for status, subject, priority, type and deadline window (overdue / next 7 days / no deadline), when I apply them, then only matching tasks are listed.
- **AC-06.3** Given open and finished tasks, when I sort by deadline (default), then open tasks come first, soonest deadline first, and tasks without a deadline come last.
- **AC-06.4** Given more than 12 tasks, when I open the list, then it is paginated with 12 tasks per page.

### US-07 Dashboard — 5 SP · Must · CP-005
*As* Ola *I want* one page that shows what is burning *so that* I am never surprised by a deadline.

- **AC-07.1** Given my tasks, when I open the dashboard, then I see the counts of open, overdue, due-in-7-days and finished-in-7-days tasks.
- **AC-07.2** Given overdue and upcoming tasks, when I open the dashboard, then overdue tasks are listed separately and upcoming deadlines are listed soonest first.
- **AC-07.3** Given estimates and my weekly capacity, when planned hours for the next 7 days reach 80 % of capacity the meter shows *Near capacity*, and above 100 % *Over capacity*.
- **AC-07.4** Given subjects with tasks, when I open the dashboard, then each subject shows done/total and a percentage; subjects without tasks are not listed.

### US-08 Kanban board with a WIP limit — 8 SP · Must · CP-004
*As* Ola *I want* to move tasks across To do → In progress → Done, with a limit on how many I start *so that* I finish work instead of starting everything.

- **AC-08.1** Given my tasks, when I open the board, then I see three columns with only my tasks and the indicator "WIP n / limit".
- **AC-08.2** Given a task, when I drag it (or press its button) to another column, then its status is saved and the counters update without reloading the page.
- **AC-08.3** Given my WIP limit is reached, when I try to start another task, then the move is refused (HTTP 409), I see a message explaining what to do and the task stays where it was.
- **AC-08.4** Given a task already in progress, when I edit it while the limit is reached (or after lowering the limit), then saving is allowed.
- **AC-08.5** Given the limit is reached, when I set status *In progress* in the edit form, then the form shows the same WIP error.

### US-09 Calendar — 3 SP · Should · CP-006
*As a* student *I want* a month calendar of deadlines *so that* I can see busy weeks in advance.

- **AC-09.1** Given tasks with due dates, when I open the calendar, then each task appears on its due day in a Monday-first month grid.
- **AC-09.2** Given the calendar, when I go to the previous or next month (also across years), then the right month is shown; an invalid month returns 404.
- **AC-09.3** Given a day in the calendar, when I click "+", then the new-task form opens with that due date filled in.

### US-10 Export deadlines — 3 SP · Should · CP-006
*As* Marek *I want* my deadlines in Google Calendar *so that* my phone reminds me.

- **AC-10.1** Given open tasks with due dates, when I export, then I download a valid `.ics` file with one all-day event per task and a reminder one day before.
- **AC-10.2** Given finished tasks or tasks without a due date, when I export, then they are not in the file.
- **AC-10.3** Given titles with commas, semicolons, line breaks or long text, when I export, then text is escaped and lines are folded at 75 octets (RFC 5545).
- **AC-10.4** Given my tasks, when I export CSV, then I get a UTF-8 file that opens in Excel, with only my tasks.

### US-11 Personal settings — 2 SP · Should · CP-004
*As* Marek *I want* to set my WIP limit and weekly capacity *so that* the board and the workload meter fit my life.

- **AC-11.1** Given valid values (WIP 1–10, capacity 1–80 h), when I save, then they are stored and used immediately.
- **AC-11.2** Given values outside these ranges, when I save, then I see validation errors and nothing changes.

### US-12 Flow metrics — 3 SP · Could · CP-005
*As* Marek *I want* to see my lead time, cycle time and throughput *so that* I learn how fast I really finish work.

- **AC-12.1** Given a task, when it is first started, then the start time is recorded once; when it is finished, the completion time is recorded; when it is re-opened, the completion time is cleared.
- **AC-12.2** Given finished tasks, when I open the dashboard, then I see current WIP, throughput for the last 7 days and average lead and cycle time over the last 30 days.

### US-13 Administration panel — 1 SP · Should · CP-001
*As* Ewa (administrator) *I want* an admin panel *so that* I can manage accounts and data.

- **AC-13.1** Given a staff account, when I open `/admin/`, then I can manage users, subjects and tasks; a normal student is sent to the admin login instead.

### TS-01 Demo data (technical story) — 1 SP · Should
*As a* presenter *I want* realistic demo data with one command *so that* every demo shows overdue, due-soon, in-progress and finished work.
Verified by `test_seed.py` (3 tests): creates the accounts, can be repeated, refuses to run when `DEBUG=False`.

---

## INVEST check (v1.0 stories)

| Criterion | How the stories meet it |
|---|---|
| **I**ndependent | Stories depend only on US-01 (accounts) and US-03 (tasks); the board, calendar, dashboard and export can be built in any order |
| **N**egotiable | Each story states the goal; the UI details were decided during implementation (e.g. move buttons in addition to drag and drop) |
| **V**aluable | Each story names who benefits and why (persona) |
| **E**stimable | All stories estimated against two reference stories |
| **S**mall | The largest story is 8 SP (US-08); none needs more than one sprint |
| **T**estable | Every story has Given/When/Then criteria verified by named automated tests |

## Future stories (Product Backlog, not in v1.0)

| ID | Story | SP | MoSCoW | Note |
|---|---|---|---|---|
| US-14 | Search also matches the subject name | 1 | Should | [CP-007](changes/CP-007-search-by-subject-name.md) — implemented in Sprint 2, waiting for acceptance |
| US-15 | Dark mode | 2 | Could | CSS variables already in place |
| US-16 | E-mail reminders | 5 | Could | Replaced for now by `.ics` alarms (ADR-0004) |
| US-17 | Subtasks / checklist in a task | 5 | Could | |
| US-18 | Group projects shared between students | 13 | Won't (this time) | Needs roles and permissions per project |
| US-19 | Installable mobile app (PWA, offline sync) | 13 | Won't (this time) | |
| US-20 | Polish user interface (i18n) | 3 | Could | Django i18n ready |
| US-21 | Pomodoro timer | 3 | Won't (this time) | Does not serve the Product Goal directly |
| US-22 | Import deadlines from the university LMS | 13 | Won't (this time) | External API dependency (risk) |
