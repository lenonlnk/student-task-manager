# Project board (GitHub Projects)

Concepts: **Kanban board (visualisation)**, **WIP limits**, **flow**. One board for the whole project ([ADR-0005](../02-specs/decisions/ADR-0005-github-single-toolchain.md)).

![Board columns and policies](img/board.png)

## Columns and policies

| Column | Entry policy | WIP limit |
|---|---|---|
| **Backlog** | Any idea, ordered by the PO | — |
| **Ready** | Meets the Definition of Ready (story, criteria, estimate, change proposal) | — |
| **In progress** | Pulled by the developer; feature branch created | **2** |
| **Verify / review** | PR open; CI running; self-review with the checklist | **2** |
| **Done** | Meets the Definition of Done; merged; criteria verified | — |

Items are **pulled**, never pushed: a new item enters *In progress* only when the column is below its limit. Blocked items get the `blocked` label and a comment explaining why ([wip-policy.md](wip-policy.md)).

## Fields and labels

* Fields: *Status* (columns above), *Sprint* (iteration field: Sprint 1–4), *Story points* (number), *MoSCoW* (single select), *Change proposal* (text).
* Labels: `user story`, `bug`, `change proposal`, `tech debt`, `blocked`, `docs`.

## Setting it up (once)

1. Create the repository on GitHub and push the code ([git-workflow.md](../05-engineering/git-workflow.md)).
2. Create a project (*Your projects → New project → Board*) and link it to the repository (repository tab *Projects*). Make the columns match the table above: rename *Todo* to *Backlog* and add *Ready* and *Verify / review* (the **+** right of the last column).
3. Create the issues from the backlog automatically:
   ```bash
   gh auth login
   python scripts/create_github_issues.py            # dry run: prints what would be created
   python scripts/create_github_issues.py --create   # creates labels and issues
   ```
4. Add the issues to the project (*+ Add item*, type `#` and pick the repository), set the *Sprint* and *Story points* fields, and set the column WIP limits (column menu *⋯ → Set column limit*: 2 on *In progress*, 2 on *Verify / review*).

## The same idea inside the product

The application gives students the same tool: a personal board with a WIP limit that the server enforces (HTTP 409 when exceeded). So the concept is used twice: to run the project, and as a feature for users.
