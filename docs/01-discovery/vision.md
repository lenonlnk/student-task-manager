# Product vision and Product Goal

Concepts: **Product vision**, **Product Goal** (Scrum commitment of the Product Backlog)

## Vision statement

> **For** university students **who** juggle assignments, labs, exams and project deadlines across many courses,
> **Student Task Manager** is a **personal study planner** **that** shows every deadline in one place and helps you *finish* work instead of starting too much.
> **Unlike** a paper planner, a generic to-do app or a plain calendar, it is organised **by subject** and has a **Kanban board with a work-in-progress limit**. It also **measures your flow** (lead time, cycle time) and **sends your deadlines to the calendar you already use**.

## Product Goal (commitment of the Product Backlog)

> *Help a student see every deadline in one place and finish work instead of starting too much.*

Every backlog item is checked against this goal. Items that do not serve it go to *Won't (this time)*.

## The problem

| Observation | Consequence |
|---|---|
| Deadlines are scattered: course platform, e-mail, group chat, paper | A deadline is noticed too late |
| Students start many tasks "a bit" in parallel | Nothing gets finished; stress before deadlines |
| No feeling for workload: how much is due *this week*? | Over-commitment, all-nighters |
| Generic to-do apps do not know "subjects", "exams" or "labs" | Students give up on the tool after a week |

## Alternatives students use today

| Alternative | Strength | Gap the product fills |
|---|---|---|
| Paper planner | Simple, always available | No overview, no reminders, no metrics |
| Google / Outlook Calendar | Reminders, phone sync | No status (to do / done), no workload, no subjects. *We export to it instead of competing* ([ADR-0004](../02-specs/decisions/ADR-0004-calendar-export-instead-of-notifications.md)) |
| Generic to-do apps | Quick capture | No subjects, deadlines or WIP limit; not designed for a semester |
| Trello / Notion boards | Flexible boards | Too much setup; no deadlines dashboard; no WIP rule enforced |

## Success measures (see [mvp.md](mvp.md))

* A student can register and plan a week in **under 5 minutes**.
* With demo data, the dashboard shows overdue work, the week's workload and progress **without scrolling** on a laptop screen.
* Starting a task beyond the WIP limit is **impossible** from any path (board, form, API).
