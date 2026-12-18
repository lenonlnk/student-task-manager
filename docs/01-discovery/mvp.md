# MVP definition — Build, Measure, Learn

Concepts: **MVP (Minimum Viable Product)**, **Build–Measure–Learn**, **MoSCoW prioritisation**

An MVP is the product with only the core features, built to test hypotheses and get early feedback with minimum effort. This MVP is release **v1.0.0**.

## Hypotheses the MVP tests

| # | Hypothesis | How we measure it | Pass if |
|---|---|---|---|
| H1 | One dashboard with *overdue / due this week / workload* reduces late surprises | Usability test with 3 students (Sprint 3): "Which tasks are at risk this week?" | All 3 answer correctly in < 30 s |
| H2 | A firm WIP limit makes students finish more instead of starting more | Flow metrics from 2 weeks of real use: throughput and cycle time | Average cycle time ≤ 3 days and throughput ≥ 5 tasks/week |
| H3 | Students prefer reminders in their existing calendar over another app's notifications | Ask the 3 test users to import the .ics file into their phone calendar | ≥ 2 of 3 keep the reminders after one week |
| H4 | Organising by subject (not just a flat list) matters to students | Count the subjects created by test users | Each user creates ≥ 3 subjects without being asked |

## Scope cut (MoSCoW)

| Must (MVP) | Should (MVP, cheap) | Could (later) | Won't (this time) |
|---|---|---|---|
| Register & log in (US-01) | Search, filter, sort (US-06) | Flow metrics (US-12) — *delivered as low-cost extra* | Group projects shared between students (US-18) |
| Subjects (US-02) | Calendar view (US-09) | Dark mode (US-15) | Native mobile app / PWA (US-19) |
| Create, edit, delete tasks (US-03, US-04) | .ics / CSV export (US-10) | E-mail reminders (US-16) | Pomodoro timer (US-21) |
| Mark done / re-open (US-05) | Personal settings (US-11) | Subtasks / checklist (US-17) | LMS integration (US-22) |
| Dashboard (US-07) | Admin panel (US-13) | Polish UI (US-20) | |
| Kanban board + WIP limit (US-08) | | | |

*Must* = without it the hypotheses cannot be tested. *Should* = valuable and cheap with Django. *Could* = postponed unless spare capacity. *Won't* = explicitly excluded so scope does not creep (risk R2).

## Build → Measure → Learn plan

1. **Build:** v1.0.0. All Must and Should stories, plus US-12, which was cheap once the timestamps existed.
2. **Measure:** Sprint Review with the client (lecturer); in Sprint 3, a usability session with 3 students using the H1–H4 measures above; flow metrics from the app's own dashboard.
3. **Learn:** every finding becomes a **change proposal** in `docs/02-specs/changes/` (spec-first loop) and is ordered in the backlog by the Product Owner.

## What the MVP is *not*

It is not a prototype or a mock-up. It is production-quality code with tests, CI and security controls, but with the **smallest feature set** that can test H1–H4.
