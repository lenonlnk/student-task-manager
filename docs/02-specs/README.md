# Specification layer (spec-first)

Concept: **Spec-first loop**. One specification layer for the whole project:

| Folder / file | What it holds |
|---|---|
| [`specs/`](specs/) | **Living specification**: the current truth about the system ([srs.md](specs/srs.md)) |
| [`changes/`](changes/) | **Change proposals** (CP-xxx). A new idea or requirements change enters here first |
| [`changes/archive/`](changes/archive/) | Proposals accepted by the client; their delta is merged into `specs/` |
| [`user-stories.md`](user-stories.md) | User stories with acceptance criteria (Given/When/Then) |
| [`traceability-matrix.md`](traceability-matrix.md) | Requirement → story → acceptance criterion → test → change proposal |
| [`decisions/`](decisions/README.md) | Architecture Decision Records (ADR-0001 … ADR-0007) |

## The loop

![Spec-first loop](img/specloop.png)

1. **Propose:** write `changes/CP-xxx-name.md` (why, what).
2. **Spec delta:** in the proposal, list exactly what is ADDED / MODIFIED / REMOVED compared with `specs/`.
3. **Tasks:** the delta produces tasks, which become issues on the board.
4. **Implement:** feature branch `feature/CP-xxx-...`, then a pull request using the template.
5. **Verify:** automated tests named after the acceptance criteria, plus a client review of the increment.
6. **Archive:** after the client accepts, move the proposal to `changes/archive/` and update `specs/`.

**Rules:** no code without a specification; no "delivery" artifact without a change proposal; no merge without acceptance criteria and their verification.

## Status of the proposals (2026-12-17)

| Proposal | Capability | Stage |
|---|---|---|
| [CP-001](changes/CP-001-accounts-and-privacy.md) | Accounts, authentication, privacy, admin | ✅ verify done → archive after client acceptance |
| [CP-002](changes/CP-002-subjects.md) | Subjects | ✅ verify done → archive after client acceptance |
| [CP-003](changes/CP-003-task-management.md) | Task management, list, search | ✅ verify done → archive after client acceptance |
| [CP-004](changes/CP-004-kanban-board-wip-limit.md) | Kanban board with WIP limit, settings | ✅ verify done → archive after client acceptance |
| [CP-005](changes/CP-005-dashboard-and-flow-metrics.md) | Dashboard and flow metrics | ✅ verify done → archive after client acceptance |
| [CP-006](changes/CP-006-calendar-and-export.md) | Calendar view, .ics and CSV export | ✅ verify done → archive after client acceptance |
| [CP-007](changes/CP-007-search-by-subject-name.md) | Search also matches the subject name | 📝 proposed (next sprint) |

The six v1.0 proposals are written into `specs/srs.md` as **"v1.0 — verified, pending client acceptance"**. If the client rejects part of an increment, the matching requirement goes back to *proposed* and the SRS is corrected in the same pull request.
