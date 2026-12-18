"""Critical Path Method (CPM) for the Student Task Manager project plan.

Run:  python docs/03-plan/cpm.py
Prints, for every activity, the earliest/latest start and finish and the slack,
then the critical path (all activities with zero slack) and the project length.
Durations are in working days (5 working days = 1 week). Standard library only.
"""

# id: (name, duration in working days, predecessors)
ACTIVITIES = {
    "A": ("Project charter, tooling contract, concept selection", 2, []),
    "B": ("Discovery: vision, personas, CJM, BMC", 3, ["A"]),
    "C": ("MVP definition, product backlog, estimation", 2, ["B"]),
    "D": ("SRS, user stories, acceptance criteria", 3, ["C"]),
    "E": ("Architecture, data model, ADRs", 2, ["D"]),
    "F": ("Repository, dev environment, CI pipeline", 1, ["A"]),
    "G": ("CP-001/002 accounts and subjects", 3, ["E", "F"]),
    "H": ("CP-003 task management", 4, ["G"]),
    "I": ("CP-005 dashboard and flow metrics", 3, ["H"]),
    "J": ("CP-004 Kanban board with WIP limit", 4, ["H"]),
    "K": ("CP-006 calendar and export", 2, ["H"]),
    "L": ("UI polish and accessibility", 2, ["I", "J", "K"]),
    "M": ("System, security, performance and E2E testing", 3, ["L"]),
    "N": ("Documentation dossier", 4, ["E"]),
    "O": ("Release v1.0.0", 1, ["M"]),
    "P": ("Final report", 2, ["M", "N"]),
    "Q": ("Presentation and demo rehearsal", 2, ["O", "P"]),
    "R": ("Final demo and defense", 1, ["Q"]),
}


def topological_order(activities):
    order, seen = [], set()

    def visit(node):
        if node in seen:
            return
        for pred in activities[node][2]:
            visit(pred)
        seen.add(node)
        order.append(node)

    for node in activities:
        visit(node)
    return order


def cpm(activities):
    order = topological_order(activities)
    es, ef = {}, {}
    for a in order:  # forward pass
        _, duration, preds = activities[a]
        es[a] = max((ef[p] for p in preds), default=0)
        ef[a] = es[a] + duration
    project_length = max(ef.values())
    successors = {a: [b for b in activities if a in activities[b][2]] for a in activities}
    ls, lf = {}, {}
    for a in reversed(order):  # backward pass
        lf[a] = min((ls[s] for s in successors[a]), default=project_length)
        ls[a] = lf[a] - activities[a][1]
    slack = {a: ls[a] - es[a] for a in activities}
    critical = [a for a in order if slack[a] == 0]
    return order, es, ef, ls, lf, slack, critical, project_length


def main():
    order, es, ef, ls, lf, slack, critical, length = cpm(ACTIVITIES)
    print(f"{'ID':<3}{'Activity':<52}{'Dur':>4}{'ES':>4}{'EF':>4}{'LS':>4}{'LF':>4}{'Slack':>6}")
    for a in order:
        name, duration, _ = ACTIVITIES[a]
        mark = "  <- critical" if slack[a] == 0 else ""
        print(f"{a:<3}{name:<52}{duration:>4}{es[a]:>4}{ef[a]:>4}{ls[a]:>4}{lf[a]:>4}{slack[a]:>6}{mark}")
    print()
    print("Critical path:", " -> ".join(critical))
    print(f"Project length: {length} working days (= {length / 5:.1f} weeks)")


if __name__ == "__main__":
    main()
