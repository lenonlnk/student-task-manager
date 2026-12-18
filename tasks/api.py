"""Small JSON API used by the Kanban board (drag & drop and move buttons).

POST /api/tasks/<id>/status/   body: {"status": "todo" | "in_progress" | "done"}

Responses
    200  {"ok": true, "task": {...}, "wip": {"count": 2, "limit": 3}}
    400  invalid JSON or unknown status
    401  not logged in
    404  task does not exist or belongs to another user
    409  the move would exceed the WIP limit
The endpoint is protected by Django's CSRF middleware (the board sends the token
in the X-CSRFToken header).
"""

import json

from django.http import JsonResponse
from django.views.decorators.http import require_POST

from tasks.models import Task
from tasks.services import InvalidStatus, WipLimitExceeded, move_task, wip_state


def _task_payload(task: Task) -> dict:
    return {
        "id": task.pk,
        "title": task.title,
        "status": task.status,
        "status_label": task.get_status_display(),
        "completed_at": task.completed_at.isoformat() if task.completed_at else None,
        "badge": task.deadline_badge(),
    }


@require_POST
def update_status(request, pk):
    if not request.user.is_authenticated:
        return JsonResponse({"ok": False, "error": "Authentication required."}, status=401)
    try:
        task = Task.objects.get(pk=pk, owner=request.user)
    except Task.DoesNotExist:
        return JsonResponse({"ok": False, "error": "Task not found."}, status=404)
    try:
        payload = json.loads(request.body or b"{}")
        new_status = payload["status"]
    except (ValueError, KeyError, TypeError):
        return JsonResponse({"ok": False, "error": 'Send JSON like {"status": "done"}.'}, status=400)
    try:
        move_task(request.user, task, new_status)
    except InvalidStatus as exc:
        return JsonResponse({"ok": False, "error": str(exc)}, status=400)
    except WipLimitExceeded as exc:
        state = wip_state(request.user)
        return JsonResponse(
            {"ok": False, "error": str(exc), "wip": {"count": state.count, "limit": state.limit}},
            status=409,
        )
    state = wip_state(request.user)
    return JsonResponse({"ok": True, "task": _task_payload(task), "wip": {"count": state.count, "limit": state.limit}})
