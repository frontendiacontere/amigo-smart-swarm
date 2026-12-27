# Roadmap

The project's phases and where each stands. The `orchestrator` agent keeps this file current.
See [SWARM.md](SWARM.md) for how to run it.

**Current phase:** 1. Define
**Plan status:** proposed. The phases, items and exit criteria below wait for approval.

Statuses: `todo`, `doing`, `blocked` (by what), `done` (with evidence). A phase closes when
every exit criterion has evidence and the person says so.

## 1. Define

Agree what the first release is.

| Item | Agent | Status |
| --- | --- | --- |
| Product doc: users, purpose, scope, principles, open decisions | person | done: [PRODUCT.md](PRODUCT.md), some of it still proposed |
| First-release feature doc: user stories, acceptance criteria, definition of done, out of scope | `product-manager` | todo |
| Product terms, in `docs/GLOSSARY.md` | `product-manager` | todo |
| Answers to the feature doc's open questions | person | todo |

**Exit:** the person has approved the feature doc, and no open question changes what gets built.

## 2. Decide

Record the technical decisions as ADRs in `docs/adr/`, in this order.

| Item | Agent | Status |
| --- | --- | --- |
| Stack: front end, back end, database | `architect` | done: [ADRs 0001 to 0005](adr/README.md) |
| First decisions for each app | `architect` | done: [booking](../apps/booking/docs/adr/README.md), [pro](../apps/pro/docs/adr/README.md), [api](../apps/api/docs/adr/README.md) |
| Hold, email and language ADRs, already decided | `architect` | todo |
| Monorepo layout and tooling | `architect` | todo |
| Check commands, test approach, QA's browser tool, running locally | `architect` | todo |
| Sign-in, access and personal data | `architect` | todo |
| Address lookup and drive-time provider | `architect` | todo |
| Email provider | `architect` | todo |
| Hosting and CI | `architect` | todo |
| Visual identity | person | done: [DESIGN.md](ux/DESIGN.md) |
| Component library | `architect` | done: [ADR 0009](adr/0009-build-the-shared-interface-on-optimus-ui.md) |
| Translations | `architect` | todo |

**Exit:** each ADR is accepted, `CLAUDE.md` names the commands and folders, and the agent guard
matches the layout and host.

## 3. Foundation

An empty app that builds, is tested and runs, before any feature.

| Item | Agent | Status |
| --- | --- | --- |
| Workspace, tooling and dependencies | `devops-engineer` | todo |
| Smallest app: one page, one endpoint, one stored record | `developer` | todo |
| CI running every check | `devops-engineer` | todo |
| A test environment | `devops-engineer` | todo |

**Exit:** a fresh clone runs from the README, every check passes in CI, and `qa-engineer` has
reached the app in the browser.

## 4. Build the first release

One feature at a time, each through the full swarm flow.

| Item | Depends on | Status |
| --- | --- | --- |
| Professional sets up their business, services and hours | Foundation | todo |
| Customer opens the booking link, picks a service and enters an address | Setup | todo |
| Addresses outside the service area are refused politely | Booking link, drive-time provider | todo |
| Only times the professional can reach are offered | Booking link, drive-time provider | todo |
| Customer requests a time, and the professional confirms it | Reachable times | todo |
| Professional sees the day's jobs in order, with addresses and drives | Confirmed booking | todo |
| Professional moves or cancels an appointment | Confirmed booking | todo |
| Professional finishes the job and records how it was paid | Confirmed booking | todo |

**Exit:** every acceptance criterion in the first-release feature doc has passed QA, and no open
defect blocks release.

## 5. Release

| Item | Agent | Status |
| --- | --- | --- |
| Full journey checked on phones, as professional and as customer | `qa-engineer` | todo |
| Security and privacy review | `architect` | todo |
| Every claim in the product checked | `product-manager` | todo |
| Production, backups, monitoring and a way to roll back | `devops-engineer` | todo |
| Trial with a few professionals | person | todo |

**Exit:** the person approves the launch.

## Later

Not in the first release: Smart Loop recommendations, Smart Reply, automatic WhatsApp messages,
fleets.

## Decisions

| Date | Decision | Where |
| --- | --- | --- |
| 2026-12-26 | Two Angular apps, a FastAPI back end, Supabase, managed containers | [ADRs 0001 to 0005](adr/README.md) |
| 2026-12-26 | The first eleven app decisions | [index](adr/README.md#where-an-adr-goes) |
| 2026-12-26 | A booking request holds its time for 24 hours, never past the time itself | [ARCHITECTURE.md](../ARCHITECTURE.md#how-a-time-gets-offered) |
| 2026-12-26 | Email first, with a WhatsApp button; automatic WhatsApp messages later | [ARCHITECTURE.md](../ARCHITECTURE.md#messages) |
| 2026-12-26 | Service area by road distance, exact start times, the working day from first arrival to last finish, and a cautious allowance when a drive cannot be checked | [ARCHITECTURE.md](../ARCHITECTURE.md#how-a-time-gets-offered) |
| 2026-12-26 | The visual identity is chosen | [DESIGN.md](ux/DESIGN.md) |
| 2026-12-26 | The shared interface is built on Optimus UI | [ADR 0009](adr/0009-build-the-shared-interface-on-optimus-ui.md) |
| 2026-12-26 | Spanish and English, Spanish by default | [ARCHITECTURE.md](../ARCHITECTURE.md#languages) |
