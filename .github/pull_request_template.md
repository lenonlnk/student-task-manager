## Change proposal

- Proposal: `docs/02-specs/changes/CP-___-....md`
- Spec-first loop stage: propose → spec delta → tasks → **implement** → verify → archive
- Board item(s): #

## What changed and why

<!-- Short description of the change. Link the user story / issue. -->

## Acceptance criteria verified

| AC | How it was verified (test name / manual check) | Result |
|----|-----------------------------------------------|--------|
| AC-__ | | ✅ |

## Definition of Done (docs/03-plan/definition-of-done.md)

- [ ] Code follows the coding standard; `ruff check .` and `ruff format --check .` pass
- [ ] New/changed behaviour is covered by automated tests; `python manage.py test` passes
- [ ] Coverage stays ≥ 90 % (`coverage report`)
- [ ] CI pipeline is green
- [ ] Living specification updated (`docs/02-specs/specs/`) and the change proposal moved to `archive/` after acceptance
- [ ] No secrets, passwords or `.env` files committed
- [ ] AI assistance (if any) recorded in `docs/07-ai/ai-usage-log.md`
- [ ] Self-review done with the checklist in `docs/05-engineering/code-review-checklist.md`
