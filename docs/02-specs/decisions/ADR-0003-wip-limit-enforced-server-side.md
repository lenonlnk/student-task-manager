# ADR-0003 — The WIP limit is a server-side business rule in one service

**Status:** Accepted · **Date:** 2026-12-17

## Context
The WIP limit is the product's core idea (US-08). A task can change status in three ways: drag and drop on the board, the move buttons, and the edit form. If the rule lived in the JavaScript or in each view, it could be bypassed (for example by calling the API directly) or applied inconsistently.

## Options
1. Check the limit in JavaScript only: easy, but trivially bypassed.
2. Check it in each view: duplicated logic that drifts apart.
3. **One domain service** (`tasks/services.py`) called by the form, the board API and the quick actions.

## Decision
Option 3. `ensure_wip_allows(user, new_status, task)` raises `WipLimitExceeded`; `move_task()` wraps validation and saving. The API maps the exception to **HTTP 409 Conflict** with a readable message. Two explicit policies:
* only a move **into** *In progress* can break the limit;
* a task **already** in progress never counts against itself, so lowering the limit never locks existing work.

## Consequences
* ➕ One rule, tested once in isolation (`test_services`, 10 tests) and again through every entry point (form, API, E2E).
* ➕ The UI can stay simple: it shows the server's answer.
* ➖ One extra request per move; measured at well under 100 ms (NFR-02).
