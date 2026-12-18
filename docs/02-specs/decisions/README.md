# Architecture Decision Records (ADR)

Concept: **ADR**. Each important decision is recorded with its context, the options considered, the decision and its consequences. Decisions are not edited afterwards. A changed decision gets a new ADR that *supersedes* the old one.

| ADR | Decision | Status |
|---|---|---|
| [ADR-0001](ADR-0001-django-lts-server-rendered.md) | Python + Django 5.2 LTS with server-rendered pages | Accepted |
| [ADR-0002](ADR-0002-sqlite-default-mysql-optional.md) | SQLite by default, MySQL/MariaDB by configuration | Accepted |
| [ADR-0003](ADR-0003-wip-limit-enforced-server-side.md) | The WIP limit is a server-side business rule in one service | Accepted |
| [ADR-0004](ADR-0004-calendar-export-instead-of-notifications.md) | Calendar export (.ics) instead of a notification service in the MVP | Accepted |
| [ADR-0005](ADR-0005-github-single-toolchain.md) | GitHub repository + Projects + Actions as the single toolchain | Accepted |
| [ADR-0006](ADR-0006-no-frontend-framework-offline.md) | No front-end framework or CDN; works offline | Accepted |
| [ADR-0007](ADR-0007-spec-first-with-plain-markdown.md) | Spec-first loop in plain Markdown (no extra spec tool) | Accepted |

Template: *Title · Status · Date · Context · Options · Decision · Consequences*.
