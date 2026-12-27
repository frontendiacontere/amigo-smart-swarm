# Architecture

AmigoSmart is **two Angular apps and one Python API in one repository**. Customers use a small,
public booking app. Professionals use a signed-in app. Both talk only to the API, which owns
every booking rule and is the only thing that reads or writes business data.

This page is the map. The reasons are in the ADRs: [docs/adr/](docs/adr/README.md) for decisions that cross apps, and
each app's own `docs/adr/` for the rest.
What protects the system is in [docs/SECURITY.md](docs/SECURITY.md), and what the product is in
[docs/PRODUCT.md](docs/PRODUCT.md).

**Nothing here is built yet.** This describes what we intend to build. [Decisions](#decisions)
says which parts are accepted and which are still open.

## The system

```text
   Customer, once, from a link             Professional, daily, from a van
              │                                         │
              ▼                                         ▼
     ┌─────────────────┐                       ┌─────────────────┐   sign-in   ┌───────────────┐
     │ apps/booking    │                       │ apps/pro        │────────────►│ Supabase Auth │
     │ Angular, server │                       │ Angular, signed │◄────────────│               │
     │ rendered, public│                       │ in              │    token    └───────────────┘
     └────────┬────────┘                       └────────┬────────┘
              │ no account                              │ token
              └──────────────────┬──────────────────────┘
                                 ▼
                       ┌──────────────────┐        ┌──────────────────────┐
                       │ apps/api         │───────►│ Map provider (open)  │
                       │ FastAPI          │        │ addresses, drive time│
                       │                  │        └──────────────────────┘
                       │                  │        ┌──────────────────────┐
                       │                  │───────►│ Email provider (open)│
                       └────────┬─────────┘        └──────────────────────┘
                                ▼
                       ┌──────────────────┐
                       │ Supabase Postgres│
                       └──────────────────┘
```

- **The browser never queries the database.** It uses Supabase only to sign in. One path to the
  data means one place to check who may see it.
- **The booking app holds no professional code.** The two apps have separate builds, addresses
  and security policies.
- **Only the API calls outside services.** Their keys never reach a browser.

## Repository layout

The Nx workspace is the repo root. Run every command from there.

```text
amigo-smart/
├── apps/
│   ├── booking/              public booking app: Angular with server rendering
│   ├── pro/                  professionals' app: Angular, signed in
│   └── api/                  FastAPI service
│       ├── src/amigo_api/
│       │   ├── main.py       builds the app and mounts each module's router
│       │   ├── platform/     settings, database session, sign-in checks, errors, logging
│       │   └── modules/      one folder per domain, see below
│       └── tests/
├── libs/
│   ├── core/                 config, sign-in, guards, interceptors, route constants
│   ├── api-client/           TypeScript client generated from the API's schema
│   ├── ui/                   shared components, pipes, design tokens
│   ├── booking/              the booking flow, used by apps/booking
│   └── pro/
│       ├── schedule/         the day, booking requests, confirming
│       ├── services/         what they offer, job length, price
│       ├── payments/         how each job was paid
│       └── settings/         business details, hours, booking link
├── supabase/
│   ├── migrations/           every schema change and access rule, as SQL
│   └── seed.sql              invented data for local use
├── docs/                     PRODUCT, SECURITY, ROADMAP, adr/, features/, ux/
└── .claude/                  the agent swarm
```

## Front end

Each area is a domain library that its app mounts through a lazy route. An app holds only
routing, layout and startup.

| Address | App | Library |
| --- | --- | --- |
| `/b/<business>` | `booking` | `libs/booking` |
| `/schedule` | `pro` | `libs/pro/schedule` |
| `/services` | `pro` | `libs/pro/services` |
| `/payments` | `pro` | `libs/pro/payments` |
| `/settings` | `pro` | `libs/pro/settings` |

### Who may import whom

Nx tags enforce these rules, so a wrong import fails lint.

| Project | May import |
| --- | --- |
| An app | its own domain libraries, `core`, `ui` |
| A domain library | `core`, `ui`, `api-client`, never another domain library |
| `core` | `api-client` |
| `api-client`, `ui` | nothing in the workspace |

- **`ui` cannot fetch.** It takes data as inputs, which keeps shared components reusable.
- **Code two domains need** moves to `ui` or `core`, never across.
- **A library exports its routes** from `src/index.ts` and nothing else.
- These walls are also what lets two agents build in parallel without touching the same files.

### Rules every screen follows

- Standalone components with signals. RxJS stays at the HTTP edge.
- Phone width first.
- A shareable page loads from its URL alone.
- Loading, empty, failed and unknown are four different states. An unknown value is never `0`.
- A failed request is reported once, where it happened, with a way to retry.

## API

One service, split into modules that match the product's domains.

| Module | Owns |
| --- | --- |
| `businesses` | the professional's business, hours, time zone, booking link |
| `catalog` | services, job length, price |
| `customers` | names, contact details, addresses |
| `travel` | address lookup and drive times: the only module that calls the map provider |
| `scheduling` | reachable times, booking requests, confirmations |
| `payments` | how a job was paid: a record, never a charge |
| `notifications` | what is sent, to whom and in which language: the only module that calls a message provider |

Each module has the same shape: `router.py` (HTTP only), `schemas.py` (what goes in and out),
`service.py` (the rules) and `repository.py` (the queries). A module calls another through its
`service.py`, never its tables. An import check in CI enforces both.

**The API's schema is the contract.** FastAPI publishes it, `libs/api-client` is generated from
it, and CI fails if the committed client is out of date. Nobody writes a request type by hand.

## How a time gets offered

This is the heart of the product, so it lives in one place: `scheduling`.

1. The customer picks a service and enters an address. `travel` turns it into a location, and checks
   that it is inside the service area.
2. `scheduling` takes the business's hours and the bookings around each gap.
3. A time is offered only if the professional can drive from the job before, finish this one and
   still reach the job after.
4. The customer requests a time. The API checks it again, because it may have gone, and holds it.
5. The professional confirms or declines. **A hold lasts 24 hours, and never past the time
   itself.** If it ends without an answer, the time is offered again and the customer is told.

Rules:

- **Two bookings never overlap, whether held or confirmed.** A database constraint guarantees it, not only code.
  Drive time between them is checked in the same transaction, one business at a time.
- **The service area is a road distance** from the home base. The exact distance is compared, and one
  equal to the limit is inside. The circle on the professional's map is only a preview, and says so.
- **Customers see exact start times**, not arrival windows.
- **The day runs from the first arrival to the last finish.** The first job can start at opening time and
  the last ends by closing. The drives from and to home fall outside those hours.
- **An unknown drive time is not zero.** If the provider is slow or down, `scheduling` uses a cautious
  allowance that the business sets. The request is marked "travel not checked" for the professional,
  who decides. The customer is told that the professional still has to check.
- **An unknown road distance is not a yes.** If the straight line is already over the limit, the address
  is outside. Otherwise the customer can send a request marked "distance not checked".
- **Drive times are estimates**, and the copy says so.
- **Times are stored in UTC** and shown in the business's time zone, on every device.

## Messages

The first release sends **only email by itself**: a request received, confirmed, declined or expired.

- `scheduling` says what happened. `notifications` decides the message, language and channel, so
  adding WhatsApp later changes one module.
- Messages are sent after the booking is saved, from a stored queue with retries. A provider that
  is down never loses or blocks a booking.
- The app shows the same status as the message. An email can be late or land in spam.
- **WhatsApp comes in two steps.** The first release has a button that opens WhatsApp with the
  message written, which the professional sends from their own account: a plain link, with no
  provider. It needs the customer's phone number, so the booking form asks for one. Later,
  automatic messages through WhatsApp's business platform. That one needs an approved business
  account, approved message templates, the customer's consent and a cost per message.

## Languages

Everything ships in **Spanish and English, with Spanish as the default**.

- Each library holds one translation file per language. CI fails if a key is missing from either.
- The reader can switch, and the choice is remembered. A booking link can also name a language.
- A customer's messages use the language they booked in.
- Dates, times and money follow the language. What a professional types, such as a service name,
  is shown as written.
- Layouts are checked in both.

## Data

- **Every business row carries its `business_id`.** The API checks it, and a database rule checks
  it again. See [SECURITY.md](docs/SECURITY.md#keeping-businesses-apart).
- **Schema changes are SQL files** in `supabase/migrations/`, reviewed like code. Nobody edits a
  shared database by hand.
- **A release's migration works with the version before it**, so a release can be rolled back.
- Locations use PostGIS. Money is stored as whole cents with its currency.

## Build and delivery

- **One container per app**, on a managed container service. No cluster to run.
- **A worker** runs from the API's image. It ends expired holds and sends queued messages, so
  neither depends on someone having a page open.
- **Configuration comes from the environment** when a container starts, so the same image runs in
  test and production. Browser configuration is public by definition and holds no secret.
- **CI on every pull request**: format, lint, import rules, types, tests, builds, a check that
  the generated client is current, and a dependency scan. Only affected projects run on a branch.
- **Three environments**: local, test and production, each with its own Supabase project. Local
  runs in containers and needs no cloud account. Production data is never copied down.

## Tests

| What | With |
| --- | --- |
| Angular libraries | Vitest, one coverage threshold per library that only goes up |
| API rules | pytest, against a real Postgres |
| Reachable times | a table of cases: back-to-back jobs, midnight, clock changes, unknown drive time |
| Two requests for one time | a test that sends both at once |
| One business reading another's data | a test for every endpoint |
| The booking journey | a browser test at phone width |

The map provider is faked in tests, in its real response shape. No test calls it.

## Decisions

**Accepted** by the project owner on 2026-12-26.

| Decision | Instead of | Main cost | ADR |
| --- | --- | --- | --- |
| Two Angular apps, public and signed in | one app for both | two builds to run | [0001](docs/adr/0001-split-the-front-end-into-two-angular-apps.md) |
| Python API with FastAPI | NestJS; the database platform alone | a second language, and types cannot be shared directly | [0003](docs/adr/0003-build-the-api-with-fastapi-and-generate-its-client.md) |
| Supabase for Postgres and sign-in | Postgres with Auth0; Firebase | one vendor holds data and sign-in | [0004](docs/adr/0004-use-supabase-behind-the-api.md) |
| Managed containers | serverless; Kubernetes | less control than a cluster | [0005](docs/adr/0005-run-on-managed-containers.md) |
| A request holds its time for a limited period | first to be confirmed wins | an unanswered request blocks a time until it expires | to write |
| Email first, WhatsApp later | text messages; WhatsApp at launch | the customer must give an email, and may read it late | to write |
| Spanish and English, Spanish by default | one language | every string is written and checked twice | to write |

Also accepted on 2026-12-26, as working details of the decisions above:

| Decision | Why |
| --- | --- |
| Nx workspace at the repo root | one toolchain for people and agents, with import rules in lint |
| Generate the TypeScript client | it replaces the types a Python API cannot share |
| All data goes through the API | one place to enforce access |
| Domain modules in the API match the libraries | a feature has one obvious home on each side |
| Zoneless Angular, tested with Vitest | the current default for a new app |
| Python managed with `uv`, checked with Ruff and a type checker | fast, and one lockfile |
| GitHub Actions for CI | the repo is already on GitHub |

**Open.**

| Question | Blocks | Recommendation |
| --- | --- | --- |
| Which map provider? | reachable times | compare price, cache terms and coverage where the first users work |
| Which container service? | the test environment | decide with the Supabase region, so the API sits near its data |
| Which email provider? | booking requests | compare delivery, price and where data is kept |
| Which component library? | the first screen | choose with the design system |

## Later

Smart Loop, Smart Reply and fleets are not in the first release. Two choices leave room for them:
`scheduling` stays the only place that decides what is reachable, and data belongs to a business
rather than to a person. Automatic WhatsApp messages come later too. Build nothing else for them now.
