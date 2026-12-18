# Method selection — why Agile (Scrumban) and not Waterfall

Concepts: **SDLC**, **Waterfall**, **Agile**, **Scrum**, **Kanban** · Decision owner: Product Owner (student) · 2026-12-17

## The question

Which delivery approach fits a one-person, one-semester project whose client (the lecturer) gives feedback every week?

## Comparison against this project's conditions

| Condition in this project | Waterfall | Agile (Scrum + Kanban) |
|---|---|---|
| Requirements are **not fixed**: feedback arrives at every consultation | ✗ Assumes fixed requirements; a change means going back a phase | ✓ Changes enter the backlog as change proposals |
| Client wants to **see working software early** (progress show) | ✗ Working software only after implementation and testing | ✓ A usable increment every sprint |
| **No strict regulation** or contract that demands up-front sign-off | Waterfall's main advantage does not apply | ✓ Lightweight artifacts are enough |
| Course sets **2-week sprints** and weekly reports | Does not match | ✓ Matches directly |
| Solo developer with variable time per week | Fixed phase plan breaks easily | ✓ Kanban WIP limits and pull flow absorb variation |
| Risk of building the wrong thing | Discovered late, at acceptance | ✓ Discovered at each Sprint Review (MVP mindset) |

**When Waterfall *would* be preferable:** requirements well understood, fixed and strictly regulated from the start, e.g. a legally prescribed reporting system. None of these hold here.

## Decision

Agile **Scrumban**:

* **Scrum frame:** Product Goal, Product Backlog, 2-week Sprints with a Sprint Goal, Sprint Review with the client, Sprint Retrospective, Definition of Done.
* **Kanban inside the sprint:** a visual board, explicit WIP limits (In progress ≤ 2, Verify ≤ 2) and flow metrics ([board.md](../03-plan/board.md), [wip-policy.md](../03-plan/wip-policy.md)).
* **SDLC phases still exist,** but they repeat in every iteration instead of running once. [concept-selection.md](concept-selection.md#sdlc-mapping) maps each phase to artifacts.

The product reflects the same choice: the application's own board enforces a personal WIP limit, so the user experiences the Kanban idea directly.
