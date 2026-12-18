# Schedule — Gantt chart and Critical Path Method (CPM)

Concepts: **Gantt chart**, **milestones**, **Critical Path Method**, **slack (float)**

The schedule is **computed**, not drawn by hand: [`cpm.py`](cpm.py) runs a forward pass (earliest start/finish), a backward pass (latest start/finish) and derives the slack of each activity. Run it with `python docs/03-plan/cpm.py`.

![Gantt chart with critical path](img/gantt-cpm.png)

## CPM table (working days; 5 days = 1 week)

| ID | Activity | Dur | Predecessors | ES | EF | LS | LF | Slack |
|---|---|---|---|---|---|---|---|---|
| **A** | Project charter, tooling contract, concept selection | 2 | — | 0 | 2 | 0 | 2 | **0** |
| **B** | Discovery: vision, personas, CJM, BMC | 3 | A | 2 | 5 | 2 | 5 | **0** |
| **C** | MVP definition, product backlog, estimation | 2 | B | 5 | 7 | 5 | 7 | **0** |
| **D** | SRS, user stories, acceptance criteria | 3 | C | 7 | 10 | 7 | 10 | **0** |
| **E** | Architecture, data model, ADRs | 2 | D | 10 | 12 | 10 | 12 | **0** |
| F | Repository, dev environment, CI pipeline | 1 | A | 2 | 3 | 11 | 12 | 9 |
| **G** | CP-001/002 accounts and subjects | 3 | E, F | 12 | 15 | 12 | 15 | **0** |
| **H** | CP-003 task management | 4 | G | 15 | 19 | 15 | 19 | **0** |
| I | CP-005 dashboard and flow metrics | 3 | H | 19 | 22 | 20 | 23 | 1 |
| **J** | CP-004 Kanban board with WIP limit | 4 | H | 19 | 23 | 19 | 23 | **0** |
| K | CP-006 calendar and export | 2 | H | 19 | 21 | 21 | 23 | 2 |
| **L** | UI polish and accessibility | 2 | I, J, K | 23 | 25 | 23 | 25 | **0** |
| **M** | System, security, performance and E2E testing | 3 | L | 25 | 28 | 25 | 28 | **0** |
| N | Documentation dossier | 4 | E | 12 | 16 | 24 | 28 | 12 |
| O | Release v1.0.0 | 1 | M | 28 | 29 | 29 | 30 | 1 |
| **P** | Final report | 2 | M, N | 28 | 30 | 28 | 30 | **0** |
| **Q** | Presentation and demo rehearsal | 2 | O, P | 30 | 32 | 30 | 32 | **0** |
| **R** | Final demo and defense | 1 | Q | 32 | 33 | 32 | 33 | **0** |

**Critical path:** A → B → C → D → E → G → H → J → L → M → P → Q → R = **33 working days (6.6 weeks)**.
Any delay on these activities delays the final demo one-for-one. The 4-sprint frame (W01–W08 = 40 days) leaves a **7-day project buffer**, with W09–W10 reserved for the final demo.

## Milestones

| Milestone | Day (EF) | Week |
|---|---|---|
| M2 Specification baselined (end of D) | 10 | W02 |
| M3 MVP increment ready for review (end of M) | 28 | W06 |
| M5 Release v1.0.0 (O) | 29 | W06 |
| M6 Final demo (R) | 33 | W07 (+ buffer → W10 at the latest) |

## Plan vs. actual — how AI changed the critical path

The table above is the **conventional model**: one developer implementing everything by hand. The real project went differently:

* Activities **G–M (implementation and testing: 21 days of effort, 16 of them on the critical path, days 12–28)** were completed in **one AI-assisted iteration on 2026-12-17**, together with large parts of B–E and N. The work is logged in the [AI usage log](../07-ai/ai-usage-log.md); the delivered behaviour is checked by the automated tests (136, all passing).
* The critical path now runs through activities that **cannot be delegated**: the student's **review and understanding** of the code, **client acceptance** at the Sprint Review, the student's own change proposal (CP-007), the **report**, and the **defense** (P → Q → R).
* Lesson for the retrospective: with GenAI, the bottleneck moves from *producing* code to *verifying and owning* it. Risk R5 ("cannot explain the code at the defense") became the risk to manage most actively.
