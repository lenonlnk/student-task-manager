# Reflection on using AI in the project

Concepts: **GenAI and agentic AI** (W10), **human-in-the-loop**, **responsibility**. The course asks where AI helped, where it failed and where human judgement was decisive.

> **Part A** collects facts from the [AI usage log](ai-usage-log.md). **Part B must be written by the student in their own words.** A reflection is personal and cannot be delegated, and the lecturer will ask about it at the defense.

## Part A — facts from the log

### Where AI helped
* **Speed of production:** the conventional CPM model plans implementation and testing (activities G–M) as 21 days of effort, 16 of them on the critical path. With an agentic assistant that writes code, runs tests and fixes failures in a loop, those were done in one iteration ([schedule-cpm.md](../03-plan/schedule-cpm.md#plan-vs-actual--how-ai-changed-the-critical-path)).
* **Breadth of quality work** that a student project usually skips: security tests (IDOR, CSRF, open redirect), a performance benchmark, a browser E2E test, a MySQL compatibility run, CI/CD workflows.
* **Turning theory into artifacts quickly:** CPM computed by a script, a risk heat map, a generated traceability matrix.

### Where AI failed
* **Plausible but wrong code:** a non-existent API (D1) and a **security vulnerability** (D2, open redirect) in the first version.
* **Blind spots of self-written tests:** the tests were written by the same AI as the code, so they shared its assumptions. Five of the seven defects (D3–D7) were found by *looking* (screenshots, contrast calculation), not by tests.
* **Documentation claims ahead of evidence:** three times the AI wrote something as checked or verified before it was (row 12 of the log), and the final consistency review found four more documentation errors, among them a miscounted critical path and an overclaim (row 17). One more slipped past every review: a test tool pinned to a version that no longer supports Python 3.10. The CI pipeline caught it on its first run on GitHub (row 20), which is exactly what the pipeline is for. And one surfaced only after release: the script that creates the board's issues hid a failed request (row 22). It was noticed because the numbers on GitHub did not add up — checking a result against what you expect is still a human job. This is the most dangerous failure, because it *looks* like quality.
* **No knowledge of local context:** the worksheet with the 32 concepts, the lecturer's templates and the real semester calendar were not available. Those parts are marked as assumptions.

### Where human judgement is decisive
* **What to build and why:** the topic, working alone, the Product Goal, the MoSCoW cut. These are value decisions, not technical ones.
* **Acceptance:** only the client (lecturer) accepts an increment; only the student decides what goes into the submission.
* **Ownership:** the student must be able to explain every line (risk R5). Code that cannot be explained should not be submitted, however good it is.
* **Honesty of records:** weekly reports, retrospectives and the review record describe what *actually* happened. The AI was instructed not to invent events or results.

### Connection to the course (W10)
* *Generative AI* produces artifacts; *agentic AI* also acts: it runs tools, observes the results and iterates. Here the agent ran tests, read failures, took screenshots and corrected itself, but it also made errors that only an outside look caught.
* The bottleneck moves **from producing to verifying**. The critical path of the project now runs through review, acceptance and the defense, not through coding.
* Delegation must be **deliberate and recorded**: the log makes it possible to audit what the AI did.

## Part B — student's reflection *(write 150–300 words in your own words)*

Guiding questions:
1. Which part of the AI's output did you understand least at first, and how did you close that gap?
2. Which AI decision would you have made differently, and why?
3. What did you check yourself (run, read, test) before trusting the output?
4. What will you delegate to AI in your next project, and what will you never delegate?
5. How did using AI change what you learned in this course?

*(your text here)*
