# ADR-0005 — GitHub repository + Projects + Actions as the single toolchain

**Status:** Accepted · **Date:** 2026-12-17

## Context
The course requires one repository, one board and one specification layer, with one tool per concern. The board options named in the handout are GitHub Projects + Issues, Jira, or Azure DevOps.

## Decision
**GitHub** for code, the board (Projects + Issues), reviews (pull requests), CI/CD (Actions), releases and dependency updates (Dependabot).

## Consequences
* ➕ Issues link directly to commits, PRs and CI results: traceability from story to code to test run in one place.
* ➕ Free for students; no extra accounts.
* ➖ GitHub Projects has fewer reports than Jira (no built-in cumulative flow diagram). Flow metrics are therefore measured with the method in [flow-metrics.md](../../06-delivery/flow-metrics.md).
