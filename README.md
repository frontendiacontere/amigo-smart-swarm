# AmigoSmart

Bookings that make geographic sense, for professionals who work from a van.

An ordinary calendar shows 2:00 p.m. as free even when the last job ends at 1:45 across town. AmigoSmart looks at
where the customer is, how long the job takes and how long the drive is, and offers only the times the
professional can reach.

> **Status: being defined. There is no app to run yet.** This repo holds the product, architecture and
> design decisions, and the AI agents that will help build it. The [roadmap](docs/ROADMAP.md) shows what comes next.

## The first release

1. A professional, such as a pet groomer or a car detailer, sets up their business and shares a booking link.
2. A customer opens it, with no account, picks a service and enters an address.
3. They request one of the times the professional can reach.
4. The professional confirms, does the job and records how they were paid.

In Spanish and English, Spanish by default. AmigoSmart records payments but never processes them.
[More about the product](docs/PRODUCT.md)

## How it will be built

| Part | What it is | Technology |
| --- | --- | --- |
| `apps/booking` | public booking page | Angular, rendered on the server |
| `apps/pro` | the professional's app, signed in | Angular |
| `apps/api` | every booking rule, and the only way to the data | Python, FastAPI |
| Data and sign-in | behind the API | Supabase |

All in one Nx workspace. For now, the `apps/` folders hold only their decision records.
[More about the architecture](ARCHITECTURE.md)

## Where to find things

| To learn | Read |
| --- | --- |
| Who it is for, and what is decided or open | [docs/PRODUCT.md](docs/PRODUCT.md) |
| How the system fits together | [ARCHITECTURE.md](ARCHITECTURE.md) |
| What protects people's data | [docs/SECURITY.md](docs/SECURITY.md) |
| Why each technical decision was made | [docs/adr/](docs/adr/README.md) |
| How it looks | [docs/ux/DESIGN.md](docs/ux/DESIGN.md) |
| What is done and what is next | [docs/ROADMAP.md](docs/ROADMAP.md) |
| How the AI agents work | [docs/SWARM.md](docs/SWARM.md) |
| How we set them up, in Spanish | [docs/AI-WORKFLOW.md](docs/AI-WORKFLOW.md) |

## Working with the agents

You need [Claude Code](https://code.claude.com/docs), `git` and `python3`.
Clone the repo rather than downloading the ZIP: outside a git repo, the hook refuses every file change.

1. Run `claude` in the repo root and accept the prompt to trust the folder. Without that, the hook that keeps
   each agent within its role does not run.
2. Ask where the project stands, then take the next step:

```text
/orchestrate            where the project stands, and what is next
/orchestrate next       run the next step, up to your next decision
/swarm <task>           build one task and have other agents check it
```

The agents stop for your approval at each decision, and before anything is pushed.

## Making a change

- Work on a branch, never on `main`.
- Follow the decision records. If a technical decision is missing, write one first, from the
  [template](docs/adr/TEMPLATE.md).
- Never commit secrets or real customer data. Use invented names and addresses.

Setup, run and test commands will be added here with the first working app.

## License

[MIT](LICENSE), except two design skills from other authors, which keep their own Apache 2.0 licenses:
[`frontend-design`](.claude/skills/frontend-design/LICENSE.txt), from Anthropic, and
[`impeccable`](.claude/skills/impeccable/LICENSE), from pbakaus, with its [notices](.claude/skills/impeccable/NOTICE.md).
