# "4×4" working agreement

Four areas, four commitments each. The project is individual, so the agreement binds the student (in all Scrum roles) and sets the rules for working with the AI assistant and the client.

> The lecturer's own 4×4 template was not available when this was written. This version uses four areas × four commitments. If the course template uses different areas, keep the commitments and move them into the official template.

## 1. Goal and value
1. The **Product Goal** is: *"Help a student see every deadline in one place and finish work instead of starting too much."* Every backlog item must serve it.
2. Build the **smallest valuable increment** first (MVP), then learn from client feedback.
3. **Must-have** stories are done before any *Could-have* story is started (MoSCoW).
4. A story is valuable only when it meets the **Definition of Done**. Half-finished work does not count.

## 2. Roles and responsibility
1. Product Owner hat: orders the backlog and accepts or rejects stories against acceptance criteria.
2. Scrum Master hat: protects the time-box, keeps the board honest, removes impediments, runs the retrospective.
3. Developer hat: implements, tests, documents and reviews every change before merging.
4. The **student is responsible for every artifact**, including those produced with AI. AI never decides alone.

## 3. Communication and cadence
1. **Weekly report** in `docs/06-delivery/weekly/` before every consultation.
2. **Daily Scrum (solo):** 5–15 minutes at the start of each work session, answering what moved, what is next and what blocks. Notes go into the weekly report.
3. **Sprint Review** with the client every second consultation; **Retrospective** right after it.
4. Blockers are raised at the next consultation at the latest, or by e-mail if they stop work.

## 4. Quality and decisions
1. **No code without a specification; no merge without acceptance criteria and their verification** (spec-first loop).
2. **CI must be green** before merging: lint, tests, coverage ≥ 90 %.
3. Important technical choices are recorded as **ADRs**; a new tool needs an ADR.
4. Every AI use is recorded in the **AI usage log** with the human decision that followed.
