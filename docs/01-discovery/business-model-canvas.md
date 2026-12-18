# Business Model Canvas

Concept: **Business Model Canvas (BMC)**. A student project has no commercial model. The canvas is still useful to make the value proposition, the users and the costs explicit, and to see how the product could be sustained by a university.

| Key partners | Key activities | Value propositions | Customer relationships | Customer segments |
|---|---|---|---|---|
| • University IT department (hosting, single sign-on in the future)<br>• Student government (promotion)<br>• Open-source ecosystem (Django, Python) | • Developing and maintaining the app<br>• Collecting student feedback each semester<br>• Keeping it secure and up to date | • **Every deadline in one place, by subject**<br>• **Finish more by limiting work in progress**<br>• See this week's workload against your capacity<br>• Deadlines in the calendar you already use<br>• Private: nobody else sees your tasks | • Self-service, no onboarding needed<br>• Demo account and empty-state guidance<br>• Feedback form / issues on GitHub | • **Primary:** full-time students with many courses (persona Ola)<br>• **Secondary:** working students with little time (persona Marek)<br>• Faculty IT as host and administrator (persona Ewa) |
| **Key resources** | | | **Channels** | |
| • Source code and documentation (this repository)<br>• Server or university VM to host<br>• Developer time | | | • University portal / course page link<br>• Lecturer recommendation<br>• Student social media groups | |

| Cost structure | Revenue streams |
|---|---|
| • Developer time (largest cost)<br>• Hosting: one small VM or a free tier, SQLite or MySQL<br>• No licence costs (open source, MIT licence) | • None for students (free is essential for adoption)<br>• *Possible:* the university funds hosting as a student-success service<br>• *Possible:* institutional licence with SSO integration and the LMS import (US-22) |

## What the canvas changed in the product

* "Private by design" is in the **value proposition**, so data isolation became a *Must* non-functional requirement (NFR-01) with dedicated security tests.
* A cost structure without budget means **zero paid services**: SQLite by default, no e-mail service, no CDN ([ADR-0002](../02-specs/decisions/ADR-0002-sqlite-default-mysql-optional.md), [ADR-0004](../02-specs/decisions/ADR-0004-calendar-export-instead-of-notifications.md), [ADR-0006](../02-specs/decisions/ADR-0006-no-frontend-framework-offline.md)).
