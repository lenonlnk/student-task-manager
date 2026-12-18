# Customer Journey Map — Ola, from "new assignment" to "submitted"

Concept: **Customer Journey Map (CJM)**. The map follows the *current* journey (without the product), finds the pain points and turns each one into a product opportunity. The last row shows which feature answers it.

| Stage | 1. Assignment announced | 2. Planning the week | 3. Working on tasks | 4. Deadline approaching | 5. Submitting | 6. Looking back |
|---|---|---|---|---|---|---|
| **Actions** | Hears about a lab report in class; the details are posted on the course platform | Sunday evening: scrolls through e-mail, platform and chats to collect deadlines | Opens several tasks "to make progress on everything" | Notices on Wednesday that the report is due Thursday | Uploads the report at 23:58 | Promises herself to "plan better next time" |
| **Thinking** | "I'll remember this." | "What is actually due this week?" | "I'm busy, so I'm productive." | "Why didn't I see this earlier?" | "Never again." | "Where did the time go?" |
| **Feeling** | 🙂 neutral | 😐 overwhelmed | 🙂→😟 busy but scattered | 😰 stressed | 😮‍💨 relief + exhaustion | 😕 guilty |
| **Pain points** | Information is captured nowhere | No single overview; workload unknown | Too much work in progress; nothing finishes | Late discovery; no reminder in her phone calendar | All-nighter | No data to learn from |
| **Opportunity** | Capture a task in seconds, by subject | One dashboard: overdue, due this week, workload vs capacity | Limit work in progress; pull the next task only when one is done | Deadline badges; calendar export with a reminder the day before | Fewer late nights when the earlier stages work | Show lead time, cycle time and throughput |
| **Feature (story)** | Quick "New task" everywhere, subjects (US-02, US-03) | Dashboard tiles + workload meter (US-07, US-11) | Kanban board with a WIP limit (US-08) | Due badges, calendar view, .ics with alarm (US-09, US-10) | — (outcome) | Flow metrics (US-12) |

## Moments of truth

1. **Stage 2 → the dashboard must answer "what is burning?" in one look.** That is why the overdue tile sits next to the "due in 7 days" tile, and the workload meter turns amber at 80 % and red above 100 %.
2. **Stage 3 → the WIP limit must be firm but polite.** The board refuses the move and explains what to do ("Finish or move a task back before starting a new one"). It does not just show an error.
3. **Stage 4 → reminders must reach the phone.** Instead of building a notification service, the product puts deadlines into the calendar the student already uses ([ADR-0004](../02-specs/decisions/ADR-0004-calendar-export-instead-of-notifications.md)).
