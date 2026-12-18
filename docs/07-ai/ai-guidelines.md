# AI usage guidelines for this project

Concept: **responsible use of GenAI**. These rules turn the course statement *"GenAI is a first-class member of the workflow but never an excuse for unclear thinking"* into practice.

## May be delegated (with review)
* Drafting documents from facts the student provides (SRS, user stories, ADRs, reports)
* Generating code **for an existing change proposal** with acceptance criteria
* Writing tests for acceptance criteria, and finding missing edge cases
* Computations and visualisations (CPM, charts, diagrams)
* Reviewing code for security issues, *as a second opinion*

## Must not be delegated
* Value and scope decisions (Product Goal, priorities, what to cut)
* Accepting an increment, or declaring something "done"
* Records of events (weekly reports, retrospectives, review decisions) **without checking them against what happened**
* Personal reflection and self-assessment
* Anything involving passwords, personal data or secrets (never put them in prompts)

## Verification rules
1. **No claim without evidence:** numbers, "tested", "verified" and "measured" need a test run, measurement or document behind them.
2. **Run it:** AI code is merged only after `python manage.py test`, `ruff check .` and a look at the result in the browser.
3. **Explain it:** if you cannot explain a piece of code, ask for an explanation, simplify it, or remove it.
4. **Log it:** every delegation goes into [ai-usage-log.md](ai-usage-log.md) with the human decision.
5. **Outside look:** review the UI at desktop and mobile size. Self-written tests share the author's blind spots, whether the author is a person or an AI.
