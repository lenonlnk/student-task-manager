from django.conf import settings

from tasks.models import Task


def navigation(request):
    """Values available in every template.

    * ``demo_mode``        - True in development (shows the demo-account hint on the login page)
    * ``nav_overdue_count`` - number of overdue tasks (badge in the navigation bar)
    """
    context = {"demo_mode": settings.DEBUG}
    user = getattr(request, "user", None)
    if user is not None and user.is_authenticated:
        context["nav_overdue_count"] = Task.objects.for_user(user).overdue().count()
    return context
