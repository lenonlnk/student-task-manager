"""Render the Gantt/CPM chart and the risk heat map used in docs/03-plan/.

Optional tool (needs matplotlib):
    pip install matplotlib
    python scripts/make_charts.py

The Gantt chart reads the activities from docs/03-plan/cpm.py, so the picture
always matches the CPM calculation. Keep RISKS in sync with the risk register.
"""

import importlib.util
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib import font_manager  # noqa: E402
from matplotlib.patches import FancyBboxPatch, Patch  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "docs" / "03-plan" / "img"

TEXT, TEXT2, GRID = "#191d2b", "#5b6377", "#e2e6ee"
CRITICAL, NORMAL, SLACK = "#dc3c3d", "#257de0", "#cce3fd"

# id: (probability, impact) - keep in sync with docs/03-plan/risk-register.md
RISKS = {
    "R1": (4, 4),
    "R2": (3, 4),
    "R3": (3, 5),
    "R4": (3, 4),
    "R5": (3, 5),
    "R6": (2, 5),
    "R7": (3, 4),
    "R8": (2, 3),
    "R9": (3, 2),
    "R10": (2, 3),
    "R11": (2, 2),
    "R12": (2, 5),
}


def setup_fonts():
    inter = [f for f in font_manager.findSystemFonts() if "Inter" in f and "Display" not in f]
    for font in inter:
        font_manager.fontManager.addfont(font)
    plt.rcParams.update(
        {
            "font.family": "Inter" if inter else "DejaVu Sans",
            "font.size": 10,
            "axes.edgecolor": "#cfd5e1",
            "text.color": TEXT,
            "axes.labelcolor": TEXT2,
            "xtick.color": TEXT2,
            "ytick.color": TEXT,
        }
    )


def load_cpm():
    spec = importlib.util.spec_from_file_location("cpm", ROOT / "docs" / "03-plan" / "cpm.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def gantt(cpm):
    order, es, ef, _ls, _lf, slack, critical, length = cpm.cpm(cpm.ACTIVITIES)
    fig, ax = plt.subplots(figsize=(11, 6.4), dpi=200)
    for i, a in enumerate(order):
        name, duration, _ = cpm.ACTIVITIES[a]
        y = len(order) - 1 - i
        if slack[a] > 0:
            style = "round,pad=0,rounding_size=0.12"
            track = FancyBboxPatch((ef[a], y - 0.16), slack[a], 0.32, boxstyle=style, linewidth=0, facecolor=SLACK)
            ax.add_patch(track)
        bar = FancyBboxPatch(
            (es[a] + 0.04, y - 0.3),
            duration - 0.08,
            0.6,
            boxstyle="round,pad=0,rounding_size=0.18",
            linewidth=0,
            facecolor=CRITICAL if slack[a] == 0 else NORMAL,
            zorder=3,
        )
        ax.add_patch(bar)
        ax.text(-0.4, y, f"{a}  {name}", ha="right", va="center", fontsize=9.2, color=TEXT)
        ax.text(es[a] + duration / 2, y, f"{duration} d", ha="center", va="center", fontsize=8, color="white", zorder=4)
    ax.set_xlim(0, 40)
    ax.set_ylim(-0.8, len(order) - 0.2)
    ax.set_yticks([])
    ax.set_xticks(range(0, 41, 5))
    ax.set_xticklabels([f"W{w + 1:02d}" if w < 8 else "" for w in range(9)], ha="left")
    for x in range(0, 41, 5):
        ax.axvline(x, color=GRID, linewidth=1, zorder=0)
    for start in range(0, 41, 10):
        label = f"Sprint {start // 10 + 1}"
        ax.text(start + 5, len(order) - 0.05, label, ha="center", va="bottom", fontsize=9, color=TEXT2)
    ax.axvspan(length, 40, color="#f7f8fb", zorder=0)
    buffer_label = f"Project buffer\n{40 - length} days\n(W07–W08)"
    ax.text((length + 40) / 2, len(order) / 2, buffer_label, ha="center", va="center", fontsize=9, color=TEXT2)
    for side in ("top", "right", "left"):
        ax.spines[side].set_visible(False)
    ax.tick_params(axis="x", length=0, pad=6)
    legend = [
        Patch(color=CRITICAL, label="Critical path (0 slack)"),
        Patch(color=NORMAL, label="Activity with slack"),
        Patch(color=SLACK, label="Slack (float)"),
    ]
    ax.legend(handles=legend, loc="lower center", bbox_to_anchor=(0.5, -0.13), ncol=3, frameon=False, fontsize=9)
    fig.text(0.02, 0.965, f"Project schedule (CPM): {length} working days", fontsize=12, fontweight="bold", color=TEXT)
    fig.text(0.02, 0.935, "Critical path: " + " → ".join(critical), fontsize=9.5, color=TEXT2)
    plt.subplots_adjust(left=0.36, right=0.98, top=0.86, bottom=0.12)
    fig.savefig(OUT / "gantt-cpm.png")
    plt.close(fig)


def zone_color(score):
    if score >= 15:
        return "#fdecec"
    if score >= 8:
        return "#fff5dc"
    return "#e7f7ea"


def heatmap():
    fig, ax = plt.subplots(figsize=(7.2, 6.2), dpi=200)
    for p in range(1, 6):
        for i in range(1, 6):
            cell = plt.Rectangle((i - 0.5, p - 0.5), 1, 1, facecolor=zone_color(p * i), edgecolor="white", linewidth=3)
            ax.add_patch(cell)
            ax.text(i + 0.42, p - 0.38, str(p * i), ha="right", va="bottom", fontsize=7.5, color="#697084")
    cells = {}
    for rid, (p, i) in RISKS.items():
        cells.setdefault((p, i), []).append(rid)
    for (p, i), ids in cells.items():
        ax.text(i, p + 0.02, "\n".join(ids), ha="center", va="center", fontsize=10.5, fontweight="bold", color=TEXT)
    ax.set_xlim(0.5, 5.5)
    ax.set_ylim(0.5, 5.5)
    ax.set_xticks(range(1, 6))
    ax.set_yticks(range(1, 6))
    ax.set_xticklabels(["1\nNegligible", "2\nMinor", "3\nModerate", "4\nMajor", "5\nSevere"], fontsize=8.5)
    ax.set_yticklabels(["1 Rare", "2 Unlikely", "3 Possible", "4 Likely", "5 Almost\ncertain"], fontsize=8.5)
    ax.set_xlabel("Impact", fontsize=10, labelpad=8)
    ax.set_ylabel("Probability", fontsize=10, labelpad=8)
    for spine in ax.spines.values():
        spine.set_visible(False)
    ax.tick_params(length=0)
    legend = [
        Patch(color="#fdecec", label="High (15–25)"),
        Patch(color="#fff5dc", label="Medium (8–14)"),
        Patch(color="#e7f7ea", label="Low (1–7)"),
    ]
    ax.legend(handles=legend, loc="upper center", bbox_to_anchor=(0.5, -0.16), ncol=3, frameon=False, fontsize=9)
    ax.set_title("Risk heat map — score = probability × impact", loc="left", fontsize=11.5, fontweight="bold", pad=12)
    plt.subplots_adjust(left=0.17, right=0.97, top=0.92, bottom=0.2)
    fig.savefig(OUT / "risk-heatmap.png")
    plt.close(fig)


USE_CASES = [  # (text, actor) from top to bottom; FR/US numbers are in docs/02-specs
    ("Register and log in", "student"),
    ("Manage subjects", "student"),
    ("Manage tasks", "student"),
    ("Search and filter tasks", "student"),
    ("Move a task on the Kanban board", "student"),
    ("View dashboard and flow metrics", "student"),
    ("View the deadline calendar", "student"),
    ("Export deadlines (.ics / CSV)", "student"),
    ("Change WIP limit and capacity", "student"),
    ("Administer users and data", "admin"),
]


def stick_figure(ax, x, y, label):
    """A UML actor: head, body, arms, legs and a label under the feet."""
    ax.add_patch(plt.Circle((x, y + 0.46), 0.17, fill=False, linewidth=2, color=TEXT))
    ax.plot([x, x], [y + 0.29, y - 0.15], color=TEXT, linewidth=2)
    ax.plot([x - 0.32, x + 0.32], [y + 0.12, y + 0.12], color=TEXT, linewidth=2)
    ax.plot([x, x - 0.26], [y - 0.15, y - 0.58], color=TEXT, linewidth=2)
    ax.plot([x, x + 0.26], [y - 0.15, y - 0.58], color=TEXT, linewidth=2)
    ax.text(x, y - 0.72, label, ha="center", va="top", fontsize=15, color=TEXT, linespacing=1.2)


def use_cases():
    """UML use case diagram (Mermaid has no use case notation, so it is drawn here)."""
    from matplotlib.patches import Ellipse, FancyArrowPatch, Rectangle

    out = ROOT / "docs" / "05-engineering" / "img" / "usecases.png"
    fig, ax = plt.subplots(figsize=(12, 7.6), dpi=200)
    ax.set_xlim(0, 12)
    ax.set_ylim(-0.4, 7.2)
    ax.set_aspect("equal")
    ax.axis("off")
    ax.add_patch(Rectangle((2.7, 0.3), 7.3, 6.7, facecolor="#f7f9fc", edgecolor="#9aa3b5", linewidth=1.5))
    ax.text(2.9, 6.82, "Student Task Manager", ha="left", va="top", fontsize=16, fontweight="bold", color=TEXT)
    cx, w, h = 4.75, 3.5, 0.5
    rows = [6.15 - i * 0.6 for i in range(len(USE_CASES))]
    student, admin = (1.25, 3.55), (1.25, 0.85)
    for (text, actor), y in zip(USE_CASES, rows, strict=True):
        ax.add_patch(Ellipse((cx, y), w, h, facecolor="#e6effc", edgecolor="#1b64be", linewidth=1.6, zorder=3))
        ax.text(cx, y, text, ha="center", va="center", fontsize=12.5, color=TEXT, zorder=4)
        sx, sy = (student[0] + 0.36, student[1] + 0.12) if actor == "student" else (admin[0] + 0.36, admin[1] + 0.12)
        ax.plot([sx, cx - w / 2], [sy, y], color="#5b6478", linewidth=1.2, zorder=2)
    move_y = rows[4]
    ax.add_patch(Ellipse((8.55, move_y), 2.45, h, facecolor="#e6effc", edgecolor="#1b64be", linewidth=1.6, zorder=3))
    ax.text(8.55, move_y, "Check the WIP limit", ha="center", va="center", fontsize=12.5, color=TEXT, zorder=4)
    ax.add_patch(
        FancyArrowPatch(
            (cx + w / 2, move_y),
            (8.55 - 2.45 / 2, move_y),
            arrowstyle="->",
            mutation_scale=16,
            linestyle=(0, (5, 4)),
            color="#5b6478",
            linewidth=1.3,
        )
    )
    ax.text(
        (cx + w / 2 + 8.55 - 2.45 / 2) / 2,
        move_y + 0.16,
        "«include»",
        ha="center",
        va="bottom",
        fontsize=11.5,
        color="#5b6478",
    )
    export_y = rows[7]
    ax.plot([cx + w / 2, 10.62], [export_y, export_y + 0.12], color="#5b6478", linewidth=1.2, zorder=2)
    stick_figure(ax, *student, "Student")
    stick_figure(ax, *admin, "Administrator")
    stick_figure(ax, 10.98, export_y, "Calendar app\n(Google, Outlook,\nApple)")
    plt.subplots_adjust(left=0.01, right=0.99, top=0.99, bottom=0.01)
    fig.savefig(out)
    plt.close(fig)


def main():
    setup_fonts()
    OUT.mkdir(parents=True, exist_ok=True)
    gantt(load_cpm())
    heatmap()
    use_cases()
    print(f"Charts written to {OUT.relative_to(ROOT)} and docs/05-engineering/img/usecases.png")


if __name__ == "__main__":
    main()
