# Diagrams as code

The diagrams in this dossier are written in **Mermaid** (`*.mmd`) and kept under version control like code. The PNG copies in the `img/` folders were rendered from these sources.

| Source | Used in |
|---|---|
| `architecture.mmd` | [architecture.md](../05-engineering/architecture.md) |
| `erd.mmd` | [architecture.md](../05-engineering/architecture.md#3-data-model) |
| `states.mmd` | [architecture.md](../05-engineering/architecture.md#4-task-workflow-state-machine) |
| `cicd.mmd` | [ci-cd.md](../05-engineering/ci-cd.md) |
| `specloop.mmd` | [02-specs/README.md](../02-specs/README.md) |
| `board.mmd` | [board.md](../03-plan/board.md) |

The **use case diagram** needs UML notation (actors, ellipses, «include»), which Mermaid does not have. It is drawn in code instead, by `use_cases()` in [scripts/make_charts.py](../../scripts/make_charts.py), and used in [architecture.md](../05-engineering/architecture.md#2-use-cases).

**Edit and preview:** paste a file into https://mermaid.live, or put it in a Markdown code block marked `mermaid`, which GitHub renders directly.
**Re-render to PNG:** `npx -p @mermaid-js/mermaid-cli mmdc -i erd.mmd -o ../05-engineering/img/erd.png -s 2`
