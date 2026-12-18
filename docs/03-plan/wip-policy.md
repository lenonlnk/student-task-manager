# WIP policy and explicit process policies

Concepts: **WIP limits**, **explicit policies**, **pull system**, **flow**

## Why limit work in progress

Little's Law: *average lead time = average WIP ÷ average throughput*. With the same throughput, less work in progress means each item finishes sooner. Fewer parallel items also means less context switching, which matters most for one person studying for several courses.

## Limits

| Where | Limit | Rationale |
|---|---|---|
| Project board: *In progress* | 2 | One main item plus one small item (doc or fix) while waiting for CI |
| Project board: *Verify / review* | 2 | Reviews must not pile up; finish verifying before starting new work |
| Product: each student's *In progress* | 3 (default, configurable 1–10) | Enforced by the server ([ADR-0003](../02-specs/decisions/ADR-0003-wip-limit-enforced-server-side.md)) |

## Explicit policies

1. **Stop starting, start finishing:** when a column is full, help the work to the right (verify, review, document) before pulling new work.
2. **Pull, don't push:** the next item comes from the top of *Ready*.
3. **Blocked items** keep their WIP slot, get the `blocked` label and a comment, and are raised in the next weekly report.
4. **Expedite lane:** a production bug may exceed the limit by one; it is noted in the weekly report.
5. **Done means Done:** an item moves to *Done* only when the [Definition of Done](definition-of-done.md) is met.
