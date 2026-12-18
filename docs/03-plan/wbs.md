# Work Breakdown Structure (WBS)

Concept: **WBS**, the hierarchical decomposition of the **total** project scope into manageable work packages (the 100 % rule: the children of every node add up to 100 % of the parent). The letters A–R are the activities used in the [CPM schedule](schedule-cpm.md).

```
1  Student Task Manager project
├── 1.1  Initiation
│   ├── 1.1.1  Project charter, tooling contract, concept selection ........ A
│   └── 1.1.2  Repository, development environment, CI pipeline ............ F
├── 1.2  Discovery & requirements
│   ├── 1.2.1  Vision, personas, customer journey map, BMC .................. B
│   ├── 1.2.2  MVP definition, product backlog, estimation .................. C
│   └── 1.2.3  SRS, user stories, acceptance criteria ....................... D
├── 1.3  Design
│   └── 1.3.1  Architecture, data model, ADRs ............................... E
├── 1.4  Implementation (one change proposal = one work package)
│   ├── 1.4.1  CP-001/002 accounts, privacy, subjects ........................ G
│   ├── 1.4.2  CP-003 task management ...................................... H
│   ├── 1.4.3  CP-005 dashboard and flow metrics ........................... I
│   ├── 1.4.4  CP-004 Kanban board with WIP limit .......................... J
│   ├── 1.4.5  CP-006 calendar and export .................................. K
│   └── 1.4.6  UI polish and accessibility ................................. L
├── 1.5  Verification
│   └── 1.5.1  System, security, performance and E2E testing ............... M
├── 1.6  Delivery
│   ├── 1.6.1  Release v1.0.0 .............................................. O
│   └── 1.6.2  Documentation dossier ....................................... N
└── 1.7  Closing
    ├── 1.7.1  Final report ................................................ P
    ├── 1.7.2  Presentation and demo rehearsal ............................. Q
    └── 1.7.3  Final demo and defense ...................................... R
```

## Work package dictionary (excerpt)

| WP | Deliverable | Done when | Effort (days) |
|---|---|---|---|
| A | `docs/00-charter/*` | Charter, 4×4 agreement, tooling contract, concept selection committed | 2 |
| D | `docs/02-specs/specs/srs.md`, `user-stories.md` | Every story has Given/When/Then criteria; client has seen them | 3 |
| J | Board page, `board.js`, `api.py`, `services.py` | AC-08.1–08.5 pass in CI, incl. the browser E2E test | 4 |
| M | Test suite + [test-report.md](../05-engineering/test-report.md) | Coverage ≥ 90 %, NFR-01…06 verified | 3 |
| R | Final demo | [demo-script.md](../06-delivery/demo-script.md) executed in class | 1 |

Effort totals 44 working days across 18 work packages. Because work packages run in parallel, the schedule is 33 days ([schedule-cpm.md](schedule-cpm.md)).
