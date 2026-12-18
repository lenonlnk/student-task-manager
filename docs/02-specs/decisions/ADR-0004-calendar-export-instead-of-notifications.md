# ADR-0004 — Calendar export (.ics) instead of a notification service in the MVP

**Status:** Accepted · **Date:** 2026-12-17

## Context
Students need reminders (customer journey stage 4). Building notifications means an e-mail provider (cost, deliverability, spam rules), background jobs (scheduler, worker) or push notifications (service workers, keys). All of that is large for an MVP with no budget.

## Options
1. E-mail reminders: needs an SMTP provider, a scheduler and unsubscribe handling.
2. Browser push notifications: needs HTTPS, service workers and VAPID keys.
3. **Export deadlines as iCalendar (RFC 5545) with a VALARM one day before:** the student's own calendar (Google, Outlook, Apple) sends the reminders.

## Decision
Option 3 for v1.0. The writer is under 100 lines of our own code (`tasks/ical.py`), with escaping and UTF-8-safe line folding. That avoids a new dependency (tooling contract).

## Consequences
* ➕ Reminders on the phone at zero running cost; uses a calendar students already trust (hypothesis H3).
* ➕ No third-party API that could change or be deprecated (see risk R11).
* ➖ The export is a snapshot: after changing a deadline the student must export again. A subscribable calendar feed URL is a possible next step; e-mail reminders stay in the backlog (US-16).
