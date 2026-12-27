# Project dossier — index

**Student Task Manager** · Team Project of IT Systems ("Crafting Value with Modern Teams") · Lenon Kadozora · 2026

This index links **every artifact to the concept it documents** (course rule: *the repository is the dossier*). Concept IDs C01–C35 refer to [concept-selection.md](00-charter/concept-selection.md), which also explains why each concept was chosen and how deeply it is used.

**Start here:** [project charter](00-charter/project-charter.md) → [concept selection](00-charter/concept-selection.md) → [SRS](02-specs/specs/srs.md) → [traceability matrix](02-specs/traceability-matrix.md) → [test report](05-engineering/test-report.md) → [AI usage log](07-ai/ai-usage-log.md).

## 00 — Charter
| Artifact | Concepts |
|---|---|
| [project-charter.md](00-charter/project-charter.md): purpose, SMART objectives, scope, stakeholders, milestones | C01 SDLC, C04 Product Goal |
| [method-selection.md](00-charter/method-selection.md): Waterfall vs Agile for this project | C02 Waterfall vs Agile, C03 Agile values |
| [agreement-4x4.md](00-charter/agreement-4x4.md): four areas × four commitments | C33 Working agreements, C03 |
| [tooling.md](00-charter/tooling.md): one tool per concern (tooling contract) | C14 ADR, C31 CI/CD |
| [concept-selection.md](00-charter/concept-selection.md): the 35 concepts, their traces and the SDLC mapping | all, C01 |

## 01 — Discovery
| Artifact | Concepts |
|---|---|
| [vision.md](01-discovery/vision.md): vision statement, Product Goal, alternatives | C04 Vision / Product Goal |
| [personas.md](01-discovery/personas.md): Ola, Marek, Ewa + persona → story map | C05 Personas |
| [customer-journey-map.md](01-discovery/customer-journey-map.md): stages, pains, opportunities → features | C06 CJM |
| [business-model-canvas.md](01-discovery/business-model-canvas.md): the nine blocks | C07 BMC |
| [mvp.md](01-discovery/mvp.md): hypotheses H1–H4, MoSCoW cut, Build–Measure–Learn | C08 MVP, C23 MoSCoW |

## 02 — Specification (spec-first)
| Artifact | Concepts |
|---|---|
| [02-specs/README.md](02-specs/README.md): the loop and the status of every proposal | C13 Spec-first loop |
| [specs/srs.md](02-specs/specs/srs.md): **living specification**, FR-01…FR-17, NFR-01…NFR-06 (measurable) | C09 FR, C10 NFR |
| [user-stories.md](02-specs/user-stories.md): 13 stories, 41 Given/When/Then criteria, INVEST check, future stories | C11 User stories, C12 Acceptance criteria, C22 Story points |
| [traceability-matrix.md](02-specs/traceability-matrix.md): requirement → story → criterion → **test** → CP (generated) | C09, C12, C32 |
| [changes/](02-specs/changes/): CP-001…CP-006 (verified) and CP-007 (implemented, waiting for acceptance); [archive/](02-specs/changes/archive/README.md) | C13 |
| [decisions/](02-specs/decisions/README.md): ADR-0001…ADR-0007 | C14 ADR |

## 03 — Plan
| Artifact | Concepts |
|---|---|
| [product-backlog.md](03-plan/product-backlog.md): ordered backlog, Product Goal, Definition of Ready | C16 Scrum artifacts, C23 Prioritisation |
| [estimation.md](03-plan/estimation.md): story points, reference stories, Planning Poker (solo adaptation) | C22 Story points / Planning Poker |
| [wbs.md](03-plan/wbs.md): work breakdown structure, work packages A–R | C24 WBS |
| [schedule-cpm.md](03-plan/schedule-cpm.md) + [cpm.py](03-plan/cpm.py): Gantt chart, **computed** critical path, plan vs actual | C25 Gantt, C26 CPM, C01 |
| [risk-register.md](03-plan/risk-register.md): 12 risks, P × I, heat map, all four response strategies | C28 Risk management |
| [board.md](03-plan/board.md): GitHub Projects columns and policies | C19 Kanban board |
| [wip-policy.md](03-plan/wip-policy.md): WIP limits and explicit policies | C20 WIP limits |
| [definition-of-done.md](03-plan/definition-of-done.md): DoD (CI-enforced) and DoR | C18 DoD |
| [capacity.md](03-plan/capacity.md): capacity, focus factor, velocity | C27 Capacity / velocity |
| [sprint-plan.md](03-plan/sprint-plan.md): Sprint Goals 1–4, Scrum events (solo adaptation) | C16, C17 Scrum events |
| [roadmap.md](03-plan/roadmap.md): Now / Next / Later | C27 Roadmap |
| [scaling.md](03-plan/scaling.md): from 1 to 20+ people | C29 Scaling agile |

## 04 — Team
| Artifact | Concepts |
|---|---|
| [team-canvas.md](04-team/team-canvas.md) | C33 Team canvas |
| [role-matrix.md](04-team/role-matrix.md): RACI with PO / SM / Dev hats, client, AI | C15 Scrum roles, C33 |
| [working-agreements.md](04-team/working-agreements.md) | C33 Working agreements |
| [retro-logs/](04-team/retro-logs/README.md): retrospective #1 + template | C34 Retrospectives |

## 05 — Engineering
| Artifact | Concepts |
|---|---|
| [architecture.md](05-engineering/architecture.md): three tiers, ERD, state machine, request flow, API, security design, **code map** | C01 (design), C14 |
| [coding-standards.md](05-engineering/coding-standards.md) | C30 Code quality |
| [git-workflow.md](05-engineering/git-workflow.md): branching, PRs, branch protection | C30 Git / PR / code review |
| [code-review-checklist.md](05-engineering/code-review-checklist.md) | C30 |
| [test-strategy.md](05-engineering/test-strategy.md): test pyramid, levels, how to run | C32 Automated testing |
| [test-report.md](05-engineering/test-report.md): results, **measured** NFRs, coverage, defects | C32, C10 |
| [ci-cd.md](05-engineering/ci-cd.md) + [`.github/workflows/`](../.github/workflows/) | C31 CI/CD |
| [screenshots/](05-engineering/screenshots/): the running prototype | working project |
| The prototype itself: [`accounts/`](../accounts/), [`tasks/`](../tasks/), [`templates/`](../templates/), [`static/`](../static/), see the [root README](../README.md) | working project |

## 06 — Delivery
| Artifact | Concepts |
|---|---|
| [weekly/](06-delivery/weekly/README.md): weekly reports (W51) + template | C17 Scrum events, C13 loop stages |
| [demo-script.md](06-delivery/demo-script.md): final demo and backup plan | C17 Sprint Review |
| [reviews/](06-delivery/reviews/README.md): Sprint 1 Review agenda and acceptance table | C17, C16 Increment |
| [releases/RELEASE_NOTES.md](06-delivery/releases/RELEASE_NOTES.md) + [CHANGELOG](../CHANGELOG.md) | C31 Continuous Delivery |
| [flow-metrics.md](06-delivery/flow-metrics.md): definitions; measured in the product and on the board | C21 Flow metrics |
| [evidence/](06-delivery/evidence/README.md): screenshots of the board, CI runs, a merged pull request and the release on GitHub | C19–C20 Kanban board and WIP limits, C30 Git and pull requests, C31 CI/CD |

## 07 — AI
| Artifact | Concepts |
|---|---|
| [ai-usage-log.md](07-ai/ai-usage-log.md): tool, task, intent, outcome, verification, **human decision** | C35 GenAI / agentic AI |
| [ai-reflection.md](07-ai/ai-reflection.md): where AI helped, failed, and where human judgement decides | C35 |
| [ai-guidelines.md](07-ai/ai-guidelines.md): what may and may not be delegated | C35 |

## 08 — Retrospective
| Artifact | Concepts |
|---|---|
| [final-retrospective.md](08-retrospective/final-retrospective.md) | C34 |
| [self-assessment.md](08-retrospective/self-assessment.md) | assessment criteria |

## Conventions
* IDs: FR-xx / NFR-xx requirements · US-xx stories · AC-xx.y acceptance criteria · CP-xxx change proposals · ADR-xxxx decisions · R-xx risks · C-xx concepts.
* Diagrams are written as code in [diagrams/](diagrams/README.md) (Mermaid) and stored as PNG in the `img/` folders. The Gantt chart and the risk heat map are generated from the data in `cpm.py` and the risk register.
* Dates use ISO 8601 (YYYY-MM-DD). Week numbers W00–W10 refer to the course calendar.
