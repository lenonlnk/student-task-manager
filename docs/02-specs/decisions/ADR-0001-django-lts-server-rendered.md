# ADR-0001 — Python + Django 5.2 LTS with server-rendered pages

**Status:** Accepted · **Date:** 2026-12-17 · **Deciders:** Lenon Kadozora (PO/Dev), AI-assisted analysis

## Context
One developer, one semester, a web application with authentication, CRUD, an admin panel and security requirements (NFR-01). The course example (USMS) used Python/Django + HTML/CSS/JS + MySQL, so the lecturer knows this stack.

## Options
| Option | + | − |
|---|---|---|
| **Django (server-rendered templates)** | Auth, admin, ORM, migrations, CSRF, forms and tests built in; one language; fast to deliver | Less "app-like" without a SPA; interactivity needs some JS |
| Django REST + React SPA | Rich UI | Two code bases, build tooling, CORS/JWT security work: too much for one person |
| Node.js (Express) + React | One language (JS) | Auth, admin and migrations need to be assembled from libraries |
| Low-code (e.g. Airtable/Notion) | Very fast | No real engineering concepts to show (tests, CI, architecture) |

## Decision
**Django 5.2 LTS**, server-rendered templates, plus a small vanilla-JS enhancement for the board (drag and drop → JSON endpoint). Version 5.2 because it is a **Long-Term Support** release (security fixes until April 2028) and supports Python 3.10–3.13, which matters for lab and student computers (NFR-05).

## Consequences
* ➕ Authentication, admin panel (US-13), CSRF and password hashing come from a mature framework rather than our own code, which lowers risk R4.
* ➕ One language, one repository, one test runner.
* ➖ Rich client behaviour is limited; acceptable for the MVP, revisit if US-19 (PWA) is pulled in.
* ➖ Django 6.x exists, but we stay on the LTS line on purpose; Dependabot will propose patch releases.
