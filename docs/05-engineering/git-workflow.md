# Git workflow — branching, pull requests, code review

Concepts: **Git branching**, **pull requests**, **code review**, **branch protection**

## Branches

| Branch | Purpose | Rules |
|---|---|---|
| `main` | Released versions only; every commit is tagged `vX.Y.Z` | Protected: PR from `develop` only, CI green |
| `develop` | Integration of finished change proposals | Protected: PR only, CI green, review checklist done |
| `feature/CP-xxx-short-name` | Work on one change proposal | Branch from `develop`, short-lived |
| `fix/short-name`, `docs/short-name` | Bug fix, weekly report or other documentation | Same as feature |

```
main     ●───────────────────────●  v1.0.0 ───────────●  v1.1.0
          \                     /                     /
develop    ●───●───────●───────●────────●────────────●
                \     /         \      /
feature/CP-004   ●───●           ●────●   feature/CP-007
```

## First-time setup (once)

**Tools.** A GitHub account, [Git](https://git-scm.com/install/windows) and the [GitHub CLI](https://cli.github.com) (`gh`), both installed on your own computer. In the Git installer the defaults are fine; choosing Notepad as Git's editor is friendlier than the default Vim. Line endings do not depend on the installer's choice: [.gitattributes](../../.gitattributes) keeps `start.bat` in Windows format and `start.sh` in Unix format. Then, in Git Bash:

```bash
git config --global user.name "Your Name"
git config --global user.email "the email of your GitHub account"
gh auth login --hostname github.com --git-protocol https --web   # answer Y if asked to authenticate Git
gh auth setup-git    # lets git use the same login when it pushes
gh auth status       # should say: Logged in to github.com
```

**Public or private?** Branch protection (used below) works in **public** repositories on the free plan; in **private** repositories it needs GitHub Pro, which verified students get free with the [GitHub Student Developer Pack](https://education.github.com/pack). This project uses a public repository unless the lecturer asks otherwise; a private one must be shared with the lecturer (*Settings → Collaborators*).

**Put the repository online** (run in the project folder; `.venv/`, `db.sqlite3` and `.env` are excluded by `.gitignore`):

```bash
git init -b main
git add .
git update-index --chmod=+x start.sh   # keeps start.sh executable for Mac/Linux users
git commit -m "feat: Student Task Manager v1.0.0 (AI-assisted, see docs/07-ai)"
gh repo create student-task-manager --public --source . --remote origin --push
git switch -c develop
git push -u origin develop
```

**Check CI, then release.** Open the repository's *Actions* tab and wait until the *CI* run is green on both branches. Only then tag the release; the tag starts the release workflow ([ci-cd.md](ci-cd.md)):

```bash
git tag v1.0.0 main
git push origin v1.0.0
```

**Protect the branches.** *Settings → Branches → Add classic branch protection rule*, once for `main` and once for `develop`:
* tick **Require a pull request before merging**, and untick *Require approvals* (in a one-person project nobody else can approve);
* tick **Require status checks to pass before merging** and add the CI checks: *Lint & format*, the three *Tests (Python …)*, *Tests on MySQL 8.4* and *Browser end-to-end test (Chromium)*. A check appears in the list only after it has run once.

**Default branch.** *Settings → General → Default branch*: `develop`, so whoever opens the repository (the lecturer included) sees the latest accepted work; `main` keeps released versions only.

**Board.** Follow [board.md](../03-plan/board.md#setting-it-up-once): `python scripts/create_github_issues.py --create` creates the labels and the backlog issues (delivered v1.0 stories closed, the rest open); the project gets the columns *Backlog, Ready, In progress, Verify / review, Done* with a WIP limit of **2** on *In progress* and on *Verify / review* ([wip-policy.md](../03-plan/wip-policy.md)).

## Everyday loop (one change proposal)

```bash
git switch develop && git pull
git switch -c feature/CP-007-search-subject-name
# move the issue to "In Progress"; write the test first, then the code …
python manage.py test && ruff check . && ruff format --check .
git add .
git commit -m "feat(tasks): search also matches subject name (CP-007)"
git push -u origin feature/CP-007-search-subject-name
gh pr create --base develop --web       # opens the pull request form, with the DoD checklist, in the browser
```

Write `Closes #<issue number>` in the PR description. The PR is merged on GitHub when CI is green and the [review checklist](code-review-checklist.md) is complete; merging closes the issue. After the Sprint Review, a PR from `develop` into `main` is merged and tagged (`v1.1.0`); the tag starts the release workflow ([ci-cd.md](ci-cd.md)).

## Weekly report (before every consultation)

The same loop with a `docs/` branch, so every week leaves a merged PR as a trace:

```bash
git switch develop && git pull
git switch -c docs/weekly-2026-W52
# copy docs/06-delivery/weekly/template.md to 2026-W52.md and fill it in
git add .
git commit -m "docs: weekly report 2026-W52"
git push -u origin docs/weekly-2026-W52
gh pr create --base develop --web
```

## Dependabot
Dependabot opens pull requests into `develop` when a dependency or a GitHub Action has a new version ([dependabot.yml](../../.github/dependabot.yml)). They pass the same CI gates; merge them when green.

## Code review in an individual project
A team would require one or two approvals from teammates. Here review comes from the CI gates, the self-review checklist (done the next day where possible) and the client's review of the increment. AI-generated changes are reviewed exactly like a teammate's PR.
