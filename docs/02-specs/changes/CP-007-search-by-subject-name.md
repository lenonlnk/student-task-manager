# CP-007 — Search also matches the subject name

| | |
|---|---|
| **Status** | 🔧 **Implemented** — verified on branch `feature/CP-007-search-subject-name` (2026-12-27); waiting for client acceptance |
| **Loop stage** | propose ✓ → spec delta ✓ → tasks ✓ → implement ✓ → verify ✓ → archive ☐ |
| **Story** | US-14 (1 SP, Should) |

## Why
When Ola types "networks" in the search box she expects all *Computer Networks* tasks. Today the search only looks at task titles and descriptions (FR-08).

## Spec delta
**MODIFIED** FR-08: *"…full-text search (title, description **and subject name**)…"*
**MODIFIED** AC-06.1: *Given tasks, when I search for a word, then tasks whose title, description **or subject name** contains it are listed.*

## Tasks (copy them into board issues)
- [x] T-007.1 Create branch `feature/CP-007-search-subject-name` from `develop`
- [x] T-007.2 Write the failing test first: in `tasks/tests/test_views.py::TaskListTests` add `test_search_matches_subject_name` (`?q=networks` must return "VLAN lab" and "Read chapter 5"), tagged `# AC-06.1`
- [x] T-007.3 In `tasks/views.py::task_list` extend the filter: `Q(title__icontains=q) | Q(description__icontains=q) | Q(subject__name__icontains=q)`
- [x] T-007.4 Run `python manage.py test` and `ruff check .`, then open a pull request with the template
- [ ] T-007.5 After CI is green and the client accepts: update FR-08 in `specs/srs.md`, run `python scripts/build_traceability.py`, move this file to `archive/`

## Verification plan
The new test passes, the existing `test_search_title_and_description` still passes, and the CI pipeline is green on the pull request.

## Verification result (2026-12-27)
- The test `test_search_matches_subject_name` was written before the code change (test-first) and passes after it.
- `test_search_title_and_description` still passes; the full suite runs 137 tests, all OK (the browser test is skipped locally); `ruff check .` is clean.
- CI on the pull request must be green before merging; the client's acceptance at the next review completes the loop (T-007.5).
