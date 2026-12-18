# Working agreements

Concept: **Working agreements**. They refine the [4×4 agreement](../00-charter/agreement-4x4.md) into day-to-day rules.

## Time and focus
1. Study sessions are time-boxed (90 minutes, then a break). Each starts with a 5-minute Daily Scrum note.
2. At most **2 items in progress** on the board ([wip-policy.md](../03-plan/wip-policy.md)).
3. Weekly report committed **before** each consultation (latest: the evening before).

## Code and repository
4. Work happens on `feature/CP-xxx-…` branches; `main` and `develop` are protected.
5. Commit messages follow *Conventional Commits* (`feat:`, `fix:`, `docs:`, `test:`, `refactor:`, `chore:`).
6. No merge without green CI and a completed self-review checklist ([code-review-checklist.md](../05-engineering/code-review-checklist.md)).
7. Push at the end of every session (risk R6).

## Working with the AI assistant
8. Before delegating, decide deliberately *what* to delegate and *why* (course rule). Record it in the [AI usage log](../07-ai/ai-usage-log.md).
9. AI output is treated like a pull request from a new teammate: read it, run the tests, and do not merge what you cannot explain.
10. Never paste passwords, personal data or secrets into prompts.
11. Claims in documentation (numbers, "tested", "verified") must be backed by a test result or measurement before they are committed.

## Peer review substitute (individual project)
Without teammates, review comes from three sources: (1) the automated gates in CI, (2) the self-review checklist, applied with a fresh look at least one day after writing where possible, and (3) the client's acceptance at the Sprint Review.
