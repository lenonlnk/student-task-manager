# Coding standards

Concepts: **Code quality**, **maintainability (NFR-04)**. The standard is **enforced by tools** wherever possible, so it is not a matter of opinion in review.

## Python
* **PEP 8 via Ruff**: `ruff check .` (rules E, F, W, I, B, UP, DJ, S, C4, SIM: errors, imports, bug-prone patterns, Django conventions, basic security checks) and `ruff format .` (formatting). Line length 120. Configured in `pyproject.toml`; enforced in CI.
* **Structure:** views stay thin. Validation goes in forms, business rules in `services.py`, calculations in `metrics.py`, data rules in models. A rule lives in exactly one place.
* **Naming:** `snake_case` functions and variables, `PascalCase` classes, `UPPER_CASE` constants. Names describe intent (`ensure_wip_allows`, `due_within`).
* **Docstrings** on every module and on public functions whose purpose is not obvious; comments explain *why*, not *what*.
* **Security by default:** never build a queryset without filtering by the owner; never use `mark_safe` on user input; no secrets in code.
* **Type hints** on service and metrics functions.

## Templates, CSS and JavaScript
* Templates extend `base.html`; repeated pieces live in `templates/partials/`.
* CSS uses the design tokens in `:root` (colours, radius, shadows). Status colours (good / warning / critical) are **always paired with text**.
* JavaScript: no framework, `"use strict"`, IIFE modules, `textContent` for user data (never `innerHTML`), every action also reachable by keyboard.
* No external resources (CDN, web fonts). Enforced by `test_portability.py`.

## Tests
* One test (at least) per acceptance criterion, tagged on its `def` line: `# AC-08.3`.
* Test names read as sentences: `test_wip_limit_returns_409_and_does_not_move`.
* Use `force_login` in tests (fast). Real login is tested where login *is* the behaviour.

## Commits
*Conventional Commits:* `feat(board): enforce WIP limit in API (CP-004)`, `fix(tasks): open tasks before done tasks`, `docs(specs): CP-007 proposal`, `test(security): data isolation on exports`.
