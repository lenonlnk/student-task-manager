# Tooling contract — one tool per concern

Rule from the course handout: **one tool per concern. Adding a tool requires an ADR.** Tools are the background, not the subject.

| Concern | Tool (the only one) | Where | Decided in |
|---|---|---|---|
| Source code & dossier | Git + GitHub repository | this repository | [ADR-0005](../02-specs/decisions/ADR-0005-github-single-toolchain.md) |
| Board (backlog, sprint, flow) | GitHub Projects + Issues | project board linked to the repo | [ADR-0005](../02-specs/decisions/ADR-0005-github-single-toolchain.md) |
| Specification layer | Plain Markdown, spec-first loop | `docs/02-specs/` | [ADR-0007](../02-specs/decisions/ADR-0007-spec-first-with-plain-markdown.md) |
| CI/CD | GitHub Actions | `.github/workflows/` | [ADR-0005](../02-specs/decisions/ADR-0005-github-single-toolchain.md) |
| Language & framework | Python 3.10+ / Django 5.2 LTS | `config/`, `accounts/`, `tasks/` | [ADR-0001](../02-specs/decisions/ADR-0001-django-lts-server-rendered.md) |
| Database | SQLite by default, MySQL 8 / MariaDB optional | `config/settings.py` | [ADR-0002](../02-specs/decisions/ADR-0002-sqlite-default-mysql-optional.md) |
| Front end | HTML5, CSS3, vanilla JavaScript (no framework, no CDN) | `templates/`, `static/` | [ADR-0006](../02-specs/decisions/ADR-0006-no-frontend-framework-offline.md) |
| Tests & coverage | Django test runner + coverage.py; Playwright for one browser E2E test | `*/tests/` | [test-strategy.md](../05-engineering/test-strategy.md) |
| Code standard | Ruff (lint + format) | `pyproject.toml` | [coding-standards.md](../05-engineering/coding-standards.md) |
| Diagrams | Mermaid ("diagrams as code"), rendered to PNG | `docs/**/img/` | — (renders natively on GitHub) |
| Generative AI | Claude (Anthropic), used through claude.ai | logged in `docs/07-ai/` | [ai-guidelines.md](../07-ai/ai-guidelines.md) |

## Explicitly *not* used, to keep one tool per concern

* No second board (Trello, Jira) next to GitHub Projects. The USMS example used Trello; this project uses GitHub Projects so that board, code, reviews and CI live in one place.
* No openspec.dev / Spec Kit CLI. Plain Markdown follows the same loop without adding a tool ([ADR-0007](../02-specs/decisions/ADR-0007-spec-first-with-plain-markdown.md)).
* No CSS framework or CDN ([ADR-0006](../02-specs/decisions/ADR-0006-no-frontend-framework-offline.md)).

## Changing this contract

Write an ADR in `docs/02-specs/decisions/` (context → decision → consequences). Then update this table in the same pull request.
