# Evidence: the process on GitHub

Screenshots taken by the student on 2026-12-19, the night the project went to GitHub.
The live pages are public: [repository](https://github.com/lenonlnk/student-task-manager) and its project board (repository tab *Projects*).

| Screenshot | What it shows | Concepts |
|---|---|---|
| [github-board.png](github-board.png) | The project board: Backlog → Ready → In Progress → Verify / review → Done, WIP limit 2 on In Progress and on Verify / review | C19–C20 Kanban board and WIP limits ([board.md](../../03-plan/board.md)) |
| [github-actions.png](github-actions.png) | All CI and release runs. The first two failed on a real error (a test tool pinned past Python 3.10); every run after the fix is green | C31 Continuous Integration ([ci-cd.md](../../05-engineering/ci-cd.md)) |
| [github-pull-request.png](github-pull-request.png) | Pull request #1 merged into `develop` only after 6 checks passed | C30 Pull requests, C18 Definition of Done ([git-workflow.md](../../05-engineering/git-workflow.md)) |
| [github-release.png](github-release.png) | Release v1.0.0, built and published by the release workflow from the `v1.0.0` tag | C31 Continuous Delivery ([RELEASE_NOTES.md](../releases/RELEASE_NOTES.md)) |
