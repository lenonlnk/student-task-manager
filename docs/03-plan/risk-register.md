# Risk register

Concept: **Risk management**: identify → assess (**probability × impact**, 1–5 each) → respond (**avoid, mitigate, transfer, accept**) → monitor. Reviewed at every Sprint Review; status as of 2026-12-17.

![Risk heat map](img/risk-heatmap.png)

| ID | Risk (cause → effect) | P | I | Score | Response | Actions | Trigger / indicator | Owner | Status |
|---|---|---|---|---|---|---|---|---|---|
| R1 | Solo developer is ill or has an exam peak → sprint goals missed | 4 | 4 | **16** | **Mitigate** | MVP-first scope; 7-day project buffer (CPM); AI assistance for routine work; must-haves done first | Two consecutive weekly reports without progress | Student (SM) | Open — reduced: MVP already delivered |
| R2 | Scope creep ("one more feature") → nothing finished on time | 3 | 4 | 12 | **Avoid** | MoSCoW with explicit *Won't*; **no code without a change proposal**; Product Goal check | Work on items not on the board | Student (PO) | Controlled |
| R3 | Lecturer's expectations misunderstood → wrong focus, lower grade | 3 | 5 | **15** | **Mitigate** | Weekly report + consultation; increment shown early; concept-selection table reviewed with the lecturer | Feedback "this is not what I asked" | Student (PO) | Open — ask at next consultation |
| R4 | AI-generated code contains defects or security holes → data leak, failures | 3 | 4 | 12 | **Mitigate** | 136 automated tests incl. 12 security tests; CI gates; review checklist; human review of every change; issues found are logged in the AI log | A bug found that tests did not catch | Student (Dev) | Mitigated — 7 product defects, 7 documentation errors and 1 build-configuration error (caught by CI on its first run) found and fixed before release; after release, 1 tooling error (a script that hid a failed request) found during the board set-up ([AI log](../07-ai/ai-usage-log.md)) |
| R5 | Student cannot explain AI-produced code at the defense → credibility and grade at risk | 3 | 5 | **15** | **Mitigate** | Code walkthrough in [architecture.md](../05-engineering/architecture.md); student implements CP-007 personally; demo rehearsal; Q&A preparation | Unable to answer "how does X work?" in rehearsal | Student | **Open — top priority** |
| R6 | Laptop failure → source code and docs lost | 2 | 5 | 10 | **Transfer** | Storage risk transferred to GitHub (remote repository); push after every session | Unpushed commits older than one day | Student | Done — repository on GitHub since 2026-12-18 |
| R7 | Demo fails in class (no Wi-Fi, no Python, projector) | 3 | 4 | 12 | **Mitigate** | App works offline (no CDN); `start.bat` one-click start; screenshots as backup; rehearsal on the presentation laptop | Rehearsal fails | Student | Mitigated |
| R8 | Framework end of life or vulnerability (Django) | 2 | 3 | 6 | **Mitigate** | Django 5.2 **LTS** (support until 04/2028); Dependabot weekly updates | Security advisory for Django 5.2 | Student | Controlled |
| R9 | Drag and drop does not work on touch screens or for keyboard users | 3 | 2 | 6 | **Mitigate** | Move buttons on every card (also tested in the E2E test) | Usability feedback | Student | Closed — mitigated |
| R10 | MySQL setup at the university differs from SQLite | 2 | 3 | 6 | **Mitigate** | ORM only, no raw SQL; CI job on MySQL 8.4; suite run on MariaDB 10.11 | Migration error on MySQL | Student | Mitigated |
| R11 | Calendar apps interpret the .ics file differently | 2 | 2 | 4 | **Accept** | Standard RFC 5545 output (tested escaping and folding); accept small display differences | User report | Student | Accepted |
| R12 | Use of AI questioned as academic dishonesty | 2 | 5 | 10 | **Avoid** | Course explicitly allows AI if recorded; full AI usage log with human decisions; reflection; student owns every artifact | Question from the lecturer | Student | Controlled |

## Response strategies used

| Strategy | Meaning | Used for |
|---|---|---|
| **Avoid** | Remove the cause | R2 (no code without a proposal), R12 (full transparency) |
| **Mitigate** | Reduce probability or impact | R1, R3, R4, R5, R7, R8, R9, R10 |
| **Transfer** | Move the impact to a third party | R6 (GitHub holds the copy) |
| **Accept** | Consciously live with it | R11 (low score, standard format) |

*Example from the course test:* a third-party API that might be deprecated is handled with an abstraction layer, which is **mitigation**. This project avoids that risk entirely: ADR-0004 uses a standard file format (iCalendar) instead of a third-party notification API.
