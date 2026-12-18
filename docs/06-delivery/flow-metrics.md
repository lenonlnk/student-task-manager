# Flow metrics

Concepts: **Kanban flow metrics**: WIP, lead time, cycle time, throughput, cumulative flow

## Definitions used in this project

| Metric | Definition | Why it matters |
|---|---|---|
| **WIP** | Items in *In progress* + *Verify* right now | High WIP leads to long lead times (Little's Law) |
| **Lead time** | Item created → Done | What the "customer" waits |
| **Cycle time** | Work started (first move to *In progress*) → Done | How fast work flows once started |
| **Throughput** | Items finished per week | The team's real delivery rate |
| **Cumulative flow** | Items per column per day, stacked | Widening bands show bottlenecks |

## Measured inside the product (for each student)
The dashboard computes WIP, throughput (7 days) and average lead and cycle time (30 days) from the `started_at` / `completed_at` timestamps (`tasks/metrics.py`, verified by `test_metrics.FlowMetricsTests`). With the demo data: WIP 2/3, throughput 5, average lead time 5.3 days, average cycle time 1.8 days.

## Measured for the project (GitHub Projects)
GitHub Projects records when an issue changes column. At each weekly report:

| Week | Throughput (issues → Done) | Avg cycle time (days) | WIP at report time | Blocked items |
|---|---|---|---|---|
| W51 | *board not created yet (planned for W52)* | | | |

*Cumulative flow:* count the issues per column every Friday and add a row; plotting the table as a stacked area chart gives the CFD.

## How the numbers are used
* Cycle time rising → reduce WIP or split items.
* Throughput dropping → check for blocked items and impediments (Scrum Master hat).
* The comparison of cycle time before and after the WIP limit is the evidence for hypothesis H2 ([mvp.md](../01-discovery/mvp.md)).
