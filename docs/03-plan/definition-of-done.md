# Definition of Done (DoD) and Definition of Ready (DoR)

Concepts: **Definition of Done** (the commitment of the Increment), **Definition of Ready**, **quality gates**

A shared Definition of Done creates transparency: everyone (here the student, the AI assistant and the client) knows what "done" means for every increment. In this project most items are **checked automatically**. They are enforced by the CI pipeline, not left to good intentions.

## Definition of Done — a backlog item is done when…

| # | Criterion | How it is checked | Automated? |
|---|---|---|---|
| 1 | All acceptance criteria are met | Tests tagged `# AC-xx.y` pass; traceability matrix regenerated | ✅ CI |
| 2 | Automated tests cover the new behaviour | `python manage.py test` passes | ✅ CI |
| 3 | Line + branch coverage stays ≥ 90 % | `coverage report` (fails below 90) | ✅ CI |
| 4 | Code meets the coding standard | `ruff check .` and `ruff format --check .` | ✅ CI |
| 5 | Works on SQLite **and** MySQL; on Python 3.10–3.13 | CI matrix + MySQL job | ✅ CI |
| 6 | Migrations are committed | `makemigrations --check` | ✅ CI |
| 7 | No secrets or `.env` committed | `.gitignore`; self-review checklist | partly |
| 8 | Accessibility: labels on fields, no colour-only meaning, keyboard path | [code-review-checklist.md](../05-engineering/code-review-checklist.md) | manual |
| 9 | Living spec updated (SRS / user stories) and the change proposal updated | PR template checkbox | manual |
| 10 | AI assistance recorded in the AI usage log | PR template checkbox | manual |
| 11 | Merged to `develop` via a pull request with green CI | Branch protection | ✅ GitHub |

## Definition of Done — for the **Increment** (release)

Everything above, plus: release notes written; version tagged (`vX.Y.Z`); the release workflow is green; the demo script runs end to end; the client has reviewed the increment at the Sprint Review.

## Definition of Ready — an item may enter a sprint when…

It is a user story with a persona and value, has Given/When/Then acceptance criteria, is estimated (≤ 8 SP), has a change proposal, and its dependencies are done or planned ([product-backlog.md](product-backlog.md#definition-of-ready-an-item-may-be-pulled-into-a-sprint-when)).
