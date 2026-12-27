"""HTML views of the Student Task Manager.

Every view that shows or changes data is protected by ``login_required`` and
every query is scoped to ``request.user``. Asking for another student's object
therefore returns 404 - it is impossible to read or change other people's tasks
(NFR-01, tested in tasks/tests/test_security.py).
"""

import calendar
import csv
from datetime import date, timedelta

from django.conf import settings
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from django.db.models import Case, Count, F, IntegerField, Q, Value, When
from django.http import Http404, HttpResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone
from django.utils.http import url_has_allowed_host_and_scheme
from django.views.decorators.http import require_POST

from tasks import metrics
from tasks.forms import SubjectForm, TaskFilterForm, TaskForm
from tasks.ical import build_calendar
from tasks.models import Subject, Task, next_subject_color
from tasks.services import move_task, wip_state


def _safe_next(request, fallback: str) -> str:
    """Return the ?next= target only if it points to this site (prevents open redirects)."""
    target = request.POST.get("next") or request.GET.get("next")
    if target and url_has_allowed_host_and_scheme(
        target, allowed_hosts={request.get_host()}, require_https=request.is_secure()
    ):
        return target
    return fallback


def home(request):
    """Public landing page; logged-in students go straight to their dashboard."""
    if request.user.is_authenticated:
        return redirect("dashboard")
    return render(request, "home.html")


# --- Dashboard -------------------------------------------------------------------
@login_required
def dashboard(request):
    user = request.user
    today = timezone.localdate()
    tasks = Task.objects.for_user(user).select_related("subject")
    context = {
        "today": today,
        "summary": metrics.summary(user, today),
        "flow": metrics.flow_metrics(user),
        "workload": metrics.workload(user, today=today),
        "subjects": metrics.subject_progress(user),
        "upcoming": tasks.open().filter(due_date__gte=today).by_deadline()[:6],
        "overdue_tasks": tasks.overdue(today).by_deadline()[:5],
        "in_progress": tasks.in_progress().by_deadline()[:5],
        "has_subjects": Subject.objects.filter(owner=user).exists(),
    }
    return render(request, "tasks/dashboard.html", context)


# --- Task list & CRUD ---------------------------------------------------------------
# Open work is always listed before finished work ("done_last"), except for "newest".
DONE_LAST = Case(When(status=Task.Status.DONE, then=Value(1)), default=Value(0), output_field=IntegerField())
SORTS = {
    "deadline": ["done_last", F("due_date").asc(nulls_last=True), "-priority", "title"],
    "priority": ["done_last", "-priority", F("due_date").asc(nulls_last=True), "title"],
    "newest": ["-created_at"],
    "title": ["done_last", "title"],
}


@login_required
def task_list(request):
    user = request.user
    today = timezone.localdate()
    form = TaskFilterForm(request.GET or None, user=user)
    tasks = Task.objects.for_user(user).select_related("subject")
    sort = "deadline"
    if form.is_valid():
        data = form.cleaned_data
        if data["q"]:
            q = data["q"]
            tasks = tasks.filter(Q(title__icontains=q) | Q(description__icontains=q) | Q(subject__name__icontains=q))
        if data["status"]:
            tasks = tasks.filter(status=data["status"])
        if data["subject"]:
            tasks = tasks.filter(subject=data["subject"])
        if data["priority"]:
            tasks = tasks.filter(priority=data["priority"])
        if data["kind"]:
            tasks = tasks.filter(kind=data["kind"])
        if data["due"] == "overdue":
            tasks = tasks.overdue(today)
        elif data["due"] == "week":
            tasks = tasks.due_within(7, today)
        elif data["due"] == "none":
            tasks = tasks.filter(due_date__isnull=True)
        sort = data["sort"] or "deadline"
    tasks = tasks.annotate(done_last=DONE_LAST).order_by(*SORTS[sort])
    page = Paginator(tasks, settings.TASKS_PER_PAGE).get_page(request.GET.get("page"))
    filtered = any(v for k, v in request.GET.items() if k not in {"page", "sort"})
    return render(
        request,
        "tasks/task_list.html",
        {"form": form, "page": page, "filtered": filtered, "total": Task.objects.for_user(user).count()},
    )


@login_required
def task_detail(request, pk):
    task = get_object_or_404(Task.objects.select_related("subject"), pk=pk, owner=request.user)
    return render(request, "tasks/task_detail.html", {"task": task})


@login_required
def task_create(request):
    user = request.user
    if request.method == "POST":
        form = TaskForm(request.POST, user=user)
        if form.is_valid():
            task = form.save()
            messages.success(request, f"Task “{task.title}” was created.")
            return redirect(_safe_next(request, task.get_absolute_url()))
    else:
        initial = {}
        # Allow pre-filling from links such as /tasks/new/?due_date=2026-12-20&status=todo
        for field in ("due_date", "status", "subject", "kind"):
            if request.GET.get(field):
                initial[field] = request.GET[field]
        form = TaskForm(user=user, initial=initial)
    return render(request, "tasks/task_form.html", {"form": form, "is_new": True})


@login_required
def task_update(request, pk):
    task = get_object_or_404(Task, pk=pk, owner=request.user)
    if request.method == "POST":
        form = TaskForm(request.POST, instance=task, user=request.user)
        if form.is_valid():
            form.save()
            messages.success(request, "Your changes were saved.")
            return redirect(task.get_absolute_url())
    else:
        form = TaskForm(instance=task, user=request.user)
    return render(request, "tasks/task_form.html", {"form": form, "task": task, "is_new": False})


@login_required
def task_delete(request, pk):
    task = get_object_or_404(Task, pk=pk, owner=request.user)
    if request.method == "POST":
        title = task.title
        task.delete()
        messages.success(request, f"Task “{title}” was deleted.")
        return redirect("task_list")
    return render(request, "tasks/task_confirm_delete.html", {"task": task})


@login_required
@require_POST
def task_toggle_done(request, pk):
    """Quick action: mark a task as done, or re-open a finished one."""
    task = get_object_or_404(Task, pk=pk, owner=request.user)
    new_status = Task.Status.TODO if task.is_done else Task.Status.DONE
    move_task(request.user, task, new_status)
    if task.is_done:
        messages.success(request, f"Nice work! “{task.title}” is done.")
    else:
        messages.info(request, f"“{task.title}” was re-opened.")
    return redirect(_safe_next(request, task.get_absolute_url()))


# --- Kanban board -----------------------------------------------------------------
DONE_COLUMN_LIMIT = 8


@login_required
def board(request):
    user = request.user
    tasks = Task.objects.for_user(user).select_related("subject")
    subjects = Subject.objects.filter(owner=user)
    subject_id = request.GET.get("subject")
    selected_subject = None
    if subject_id:
        selected_subject = subjects.filter(pk=subject_id).first() if subject_id.isdigit() else None
        if selected_subject is None:
            raise Http404("Unknown subject")
        tasks = tasks.filter(subject=selected_subject)
    done_tasks = tasks.done().order_by("-completed_at")
    columns = [
        {"status": Task.Status.TODO, "label": "To do", "tasks": tasks.filter(status=Task.Status.TODO).by_deadline()},
        {"status": Task.Status.IN_PROGRESS, "label": "In progress", "tasks": tasks.in_progress().by_deadline()},
        {
            "status": Task.Status.DONE,
            "label": "Done",
            "tasks": done_tasks[:DONE_COLUMN_LIMIT],
            "hidden": max(done_tasks.count() - DONE_COLUMN_LIMIT, 0),
        },
    ]
    return render(
        request,
        "tasks/board.html",
        {"columns": columns, "wip": wip_state(user), "subjects": subjects, "selected_subject": selected_subject},
    )


# --- Calendar -----------------------------------------------------------------------
@login_required
def calendar_view(request, year=None, month=None):
    today = timezone.localdate()
    year = year or today.year
    month = month or today.month
    if not 1 <= month <= 12 or not 1970 <= year <= 2100:
        raise Http404("Invalid month")
    cal = calendar.Calendar(firstweekday=0)  # Monday first (as in Poland / ISO 8601)
    weeks = cal.monthdatescalendar(year, month)
    first_day, last_day = weeks[0][0], weeks[-1][-1]
    tasks = (
        Task.objects.for_user(request.user)
        .select_related("subject")
        .filter(due_date__range=(first_day, last_day))
        .order_by("status", "-priority", "title")
    )
    by_day: dict[date, list[Task]] = {}
    for task in tasks:
        by_day.setdefault(task.due_date, []).append(task)
    grid = [
        [{"date": d, "in_month": d.month == month, "is_today": d == today, "tasks": by_day.get(d, [])} for d in week]
        for week in weeks
    ]
    prev_month = (date(year, month, 1) - timedelta(days=1)).replace(day=1)
    next_month = (date(year, month, 28) + timedelta(days=4)).replace(day=1)
    return render(
        request,
        "tasks/calendar.html",
        {
            "grid": grid,
            "month_start": date(year, month, 1),
            "prev_month": prev_month,
            "next_month": next_month,
            "weekdays": ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"],
            "today": today,
        },
    )


# --- Subjects -------------------------------------------------------------------------
@login_required
def subject_list(request):
    user = request.user
    if request.method == "POST":
        form = SubjectForm(request.POST, user=user)
        if form.is_valid():
            subject = form.save()
            messages.success(request, f"Subject “{subject.name}” was added.")
            return redirect("subject_list")
    else:
        form = SubjectForm(user=user, initial={"color": next_subject_color(user)})
    subjects = Subject.objects.filter(owner=user).annotate(
        task_count=Count("tasks"),
        open_count=Count("tasks", filter=~Q(tasks__status=Task.Status.DONE)),
    )
    return render(request, "tasks/subject_list.html", {"form": form, "subjects": subjects})


@login_required
def subject_update(request, pk):
    subject = get_object_or_404(Subject, pk=pk, owner=request.user)
    if request.method == "POST":
        form = SubjectForm(request.POST, instance=subject, user=request.user)
        if form.is_valid():
            form.save()
            messages.success(request, "Subject updated.")
            return redirect("subject_list")
    else:
        form = SubjectForm(instance=subject, user=request.user)
    return render(request, "tasks/subject_form.html", {"form": form, "subject": subject})


@login_required
def subject_delete(request, pk):
    subject = get_object_or_404(Subject, pk=pk, owner=request.user)
    if request.method == "POST":
        name = subject.name
        subject.delete()  # tasks keep existing, their subject becomes empty (SET_NULL)
        messages.success(request, f"Subject “{name}” was deleted. Its tasks were kept.")
        return redirect("subject_list")
    return render(
        request,
        "tasks/subject_confirm_delete.html",
        {"subject": subject, "task_count": subject.tasks.count()},
    )


# --- Export -----------------------------------------------------------------------------
@login_required
def export_ics(request):
    """US-10: download open deadlines as an iCalendar file."""
    tasks = (
        Task.objects.for_user(request.user)
        .open()
        .filter(due_date__isnull=False)
        .select_related("subject")
        .by_deadline()
    )
    response = HttpResponse(build_calendar(tasks), content_type="text/calendar; charset=utf-8")
    response["Content-Disposition"] = 'attachment; filename="student-tasks.ics"'
    return response


@login_required
def export_csv(request):
    """Download all tasks as CSV (opens in Excel / Google Sheets)."""
    response = HttpResponse(content_type="text/csv; charset=utf-8")
    response["Content-Disposition"] = 'attachment; filename="student-tasks.csv"'
    response.write("\ufeff")  # BOM so Excel detects UTF-8
    writer = csv.writer(response)
    writer.writerow(
        ["Title", "Subject", "Type", "Priority", "Status", "Due date", "Estimated hours", "Created", "Completed"]
    )
    tasks = Task.objects.for_user(request.user).select_related("subject").by_deadline()
    for t in tasks:
        writer.writerow(
            [
                t.title,
                t.subject.name if t.subject else "",
                t.get_kind_display(),
                t.get_priority_display(),
                t.get_status_display(),
                t.due_date.isoformat() if t.due_date else "",
                t.estimated_hours or "",
                timezone.localtime(t.created_at).strftime("%Y-%m-%d %H:%M"),
                timezone.localtime(t.completed_at).strftime("%Y-%m-%d %H:%M") if t.completed_at else "",
            ]
        )
    return response
