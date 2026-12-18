# Personas

Concept: **Personas**. Two primary personas drive the user stories and one secondary persona represents the administrator. They are *assumption personas*, built from the course context and typical student situations rather than from interviews. Validating them with real students is a backlog item in Sprint 3 ([sprint-plan.md](../03-plan/sprint-plan.md)).

---

## Persona 1 — Ola, the overloaded full-time student (primary)

| | |
|---|---|
| **Profile** | 21, 3rd-year Computer Science, 7 courses this semester, lives in a dormitory |
| **Devices** | Laptop for study, phone always with her |
| **Goals** | Never miss a deadline; know on Sunday evening what the week looks like; pass the exam session without all-nighters |
| **Frustrations** | Deadlines are spread across e-mail, the course platform and two Messenger groups. She starts five things at once and finishes none. Generic to-do apps "don't get" exams and labs |
| **Behaviour** | Plans in bursts on Sunday, then reacts to whatever is most urgent |
| **Quote** | *"I don't need another to-do list. I need to see what's burning and finish it."* |
| **What she needs from the product** | Dashboard with overdue and due-this-week work (US-07), subjects (US-02), a board that stops her starting too much (US-08), calendar export to her phone (US-10) |

## Persona 2 — Marek, the working student (primary)

| | |
|---|---|
| **Profile** | 24, part-time studies, works 25 h/week in a software company |
| **Devices** | Work laptop, phone; Google Calendar runs his life |
| **Goals** | Fit study work into limited evening hours; know whether the week is realistic |
| **Frustrations** | Underestimates how long labs take; discovers too late that three deadlines fall in one week |
| **Behaviour** | Estimates in hours, works in short focused blocks, likes metrics from his job (he knows Jira) |
| **Quote** | *"Tell me if this week is already full before I promise anything else."* |
| **What he needs from the product** | Estimates and a **workload vs capacity** meter (US-07, US-11), flow metrics (US-12), .ics export to Google Calendar (US-10) |

## Persona 3 — Pani Ewa, the system administrator (secondary)

| | |
|---|---|
| **Profile** | Faculty IT administrator who would host the tool for students |
| **Goals** | Manage accounts, help a student who is locked out, keep the system secure |
| **Needs** | An admin panel (US-13); proof that students cannot see each other's data (NFR-01) |

---

## Persona → user story map

| Story | Ola | Marek | Ewa |
|---|:---:|:---:|:---:|
| US-01 Register & log in | ● | ● | |
| US-02 Subjects | ● | ● | |
| US-03/04/05 Task CRUD + done | ● | ● | |
| US-06 Search & filter | ● | ● | |
| US-07 Dashboard | ● | ● | |
| US-08 Board + WIP limit | ● | | |
| US-09 Calendar | ● | ● | |
| US-10 .ics / CSV export | ● | ● | |
| US-11 Settings (WIP, capacity) | | ● | |
| US-12 Flow metrics | | ● | |
| US-13 Admin panel | | | ● |
