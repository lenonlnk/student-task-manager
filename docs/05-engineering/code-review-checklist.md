# Code review checklist

Concept: **Code review**. Used for every pull request, including changes produced with the AI assistant.

## Correctness
- [ ] Every acceptance criterion of the change proposal has a test tagged `# AC-xx.y`, and it passes
- [ ] Edge cases: empty input, past dates, limits (0, 1, max), another user's ids
- [ ] Business rules live in one place (`services.py` / model / form), not copied into views or JS

## Security (NFR-01)
- [ ] Every new queryset is filtered by `owner=request.user`
- [ ] New views have `@login_required`; state changes are POST-only and CSRF-protected
- [ ] No user data rendered with `|safe` or `innerHTML`; redirects use `_safe_next()`
- [ ] No secrets, passwords or `.env` in the diff

## Quality (NFR-04)
- [ ] `ruff check .` and `ruff format --check .` are clean; coverage ≥ 90 %
- [ ] Names describe intent; functions are short; docstrings explain *why*
- [ ] Migrations included for model changes

## Usability and accessibility (NFR-03)
- [ ] Every new field has a `<label>`; errors are shown next to the field
- [ ] Meaning is never carried by colour alone
- [ ] New interactions work with the keyboard and at 390 px width

## Documentation and process
- [ ] Living spec / user stories updated; change proposal status updated
- [ ] Traceability matrix regenerated (`python scripts/build_traceability.py`)
- [ ] AI assistance recorded in the AI usage log, with the human decision
- [ ] **I can explain every line of this change without notes**
