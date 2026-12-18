# ADR-0007 — Spec-first loop in plain Markdown (no extra spec tool)

**Status:** Accepted · **Date:** 2026-12-17

## Context
The course allows openspec.dev, GitHub Spec Kit or plain Markdown for the spec-first loop. Each tool added needs an ADR (tooling contract).

## Decision
**Plain Markdown** in `docs/02-specs/`: a living SRS in `specs/`, change proposals `CP-xxx` in `changes/`, `archive/` after acceptance, and a **generated** traceability matrix (`scripts/build_traceability.py`) that reads `# AC-xx.y` tags from the tests.

## Consequences
* ➕ No new tool to install or explain; renders on GitHub; reviewable in pull requests.
* ➕ The traceability matrix cannot drift from the tests, because it is generated from them.
* ➖ No CLI validation of proposal structure; the PR template and the review checklist do that job.
