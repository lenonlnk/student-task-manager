from django.contrib import admin

from tasks.models import Subject, Task


@admin.register(Subject)
class SubjectAdmin(admin.ModelAdmin):
    list_display = ("name", "owner", "color", "created_at")
    list_filter = ("owner",)
    search_fields = ("name", "owner__username")


@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    list_display = ("title", "owner", "subject", "kind", "priority", "status", "due_date", "completed_at")
    list_filter = ("status", "priority", "kind", "owner")
    search_fields = ("title", "description", "owner__username")
    date_hierarchy = "due_date"
    readonly_fields = ("started_at", "completed_at", "created_at", "updated_at")
    list_select_related = ("owner", "subject")
