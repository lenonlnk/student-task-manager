"""Create the board's labels and issues on GitHub from the Product Backlog.

Requires the GitHub CLI (https://cli.github.com) and `gh auth login`.
Run from the repository root (the repo must already exist on GitHub):

    python scripts/create_github_issues.py            # dry run: only prints the commands
    python scripts/create_github_issues.py --create   # really creates labels and issues

Delivered v1.0 stories are created and closed immediately (so the board shows the
history); the next stories stay open in the backlog. Issues that already exist are
skipped, so the script is safe to run again; failed requests are reported.
"""

import json
import shutil
import subprocess
import sys
import time

PAUSE_SECONDS = 1

LABELS = {
    "user story": "1b64be",
    "change proposal": "6a4ce2",
    "bug": "dc3c3d",
    "tech debt": "f2a600",
    "blocked": "f47230",
    "docs": "00b894",
    "release v1.0": "8a91a3",
}

# (id, title, story points, MoSCoW, change proposal, delivered in v1.0?)
BACKLOG = [
    ("US-01", "Register and log in", 3, "Must", "CP-001", True),
    ("US-02", "Manage subjects", 2, "Must", "CP-002", True),
    ("US-03", "Create a task", 3, "Must", "CP-003", True),
    ("US-04", "Edit and delete a task", 2, "Must", "CP-003", True),
    ("US-05", "Mark done / re-open", 1, "Must", "CP-003", True),
    ("US-06", "Search, filter and sort tasks", 5, "Should", "CP-003", True),
    ("US-07", "Dashboard", 5, "Must", "CP-005", True),
    ("US-08", "Kanban board with a WIP limit", 8, "Must", "CP-004", True),
    ("US-09", "Calendar", 3, "Should", "CP-006", True),
    ("US-10", "Export deadlines (.ics / CSV)", 3, "Should", "CP-006", True),
    ("US-11", "Personal settings (WIP limit, capacity)", 2, "Should", "CP-004", True),
    ("US-12", "Flow metrics", 3, "Could", "CP-005", True),
    ("US-13", "Administration panel", 1, "Should", "CP-001", True),
    ("US-14", "Search also matches the subject name", 1, "Should", "CP-007", False),
    ("US-15", "Dark mode", 2, "Could", "-", False),
    ("US-20", "Polish user interface", 3, "Could", "-", False),
]


def run(cmd, create):
    print(("$ " if create else "[dry run] ") + " ".join(f'"{c}"' if " " in c else c for c in cmd))
    if not create:
        return None
    # Arguments are a fixed list built from constants in this file (no shell), so this is safe.
    result = subprocess.run(cmd, check=False, capture_output=True, text=True)  # noqa: S603
    if result.returncode != 0:
        print(f"  FAILED: {(result.stderr or result.stdout).strip()}", file=sys.stderr)
    time.sleep(PAUSE_SECONDS)  # GitHub refuses content-creating requests that arrive too quickly
    return result


def existing_titles():
    """Titles of all issues already in the repository, so a second run creates no duplicates."""
    try:
        result = subprocess.run(  # noqa: S603
            ["gh", "issue", "list", "--state", "all", "--limit", "500", "--json", "title"],  # noqa: S607
            check=True,
            capture_output=True,
            text=True,
        )
    except subprocess.CalledProcessError as error:
        sys.exit(f"Could not list the existing issues (is 'gh auth login' done?): {error.stderr.strip()}")
    return {item["title"] for item in json.loads(result.stdout)}


def main():
    create = "--create" in sys.argv
    if create and shutil.which("gh") is None:
        sys.exit("GitHub CLI 'gh' not found. Install it from https://cli.github.com and run 'gh auth login'.")
    existing = existing_titles() if create else set()
    failures = 0
    for name, color in LABELS.items():
        result = run(["gh", "label", "create", name, "--color", color, "--force"], create)
        failures += bool(result is not None and result.returncode)
    for sid, title, sp, moscow, cp, delivered in BACKLOG:
        full_title = f"{sid}: {title}"
        if full_title in existing:
            print(f"skip (already exists): {full_title}")
            continue
        body = (
            f"**Story points:** {sp} · **MoSCoW:** {moscow} · **Change proposal:** {cp}\n\n"
            f"Acceptance criteria: see {sid} in `docs/02-specs/user-stories.md`."
        )
        labels = ["user story"] + (["release v1.0"] if delivered else [])
        result = run(
            ["gh", "issue", "create", "--title", full_title, "--body", body, "--label", ",".join(labels)], create
        )
        if result is None:
            continue
        if result.returncode != 0:
            failures += 1
            continue
        if delivered:
            comment = "Delivered in v1.0.0 (verified by automated tests)."
            closed = run(["gh", "issue", "close", result.stdout.strip(), "--comment", comment], create)
            failures += bool(closed.returncode)
    if not create:
        print("\nNothing was created. Run again with --create to apply.")
    elif failures:
        sys.exit(f"\n{failures} request(s) failed. Run again with --create: existing issues are skipped.")
    else:
        print("\nDone: all labels and issues are in place.")


if __name__ == "__main__":
    main()
