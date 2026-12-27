# Retrospective #1 — AI-assisted build iteration (v1.0.0)

**Date:** 2026-12-17 · **Scope:** the iteration in which v1.0.0 was produced with an AI assistant
**Status:** *Facts filled in from the build log. The student adds their own observations in the "Student's view" rows before the Sprint Review.*

## Data
- Delivered: 13 user stories + 1 technical story (42 SP) through CP-001 … CP-006.
- Verification: 136 automated tests (135 in the default run + 1 browser E2E), all passing; 98 % line+branch coverage; lint clean; full suite also passing on MariaDB 10.11.
- Issues found **during** the iteration (all fixed, details in the [AI usage log](../../07-ai/ai-usage-log.md)): 7 product defects (latent time-zone bug, open redirect, finished tasks sorted first, stale badge after a board move, cramped filter layout, text contrast below WCAG AA, mobile overflow regression) and 3 documentation statements that were ahead of the evidence. *Addendum, same day:* the final consistency review before the defense materials found 4 more documentation errors (AI log row 17), all fixed.

## Start / Stop / Continue
| Start | Stop | Continue |
|---|---|---|
| Reviewing the UI with **screenshots at desktop and mobile sizes** before calling a story done (three of the seven defects were visible only there) | Writing "tested" or "verified" in documentation **before** the test or measurement exists | Writing the test for each acceptance criterion and tagging it `# AC-xx.y` |
| A **real-browser E2E test** for every JavaScript behaviour | Trusting a selector like `button[type=submit]` in scripts (it matched the *Log out* button) | Keeping business rules in one service (WIP rule) |
| Measuring performance with a benchmark, not guessing | | One change proposal per capability |
| *Student's view:* | *Student's view:* | *Student's view:* |

## Actions
| # | Action | Owner | Due | Status |
|---|---|---|---|---|
| 1 | Add the browser E2E test to CI | Developer | Sprint 1 | ✅ done (`e2e` job in `ci.yml`) |
| 2 | Add automated checks for claims made in the SRS (security headers, offline) | Developer | Sprint 1 | ✅ done (`SecurityHeaderTests`, `test_portability.py`) |
| 3 | Student reads the whole code base with [architecture.md](../../05-engineering/architecture.md) and explains each module aloud (risk R5) | Student | before the Sprint Review | ☐ open |
| 4 | Student implements CP-007 personally, through the full loop and a PR | Student | Sprint 2 | ◐ implemented 2026-12-27; acceptance pending |
| 5 | Blind re-estimation of all stories (solo Planning Poker) | Student (PO) | Sprint Planning 2 | ☐ open |
