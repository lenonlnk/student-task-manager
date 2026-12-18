# CI/CD pipeline

Concepts: **Continuous Integration** (automatic build and test on every change), **Continuous Delivery** (automatic release of a tested, downloadable version)

![CI/CD pipeline](img/cicd.png)

## Continuous Integration — `.github/workflows/ci.yml`

Runs on every push to `main`, `develop`, `feature/**`, `fix/**` and on every pull request to `main` or `develop`.

| Job | What it does | Gate (fails the build when…) |
|---|---|---|
| **Lint & format** | `ruff check .`, `ruff format --check .` | any rule violation or unformatted file |
| **Tests (Python 3.10 / 3.12 / 3.13, SQLite)** | `manage.py check`, `makemigrations --check`, all tests with coverage, HTML coverage report as an artifact | a test fails, a migration is missing, or coverage < 90 % |
| **Tests on MySQL 8.4** | Starts a MySQL service container, migrates and runs the full suite against it | any failure on MySQL (proves ADR-0002) |
| **Browser end-to-end** | Installs Chromium via Playwright and runs `test_e2e_browser` with `E2E=1` | drag and drop, the WIP rejection or the badge update breaks |

**Branch protection** on `main` and `develop` requires all four jobs to be green before a pull request can be merged. A failing pipeline therefore blocks the change instead of just reporting it ([git-workflow.md](git-workflow.md)).

**First runs on GitHub (2026-12-18).** Runs #1–#2 failed in the *Tests (Python 3.10)* job: `coverage==7.18.0` needs Python 3.11. The fix (`coverage[toml]==7.16.2` on Python 3.10, commit `2b2cfc3`) was first reproduced and verified on Python 3.10 locally; runs #3–#4 were green ([AI log row 20](../07-ai/ai-usage-log.md)).

## Continuous Delivery — `.github/workflows/release.yml`

Pushing a version tag (`git tag v1.0.0 && git push --tags`):
1. runs the full test suite and the coverage gate again,
2. builds `student-task-manager-v1.0.0.zip` from the tagged commit (`git archive`),
3. publishes a **GitHub Release** with that file and the [release notes](../06-delivery/releases/RELEASE_NOTES.md).

Every release is reproducible from a tag and is only published after the tests pass.

## Maintenance — `.github/dependabot.yml`

Weekly pull requests for new versions of Python packages and GitHub Actions. They go through the same CI gates, so a broken update cannot be merged.

## Not automated (yet)

**Continuous Deployment** to a server (automatic deploy after release) is not set up, because there is no hosting budget. A free PaaS or a university VM would be the next step ([roadmap](../03-plan/roadmap.md)). The release job would then gain one more step: deploy, migrate, smoke-test `/accounts/login/`.
