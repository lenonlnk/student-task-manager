# Capacity and velocity

Concepts: **Capacity planning**, **velocity**, **focus factor**

## Capacity of the team (one person)

| Item | Value | Note |
|---|---|---|
| Hours available for this course per week | 10 h | Assumption; adjust to the real timetable each sprint |
| Sprint length | 2 weeks | Set by the course |
| Gross hours per sprint | 20 h | |
| Focus factor | 0.7 | Consultations, context switching, learning |
| **Net capacity per sprint** | **14 h** | |
| Planned absences | Christmas break and exam session | Lower capacity in those sprints |

## Velocity

Velocity = story points *done* (meeting the DoD) per sprint. It is measured, not planned.

| Sprint | Planned SP | Done SP | Note |
|---|---|---|---|
| Sprint 1 | 42 | 42 (verified, pending acceptance) | **Not representative**: implementation was AI-accelerated in one iteration (see [schedule-cpm.md](schedule-cpm.md#plan-vs-actual--how-ai-changed-the-critical-path)) |
| Sprint 2 | *to be planned* | | Use the student's own throughput on CP-007 and the feedback items as the first honest baseline |

**Lesson:** a velocity produced by AI-generated code says little about the *student's* capacity to review, understand and change that code. From Sprint 2 the plan uses the student's own measured pace. The flow metrics (cycle time per item) are a better guide than story points for a one-person team ([flow-metrics.md](../06-delivery/flow-metrics.md)).

## The same idea inside the product

Each student sets a **weekly capacity** in Settings. The dashboard compares it with the estimated hours of open tasks due in the next 7 days, showing ok, near capacity (≥ 80 %) or over capacity (> 100 %).
