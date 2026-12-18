# CP-002 — Subjects

| | |
|---|---|
| **Status** | ✅ Verified — waiting for client acceptance; archive after the Sprint Review |
| **Loop stage** | propose ✓ → spec delta ✓ → tasks ✓ → implement ✓ → verify ✓ → archive ☐ |
| **Stories** | US-02 Manage subjects |
| **Release** | v1.0.0 (2026-12-17) |

## Why
Students think in courses. The customer journey map showed that a flat list does not match how Ola plans; persona hypothesis H4 ([mvp.md](../../01-discovery/mvp.md)) tests this.

## Spec delta
**ADDED** FR-04 (create, rename, recolour, delete; unique name per student; tasks kept on delete; fixed colour palette).
**ADDED** NFR-06 part: database constraint `unique_subject_name_per_owner`, `ON DELETE SET NULL` for tasks.
**ADDED** AC-02.1 … AC-02.3.

## Tasks
- [x] T-002.1 `Subject` model with unique constraint per owner and hex colour validator — `tasks/models.py`
- [x] T-002.2 Fixed, colour-blind-checked palette; next colour suggested automatically — `SUBJECT_PALETTE`, `next_subject_color()`
- [x] T-002.3 Subject list with inline add form; edit and delete-confirm pages — `tasks/views.py`, `templates/tasks/subject_*.html`
- [x] T-002.4 Case-insensitive duplicate check in the form — `tasks/forms.py::SubjectForm`

## Verification (2026-12-17)
- `test_forms.SubjectFormTests` (5), `test_views.SubjectViewTests` (4), `test_models.SubjectTests` (4) — **all passing**.
