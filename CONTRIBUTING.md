# Contributing

1. Every change starts as a **change proposal** in `docs/02-specs/changes/` (spec-first loop: propose → spec delta → tasks → implement → verify → archive).
2. Branch from `develop`: `feature/CP-xxx-short-name`.
3. Write the test for each acceptance criterion first and tag it on the `def` line (`# AC-xx.y`).
4. Run `python manage.py test`, `ruff check .` and `ruff format --check .`.
5. Open a pull request to `develop` using the template. CI must be green and the [review checklist](docs/05-engineering/code-review-checklist.md) complete.
6. Record any AI assistance in `docs/07-ai/ai-usage-log.md`.

Details: [docs/05-engineering/git-workflow.md](docs/05-engineering/git-workflow.md) · [coding standards](docs/05-engineering/coding-standards.md) · [Definition of Done](docs/03-plan/definition-of-done.md).
