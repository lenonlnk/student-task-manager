"""Create the board's labels and issues on GitHub from the Product Backlog.

Requires the GitHub CLI (https://cli.github.com) and `gh auth login`.
Run from the repository root (the repo must already exist on GitHub):

    python scripts/create_github_issues.py            # dry run: only prints the commands
    python scripts/create_github_issues.py --create   # really creates labels and issues

Delivered v1.0 stories are created and closed immediately (so the board shows the
history); the next stories stay open in the backlog.
"""

import shutil
import subprocess
import sys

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
    if create:
        # Arguments are a fixed list built from constants in this file (no shell), so this is safe.
        return subprocess.run(cmd, check=False, capture_output=True, text=True)  # noqa: S603
    return None


def main():
    create = "--create" in sys.argv
    if create and shutil.which("gh") is None:
        sys.exit("GitHub CLI 'gh' not found. Install it from https://cli.github.com and run 'gh auth login'.")
    for name, color in LABELS.items():
        run(["gh", "label", "create", name, "--color", color, "--force"], create)
    for sid, title, sp, moscow, cp, delivered in BACKLOG:
        body = (
            f"**Story points:** {sp} · **MoSCoW:** {moscow} · **Change proposal:** {cp}\n\n"
            f"Acceptance criteria: see {sid} in `docs/02-specs/user-stories.md`."
        )
        labels = ["user story"] + (["release v1.0"] if delivered else [])
        result = run(
            ["gh", "issue", "create", "--title", f"{sid}: {title}", "--body", body, "--label", ",".join(labels)],
            create,
        )
        if create and delivered and result is not None and result.returncode == 0:
            url = result.stdout.strip()
            comment = "Delivered in v1.0.0 (verified by automated tests)."
            run(["gh", "issue", "close", url, "--comment", comment], create)
    if not create:
        print("\nNothing was created. Run again with --create to apply.")


if __name__ == "__main__":
    main()
