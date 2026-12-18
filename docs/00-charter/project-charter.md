# Project charter — Student Task Manager

| | |
|---|---|
| **Course** | Team Project of IT Systems ("Crafting Value with Modern Teams"), Opole University of Technology |
| **Lecturer / client role** | Dr. Imad |
| **Student** | Lenon Kadozora, 3rd year (individual project, which the course rules allow) |
| **Selected topic** | *Student Task Manager — an application for managing student tasks* (topic list from the lecturer) |
| **Charter version** | 1.0, 2026-12-17 |
| **Concepts** | Project charter, SDLC, method selection (see [concept-selection.md](concept-selection.md)) |

## 1. Purpose

Students lose track of deadlines because assignments, labs, exams and project work are spread across e-mails, course platforms, chat groups and paper notes. The project builds a small web application that puts every study task in one place, organises it by subject and helps the student *finish* work instead of only listing it. It does that with a personal Kanban board that limits work in progress.

The second purpose is educational: to apply the course concepts (SDLC, Scrum, Kanban, requirements engineering, estimation, risk management, CI/CD, GenAI in the workflow) to a real product. Each concept leaves a trace in this repository.

## 2. Objectives (SMART)

| # | Objective | Measure | Target |
|---|---|---|---|
| O1 | Deliver a working MVP web application | All *Must* user stories accepted | 13 user stories, release v1.0.0 |
| O2 | Build quality in | Automated tests pass in CI; line+branch coverage | 100 % pass, coverage ≥ 90 % |
| O3 | Make every requirement verifiable | Acceptance criteria per user story, traced to tests | 100 % of *Must* stories traced |
| O4 | Prove the course concepts | Concepts used with a trace in `docs/` | ≥ 30 concepts, indexed in `docs/README.md` |
| O5 | Present the result | Progress show + final demo | Demo script rehearsed; final demo in W10 |

## 3. Scope

**In scope (MVP, release v1.0):** accounts, subjects, tasks (create, edit, delete, done), search/filter/sort, dashboard, Kanban board with a WIP limit, calendar, .ics/CSV export, personal settings, flow metrics, administration panel. It ships with automated tests, CI/CD and the documentation dossier.

**Out of scope for v1.0** (kept in the backlog, see [product-backlog.md](../03-plan/product-backlog.md)): group projects shared between students, e-mail/push notifications (replaced by calendar reminders, [ADR-0004](../02-specs/decisions/ADR-0004-calendar-export-instead-of-notifications.md)), a mobile app, integration with university systems, multiple languages.

## 4. Stakeholders

| Stakeholder | Interest | Involvement |
|---|---|---|
| Students (primary users) | Fewer missed deadlines, less stress | Personas, usability feedback |
| Dr. Imad (lecturer, **client role**) | Concept usage, documentation quality, working increment | Weekly consultations, accepts increments at Sprint Review |
| Lenon Kadozora (student) | Grade, learning, a portfolio project | Product Owner + Scrum Master + Developer ([role-matrix.md](../04-team/role-matrix.md)) |
| AI assistant (Claude) | — (tool, not a stakeholder) | Delegated tasks, every use logged ([ai-usage-log.md](../07-ai/ai-usage-log.md)) |

## 5. Approach

* **SDLC:** requirements → design → implementation → testing → deployment → maintenance. Each phase is mapped to artifacts in [concept-selection.md](concept-selection.md#sdlc-mapping).
* **Method:** Agile — Scrum events and artifacts with Kanban flow inside the sprint (*Scrumban*), two-week sprints as set by the course. Waterfall was rejected because the requirements will change after client feedback at each consultation; see the comparison in [method-selection.md](method-selection.md).
* **Spec-first loop:** propose → spec delta → tasks → implement → verify → archive ([02-specs/README.md](../02-specs/README.md)).
* **Toolchain:** one tool per concern ([tooling.md](tooling.md)).

## 6. Milestones

| Milestone | Planned week | Status (2026-12-17) |
|---|---|---|
| M1 Topic and charter approved | W01 | Topic chosen; charter written |
| M2 Specification (SRS, user stories) baselined | W02 | Written; awaiting client review |
| M3 MVP increment v1.0.0 | W02 (sprint 1 end) | **Delivered early** — built in an AI-assisted iteration, all tests green |
| M4 Client acceptance of v1.0.0 (Sprint Review) | W02–W03 | Planned at the next consultation |
| M5 Release v1.1 (feedback changes) | W08 | Planned |
| M6 Final report + final demo | W10 | Report drafted; demo script ready |

## 7. Constraints and assumptions

* One developer working part-time next to other courses (capacity in [capacity.md](../03-plan/capacity.md)).
* No budget: free and open-source tools only; GitHub free plan.
* The application must run offline on the presentation laptop (no CDN, no cloud services).
* Assumption: the lecturer plays the client and accepts increments at consultations.

## 8. Success criteria

The project succeeds when (1) the client accepts the increment, (2) CI is green with coverage ≥ 90 %, (3) every selected concept has a trace in `docs/`, and (4) the final demo runs end to end from [demo-script.md](../06-delivery/demo-script.md).
