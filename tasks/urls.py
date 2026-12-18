from django.urls import path

from tasks import api, views

urlpatterns = [
    path("", views.home, name="home"),
    path("dashboard/", views.dashboard, name="dashboard"),
    # Tasks
    path("tasks/", views.task_list, name="task_list"),
    path("tasks/new/", views.task_create, name="task_create"),
    path("tasks/<int:pk>/", views.task_detail, name="task_detail"),
    path("tasks/<int:pk>/edit/", views.task_update, name="task_update"),
    path("tasks/<int:pk>/delete/", views.task_delete, name="task_delete"),
    path("tasks/<int:pk>/toggle-done/", views.task_toggle_done, name="task_toggle_done"),
    # Views of the same tasks
    path("board/", views.board, name="board"),
    path("calendar/", views.calendar_view, name="calendar"),
    path("calendar/<int:year>/<int:month>/", views.calendar_view, name="calendar_month"),
    # Subjects
    path("subjects/", views.subject_list, name="subject_list"),
    path("subjects/<int:pk>/edit/", views.subject_update, name="subject_update"),
    path("subjects/<int:pk>/delete/", views.subject_delete, name="subject_delete"),
    # Export
    path("export/deadlines.ics", views.export_ics, name="export_ics"),
    path("export/tasks.csv", views.export_csv, name="export_csv"),
    # JSON API (used by the Kanban board)
    path("api/tasks/<int:pk>/status/", api.update_status, name="api_task_status"),
]
