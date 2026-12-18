# Estimation — story points and Planning Poker

Concepts: **Story points**, **Planning Poker**, **relative estimation**, **Fibonacci scale**

## Why story points and not hours

Story points estimate **complexity + volume + risk** *relative to other stories*. They do not measure elapsed time, which depends on who does the work and, in this project, on how much is delegated to AI. Relative sizing also reduces anchoring: comparing "is it bigger than US-03?" is easier and more consistent than guessing hours. Hours are still used, but only for *capacity* ([capacity.md](capacity.md)) and in the product itself (task estimates).

## Scale and reference stories

Fibonacci cards: **1, 2, 3, 5, 8, 13** (`?` = cannot estimate, split or spike first).

| Reference | Story | Points | Why it is the anchor |
|---|---|---|---|
| Smallest | US-05 Mark done / re-open | **1** | One POST action, one model rule, two tests |
| Medium | US-03 Create a task | **3** | Model + form with validation + view + template, several rules |

## Estimates with rationale

| Story | SP | Complexity | Volume | Risk / uncertainty |
|---|---|---|---|---|
| US-01 Register & log in | 3 | Low (Django auth) | Forms, templates, settings, profile signal | Security details (redirects, CSRF) |
| US-02 Subjects | 2 | Low | One model, list + edit + delete | Unique name per user |
| US-03 Create a task | 3 | Medium | Reference story | Deadline rule edge cases |
| US-04 Edit & delete | 2 | Low | Reuses the form from US-03 | Editing overdue tasks |
| US-05 Done / re-open | 1 | Low | Reference story | — |
| US-06 Search, filter, sort | 5 | Medium | 5 filters, 4 sorts, pagination | Query performance (N+1) |
| US-07 Dashboard | 5 | Medium | 4 tiles, 3 lists, meters | Correct date maths |
| US-08 Board + WIP limit | 8 | **High** | Template, JS drag and drop, JSON API, service rule | JS without tests by default, HTTP 409 handling, accessibility of drag and drop |
| US-09 Calendar | 3 | Medium | Month grid, navigation | Year boundaries |
| US-10 Export .ics / CSV | 3 | Medium | RFC 5545 writer | Escaping and folding rules |
| US-11 Settings | 2 | Low | One form | — |
| US-12 Flow metrics | 3 | Medium | Timestamps + averages | Definitions (lead vs cycle time) |
| US-13 Admin panel | 1 | Low | Django admin registration | — |
| TS-01 Demo data | 1 | Low | One command | Must never run in production |

**Total: 42 SP** (41 SP of user stories + 1 SP technical story).

## How Planning Poker is run in this project

**In a team:** each member chooses a card privately, everyone reveals at the same time (so nobody anchors on the first number), the highest and lowest estimators explain their reasoning, and the team re-votes until it converges.

**Adapted for an individual project (honest description):**
1. The initial estimates above were proposed with AI assistance, by relative sizing against the two reference stories. That is recorded in the [AI usage log](../07-ai/ai-usage-log.md).
2. **The student re-estimates every story independently, without looking at the table**, then compares. Any story where the two estimates differ by more than one card is discussed (written down) and re-estimated. This gives a "second voter" without a team.
3. After Sprint 2 the estimates are compared with the actual effort to calibrate future estimates (velocity).

| Story | AI-assisted estimate | Student's blind estimate | Agreed |
|---|---|---|---|
| *(fill in during Sprint Planning 2)* | | | |
