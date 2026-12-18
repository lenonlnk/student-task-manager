# Concept selection — which course concepts are used, and where they leave a trace

The course asks for a *deliberate* selection of concepts from the worksheet (`worksheets/agile_concepts_ai.html`, W01–W10), each **proved in practice with a trace in the repository**. This table is the contract for that.

> **Naming note.** The worksheet file itself was not in the project materials. Concept names follow the course handouts (*SDLC & methodologies, Scrum, Planning–estimation–risk, Requirements & engineering tools, Kanban, GenAI*). If a worksheet name differs, the *Trace* column still holds. Only the label needs aligning. The handout says the worksheet lists **32 concepts**; this table has 35 rows, so some rows may turn out to be parts of one worksheet concept. **To do before the defense (student):** map every row to its worksheet concept, merge rows where needed, and update the count in the report and on the deck's concept slide.

**Depth legend:** ●●● used to make real decisions, enforced or measured · ●● documented and applied · ● documented.

## Selected concepts (35)

| ID | Concept | Area | Why it is relevant here | Trace in the repository | Depth |
|---|---|---|---|---|---|
| C01 | SDLC phases | Methodology | Every activity is mapped to a phase, and the phases repeat each sprint | [SDLC mapping](#sdlc-mapping), [schedule-cpm.md](../03-plan/schedule-cpm.md) | ●● |
| C02 | Waterfall vs Agile (method choice) | Methodology | The choice is justified against this project's conditions | [method-selection.md](method-selection.md) | ●● |
| C03 | Agile values and principles | Methodology | Working software early, responding to change | [agreement-4x4.md](agreement-4x4.md), [method-selection.md](method-selection.md) | ●● |
| C04 | Product vision and Product Goal | Discovery | One goal that every backlog item must serve | [vision.md](../01-discovery/vision.md), [product-backlog.md](../03-plan/product-backlog.md) | ●● |
| C05 | Personas | Discovery | Stories are written for named personas | [personas.md](../01-discovery/personas.md) | ●● |
| C06 | Customer Journey Map | Discovery | Pain points became features (dashboard, WIP limit, .ics) | [customer-journey-map.md](../01-discovery/customer-journey-map.md) | ●● |
| C07 | Business Model Canvas | Discovery | Value proposition, segments and costs on one page | [business-model-canvas.md](../01-discovery/business-model-canvas.md) | ● |
| C08 | MVP and Build–Measure–Learn | Discovery | MoSCoW cut of scope; hypotheses with measures | [mvp.md](../01-discovery/mvp.md) | ●●● |
| C09 | SRS: functional requirements | Requirements | FR-01…FR-17, each traced to stories and tests | [srs.md](../02-specs/specs/srs.md) | ●●● |
| C10 | Non-functional requirements (measurable) | Requirements | NFR-01…NFR-06 with targets **and measured results** | [srs.md](../02-specs/specs/srs.md#4-non-functional-requirements), [test-report.md](../05-engineering/test-report.md) | ●●● |
| C11 | User stories (INVEST) | Requirements | 13 delivered + 9 future stories | [user-stories.md](../02-specs/user-stories.md) | ●●● |
| C12 | Acceptance criteria (Given/When/Then) | Requirements | 41 criteria, each verified by a named test | [user-stories.md](../02-specs/user-stories.md), [traceability-matrix.md](../02-specs/traceability-matrix.md) | ●●● |
| C13 | Spec-first loop (living spec + change proposals) | Requirements | Every capability entered as a change proposal | [02-specs/README.md](../02-specs/README.md), [changes/](../02-specs/changes/) | ●●● |
| C14 | Architecture Decision Records | Engineering | 7 decisions with context, options and consequences | [decisions/](../02-specs/decisions/README.md) | ●●● |
| C15 | Scrum roles (PO, SM, Developers) | Scrum | Three hats held by one person; responsibilities explicit | [role-matrix.md](../04-team/role-matrix.md) | ●● |
| C16 | Scrum artifacts and commitments | Scrum | Product Backlog → Product Goal, Sprint Backlog → Sprint Goal, Increment → DoD | [product-backlog.md](../03-plan/product-backlog.md), [sprint-plan.md](../03-plan/sprint-plan.md), [definition-of-done.md](../03-plan/definition-of-done.md) | ●●● |
| C17 | Scrum events | Scrum | Sprint, Planning, Daily, Review (with client), Retrospective, adapted for solo work | [sprint-plan.md](../03-plan/sprint-plan.md), [reviews/](../06-delivery/reviews/), [retro-logs/](../04-team/retro-logs/) | ●● |
| C18 | Definition of Done (+ Definition of Ready) | Scrum | Built into the PR template and enforced by CI gates | [definition-of-done.md](../03-plan/definition-of-done.md), [PR template](../../.github/pull_request_template.md) | ●●● |
| C19 | Kanban board (visualisation) | Kanban | Project board design **and** a Kanban board inside the product | [board.md](../03-plan/board.md), app `/board/` | ●●● |
| C20 | WIP limits and explicit policies | Kanban | Limits on the project board; the product enforces a personal WIP limit (HTTP 409) | [wip-policy.md](../03-plan/wip-policy.md), [ADR-0003](../02-specs/decisions/ADR-0003-wip-limit-enforced-server-side.md), `tasks/services.py` | ●●● |
| C21 | Flow metrics (lead time, cycle time, throughput) | Kanban | Measured for the project and computed by the product's dashboard | [flow-metrics.md](../06-delivery/flow-metrics.md), `tasks/metrics.py` | ●●● |
| C22 | Story points and Planning Poker | Planning | Relative sizing on the Fibonacci scale against reference stories | [estimation.md](../03-plan/estimation.md) | ●● |
| C23 | Prioritisation (MoSCoW, backlog ordering) | Planning | Decides the MVP cut and the release plan | [product-backlog.md](../03-plan/product-backlog.md), [mvp.md](../01-discovery/mvp.md) | ●●● |
| C24 | Work Breakdown Structure | Planning | 100 % rule, work packages A–R | [wbs.md](../03-plan/wbs.md) | ●● |
| C25 | Gantt chart and milestones | Planning | Schedule with sprints, milestones and buffer | [schedule-cpm.md](../03-plan/schedule-cpm.md) | ●● |
| C26 | Critical Path Method | Planning | **Computed** by a script (forward/backward pass, slack) | [cpm.py](../03-plan/cpm.py), [schedule-cpm.md](../03-plan/schedule-cpm.md) | ●●● |
| C27 | Capacity, velocity and roadmap | Planning | Capacity in hours and story points; Now/Next/Later roadmap | [capacity.md](../03-plan/capacity.md), [roadmap.md](../03-plan/roadmap.md) | ●● |
| C28 | Risk management (P × I; avoid, mitigate, transfer, accept) | Risk | 12 risks, all four response types used, heat map | [risk-register.md](../03-plan/risk-register.md) | ●●● |
| C29 | Scaling agile | Planning | What would change with more teams (Scrum of Scrums, LeSS/SAFe) | [scaling.md](../03-plan/scaling.md) | ● |
| C30 | Git branching, pull requests, code review | Engineering | main/develop/feature/*, PR template, review checklist, branch protection | [git-workflow.md](../05-engineering/git-workflow.md), [code-review-checklist.md](../05-engineering/code-review-checklist.md) | ●● |
| C31 | Continuous Integration / Continuous Delivery | Engineering | 4 CI jobs with quality gates; tag-triggered release workflow | [ci-cd.md](../05-engineering/ci-cd.md), [`.github/workflows/`](../../.github/workflows/) | ●●● |
| C32 | Automated testing (test pyramid, coverage gate) | Engineering | 136 tests across unit, integration, security, performance, acceptance and E2E levels; 98 % coverage | [test-strategy.md](../05-engineering/test-strategy.md), [test-report.md](../05-engineering/test-report.md) | ●●● |
| C33 | Team canvas, working agreements, role matrix | Team | Explicit rules for the student, the AI assistant and the client | [team-canvas.md](../04-team/team-canvas.md), [working-agreements.md](../04-team/working-agreements.md), [role-matrix.md](../04-team/role-matrix.md) | ●● |
| C34 | Retrospectives / continuous improvement | Team | Improvement actions tracked between iterations | [retro-logs/](../04-team/retro-logs/), [final-retrospective.md](../08-retrospective/final-retrospective.md) | ●● |
| C35 | Generative and agentic AI in the SDLC | AI | AI as a delegated team member: logged, verified, reflected on | [ai-usage-log.md](../07-ai/ai-usage-log.md), [ai-reflection.md](../07-ai/ai-reflection.md), [ai-guidelines.md](../07-ai/ai-guidelines.md) | ●●● |

## Concepts deliberately *not* selected

| Concept | Reason |
|---|---|
| Team-level practices (role rotation, peer review between members, contribution log) | Individual project. Peer review is replaced by a self-review checklist plus automated gates, and the AI's output is reviewed as if it came from a teammate ([working-agreements.md](../04-team/working-agreements.md)). |
| Full SAFe implementation | Disproportionate for one developer; covered only as a scaling note ([scaling.md](../03-plan/scaling.md)). |

## SDLC mapping

| SDLC phase | Activities in this project | Artifacts |
|---|---|---|
| Requirements | Discovery, MVP cut, SRS, user stories, acceptance criteria | `01-discovery/`, `02-specs/` |
| Design | Architecture, data model, task workflow, ADRs, UI conventions | `05-engineering/architecture.md`, `02-specs/decisions/` |
| Implementation | Change proposals implemented on feature branches | `accounts/`, `tasks/`, `templates/`, `static/` |
| Testing | Unit, integration, security, performance, acceptance, E2E; CI gates | `*/tests/`, `05-engineering/test-report.md` |
| Deployment | One-click start scripts, tag-triggered release workflow, release notes | `start.bat`, `start.sh`, `.github/workflows/release.yml`, `06-delivery/releases/` |
| Maintenance | Dependabot updates, backlog of change proposals, retrospectives | `.github/dependabot.yml`, `02-specs/changes/`, `04-team/retro-logs/` |

In Scrumban these phases are not run once. Each change proposal goes through all of them inside a sprint.
