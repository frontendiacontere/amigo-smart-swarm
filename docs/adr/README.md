# Architecture decision records

One file per decision that constrains future code, with its reason. An ADR says what we decided
and what it rules out. How the parts fit together is in [ARCHITECTURE.md](../../ARCHITECTURE.md).

Write one when a choice would otherwise be argued again. Files are numbered and never
renumbered. To change a decision, write a new ADR and mark the old one superseded.

## Where an ADR goes

| It constrains | Folder | Cite it as |
| --- | --- | --- |
| more than one app, or a shared library | `docs/adr/` | ADR-0001 |
| only the booking app | [`apps/booking/docs/adr/`](../../apps/booking/docs/adr/README.md) | BOOKING-0001 |
| only the professionals' app | [`apps/pro/docs/adr/`](../../apps/pro/docs/adr/README.md) | PRO-0001 |
| only the API | [`apps/api/docs/adr/`](../../apps/api/docs/adr/README.md) | API-0001 |

Each folder numbers its own. An app's ADR may be stricter than one here, but never contradicts
it: to do that, change the one here first.

## How to write one

Copy [TEMPLATE.md](TEMPLATE.md), and add it to the folder's index. Keep it to one page. Only the
project owner accepts an ADR. Until then it is `Proposed`, and nobody builds on it.

## Index

| ADR | Decision | Status |
| --- | --- | --- |
| [0001](0001-split-the-front-end-into-two-angular-apps.md) | Split the front end into two Angular apps | Accepted |
| [0002](0002-keep-everything-in-one-nx-workspace.md) | Keep everything in one Nx workspace | Accepted |
| [0003](0003-build-the-api-with-fastapi-and-generate-its-client.md) | Build the API with FastAPI and generate its client | Accepted |
| [0004](0004-use-supabase-behind-the-api.md) | Use Supabase for data and sign-in, behind the API | Accepted |
| [0005](0005-run-on-managed-containers.md) | Run on managed containers | Accepted |
| [0009](0009-build-the-shared-interface-on-optimus-ui.md) | Build the shared interface on Optimus UI | Accepted |

0006 to 0008 cover tooling and tests, and arrive with the code.

## Still to write

Decided, not yet recorded:

- Hold a requested time for 24 hours
- Send email first, through one module
- Ship in Spanish and English

Not yet decided:

- Map provider
- Email provider
- Container service and region
- Browser sessions: storage or secure cookies
- QA's browser tool
