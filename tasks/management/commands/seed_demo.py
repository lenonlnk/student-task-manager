"""Create realistic demo data for presentations:  python manage.py seed_demo

Creates (or resets) these local accounts:
    demo  / demo12345   - a student with 6 subjects and ~17 tasks
    anna  / anna12345   - a second student (to show that data is private)
    admin / admin12345  - an administrator for the Django admin panel

Dates are relative to *today*, so the demo always shows overdue, due-soon,
in-progress and finished work. Refuses to run when DEBUG is off (production),
unless --force is given.
"""

from datetime import timedelta

from django.conf import settings
from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand, CommandError
from django.utils import timezone

from accounts.models import get_profile
from tasks.models import SUBJECT_PALETTE, Subject, Task

S = Task.Status
P = Task.Priority
K = Task.Kind

SUBJECTS = [
    "Team Project of IT Systems",
    "Databases",
    "Computer Networks",
    "Discrete Mathematics",
    "Web Programming",
    "English B2",
]

# (subject index or None, title, kind, priority, status, due offset in days, hours,
#  created days ago, started days ago, completed days ago, description)
DEMO_TASKS = [
    (
        0,
        "Write the SRS: functional and non-functional requirements",
        K.PROJECT,
        P.HIGH,
        S.DONE,
        -5,
        4,
        12,
        9,
        6,
        "Cover FR-01..FR-12 and NFR-01..NFR-06. Acceptance criteria in Given/When/Then.",
    ),
    (
        0,
        "Prepare the sprint review demo",
        K.PROJECT,
        P.HIGH,
        S.IN_PROGRESS,
        3,
        3,
        6,
        2,
        None,
        "Demo script: register → add subject → add task → board (WIP limit) → calendar export.",
    ),
    (0, "Final report and defense presentation", K.PROJECT, P.HIGH, S.TODO, 12, 8, 4, None, None, ""),
    (0, "Update the risk register (probability × impact)", K.OTHER, P.MEDIUM, S.TODO, 5, 1, 3, None, None, ""),
    (
        1,
        "ERD for the library database lab",
        K.LAB,
        P.MEDIUM,
        S.DONE,
        -1,
        3,
        8,
        4,
        2,
        "Entities: Book, Member, Loan. Show PK/FK and cardinalities.",
    ),
    (
        1,
        "SQL joins exercise sheet 4",
        K.LAB,
        P.MEDIUM,
        S.TODO,
        -2,
        2,
        9,
        None,
        None,
        "INNER / LEFT / RIGHT joins on the university schema.",
    ),
    (
        1,
        "Midterm exam: normalisation and SQL",
        K.EXAM,
        P.HIGH,
        S.TODO,
        9,
        10,
        10,
        None,
        None,
        "1NF–3NF, BCNF, joins, GROUP BY / HAVING.",
    ),
    (2, "Packet Tracer lab: VLAN configuration", K.LAB, P.HIGH, S.IN_PROGRESS, 1, 3, 5, 1, None, ""),
    (2, "Read chapter 5: TCP congestion control", K.READING, P.LOW, S.TODO, 6, 2, 2, None, None, ""),
    (2, "Subnetting quiz", K.EXAM, P.MEDIUM, S.DONE, -1, 1, 7, 3, 1, ""),
    (
        3,
        "Problem set 7: graph theory",
        K.ASSIGNMENT,
        P.MEDIUM,
        S.TODO,
        4,
        4,
        3,
        None,
        None,
        "Exercises 7.1–7.12, Dijkstra and spanning trees.",
    ),
    (3, "Problem set 6 corrections", K.ASSIGNMENT, P.LOW, S.TODO, -1, 1, 6, None, None, ""),
    (4, "Portfolio page with CSS grid", K.PROJECT, P.MEDIUM, S.TODO, 14, 6, 1, None, None, ""),
    (4, "JavaScript fetch API exercise", K.LAB, P.MEDIUM, S.DONE, -3, 2, 7, 4, 3, ""),
    (5, "Essay: technology in education (250 words)", K.ASSIGNMENT, P.MEDIUM, S.TODO, 2, 2, 5, None, None, ""),
    (5, "Vocabulary units 9–10", K.READING, P.LOW, S.DONE, -4, 1, 9, 6, 5, ""),
    (
        None,
        "Erasmus+ application documents",
        K.OTHER,
        P.MEDIUM,
        S.TODO,
        20,
        3,
        2,
        None,
        None,
        "Learning agreement draft + motivation letter.",
    ),
]


class Command(BaseCommand):
    help = "Create demo accounts and realistic demo data (local development only)."

    def add_arguments(self, parser):
        parser.add_argument("--force", action="store_true", help="Run even when DEBUG is False.")
        parser.add_argument("--no-admin", action="store_true", help="Do not create the admin account.")

    def handle(self, *args, **options):
        if not settings.DEBUG and not options["force"]:
            raise CommandError(
                "seed_demo creates accounts with known passwords. Refusing to run with DEBUG=False (use --force)."
            )

        demo = self._reset_user("demo", "demo12345", "demo@example.com")
        self._create_demo_data(demo)

        anna = self._reset_user("anna", "anna12345", "anna@example.com")
        other = Subject.objects.create(owner=anna, name="Operating Systems", color=SUBJECT_PALETTE[0])
        Task.objects.create(
            owner=anna,
            subject=other,
            title="Anna's private task: scheduling algorithms",
            kind=K.ASSIGNMENT,
            priority=P.HIGH,
            due_date=timezone.localdate() + timedelta(days=3),
        )

        if not options["no_admin"]:
            User = get_user_model()
            admin, created = User.objects.get_or_create(username="admin", defaults={"email": "admin@example.com"})
            admin.is_staff = admin.is_superuser = True
            admin.set_password("admin12345")
            admin.save()

        self.stdout.write(self.style.SUCCESS("Demo data ready."))
        self.stdout.write("  Student:        demo  / demo12345")
        self.stdout.write("  Second student: anna  / anna12345  (to show data isolation)")
        if not options["no_admin"]:
            self.stdout.write("  Administrator:  admin / admin12345  -> http://127.0.0.1:8000/admin/")

    def _reset_user(self, username, password, email):
        User = get_user_model()
        user, _ = User.objects.get_or_create(username=username, defaults={"email": email})
        user.email = email
        user.set_password(password)
        user.save()
        Task.objects.filter(owner=user).delete()
        Subject.objects.filter(owner=user).delete()
        profile = get_profile(user)
        profile.wip_limit = 3
        profile.weekly_capacity_hours = 20
        profile.save()
        return user

    def _create_demo_data(self, user):
        now = timezone.now()
        today = timezone.localdate()
        subjects = [
            Subject.objects.create(owner=user, name=name, color=SUBJECT_PALETTE[i % len(SUBJECT_PALETTE)])
            for i, name in enumerate(SUBJECTS)
        ]
        for s_idx, title, kind, priority, status, due, hours, created, started, completed, desc in DEMO_TASKS:
            task = Task.objects.create(
                owner=user,
                subject=subjects[s_idx] if s_idx is not None else None,
                title=title,
                kind=kind,
                priority=priority,
                status=status,
                due_date=today + timedelta(days=due),
                estimated_hours=hours,
                description=desc,
            )
            # Back-date the workflow timestamps so the flow metrics are meaningful.
            Task.objects.filter(pk=task.pk).update(
                created_at=now - timedelta(days=created, hours=3),
                started_at=(now - timedelta(days=started, hours=1)) if started is not None else None,
                completed_at=(now - timedelta(days=completed)) if completed is not None else None,
            )
