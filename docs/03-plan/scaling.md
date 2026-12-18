# Scaling note — what would change with more people

Concept: **Scaling agile** (Scrum of Scrums, LeSS, SAFe). This project has one developer. The note records how the way of working would scale, for example to a team of 20 as in the course's USMS example.

| Size | Structure | What changes |
|---|---|---|
| 1 person (now) | One person holding the PO, SM and Developer hats | WIP limit 2, self-review checklist, AI as a delegated helper |
| 3–9 people | **One Scrum team** | Real Planning Poker; peer code review (2 approvals); role rotation for the Scrum Master; contribution log |
| 10–20 people (USMS example) | **2–3 teams** with one Product Owner and one Product Backlog (LeSS-style), or a **Scrum of Scrums** | Teams split by **feature** (e.g. *accounts & admin*, *planning: board/calendar*, *insights: dashboard/metrics*) rather than by layer; a shared Definition of Done; a joint Sprint Review; a daily Scrum of Scrums (one delegate per team); integration through the same CI pipeline |
| 50+ people | Framework such as **SAFe** (Agile Release Train, PI Planning) | Only worth the overhead when several products must be coordinated |

**What already scales in this repository:** one board, one specification layer, change proposals as the unit of work, CI quality gates on every pull request, and ADRs for cross-team decisions. A second team could start contributing without changing the process, only the [role matrix](../04-team/role-matrix.md).
