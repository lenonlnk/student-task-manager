from django import template

register = template.Library()


@register.inclusion_tag("partials/due_badge.html")
def due_badge(task):
    """Deadline badge: text + colour, never colour alone (accessibility)."""
    return task.deadline_badge()


@register.filter
def days_label(value):
    """Format a float number of days, e.g. 2.5 -> '2.5 days'."""
    if value is None:
        return "–"
    return f"{value:g} day" if value == 1 else f"{value:g} days"


@register.filter
def timesince_delta(delta):
    """Format a timedelta, e.g. '2 days 3 h', '4 h 10 min' or '12 min'."""
    if delta is None:
        return "–"
    total_minutes = max(int(delta.total_seconds() // 60), 0)
    days, rest = divmod(total_minutes, 1440)
    hours, minutes = divmod(rest, 60)
    if days:
        return f"{days} day{'s' if days != 1 else ''} {hours} h"
    if hours:
        return f"{hours} h {minutes} min"
    return f"{minutes} min"


@register.simple_tag
def priority_icon(priority):
    return {3: "▲▲", 2: "▲", 1: "▽"}.get(priority, "")
