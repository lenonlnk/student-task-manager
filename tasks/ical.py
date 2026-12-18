"""Minimal iCalendar (RFC 5545) writer for exporting deadlines.

Each open task with a due date becomes an all-day VEVENT with a reminder one day
before. Students import the file into Google Calendar / Outlook / Apple Calendar
and get notifications there - see ADR-0004 (no own notification service in the MVP).
"""

from datetime import timedelta
from datetime import timezone as dt_timezone

from django.utils import timezone

PRODID = "-//Student Task Manager//Deadlines export//EN"
PRIORITY_MAP = {3: 1, 2: 5, 1: 9}  # our High/Medium/Low -> iCalendar 1 (highest) .. 9


def escape_text(value: str) -> str:
    """Escape a TEXT value (RFC 5545 section 3.3.11)."""
    return (
        value.replace("\\", "\\\\")
        .replace(";", "\\;")
        .replace(",", "\\,")
        .replace("\r\n", "\\n")
        .replace("\n", "\\n")
        .replace("\r", "\\n")
    )


def fold_line(line: str, limit: int = 75) -> str:
    """Fold a content line to at most *limit* octets per physical line (RFC 5545 3.1)."""
    encoded = line.encode("utf-8")
    if len(encoded) <= limit:
        return line
    parts = []
    current = b""
    budget = limit
    for char in line:
        char_bytes = char.encode("utf-8")
        if len(current) + len(char_bytes) > budget:
            parts.append(current.decode("utf-8"))
            current = b""
            budget = limit - 1  # continuation lines start with one space
        current += char_bytes
    parts.append(current.decode("utf-8"))
    return "\r\n ".join(parts)


def build_calendar(tasks, now=None, calendar_name: str = "Student Task Manager") -> str:
    """Return the iCalendar document (str with CRLF line endings) for *tasks*."""
    now = now or timezone.now()
    dtstamp = now.astimezone(dt_timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    lines = [
        "BEGIN:VCALENDAR",
        "VERSION:2.0",
        f"PRODID:{PRODID}",
        "CALSCALE:GREGORIAN",
        "METHOD:PUBLISH",
        f"X-WR-CALNAME:{escape_text(calendar_name)}",
    ]
    for task in tasks:
        if task.due_date is None:
            continue
        summary = task.title if task.subject is None else f"[{task.subject.name}] {task.title}"
        description_parts = [
            f"Type: {task.get_kind_display()}",
            f"Priority: {task.get_priority_display()}",
            f"Status: {task.get_status_display()}",
        ]
        if task.estimated_hours:
            description_parts.append(f"Estimated effort: {task.estimated_hours} h")
        if task.description:
            description_parts.append("")
            description_parts.append(task.description)
        lines += [
            "BEGIN:VEVENT",
            f"UID:task-{task.pk}@student-task-manager",
            f"DTSTAMP:{dtstamp}",
            f"DTSTART;VALUE=DATE:{task.due_date:%Y%m%d}",
            f"DTEND;VALUE=DATE:{task.due_date + timedelta(days=1):%Y%m%d}",
            f"SUMMARY:{escape_text(summary)}",
            f"DESCRIPTION:{escape_text(chr(10).join(description_parts))}",
            f"CATEGORIES:{escape_text(task.get_kind_display())}",
            f"PRIORITY:{PRIORITY_MAP.get(task.priority, 5)}",
            "BEGIN:VALARM",
            "ACTION:DISPLAY",
            f"DESCRIPTION:{escape_text('Deadline tomorrow: ' + task.title)}",
            "TRIGGER:-P1D",
            "END:VALARM",
            "END:VEVENT",
        ]
    lines.append("END:VCALENDAR")
    return "\r\n".join(fold_line(line) for line in lines) + "\r\n"
