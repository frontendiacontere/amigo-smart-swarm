# Agent swarm

Seven Claude Code agents and two commands. `/orchestrate` runs the whole project, phase by
phase. `/swarm` runs one task.

[How we set this up](AI-WORKFLOW.md), in Spanish, tells the story step by step.

Two diagrams, in Spanish, show the setup. Open them at excalidraw.com, and update them when an
agent's role, model or skills change:

- [Responsibilities](swarm-responsibilities.excalidraw): what each agent does, its model and its skills.
- [Flow](swarm-flow.excalidraw): one feature, from idea to release, with the skills each step uses.

## The project: `/orchestrate`

```text
/orchestrate            where the project stands, and the next step
/orchestrate next       run the next step, up to the next decision that is yours
/orchestrate <item>     work on a phase, item or decision
```

The `orchestrator` reads [ROADMAP.md](ROADMAP.md), briefs the other agents, checks what they
return and records progress. You agree to each phase's items, accept each ADR, close each phase
and approve anything that leaves your machine. It writes no app code; a `developer` does.

`claude --agent orchestrator` starts a session as the orchestrator, with its default model and
its guard. `/orchestrate` works in any open session, but keeps that session's model and runs
without the guard, on its written guardrails alone.

## One task: `/swarm`

This session builds the task, and agents that did not build it check it.

```text
/swarm <issue, branch or task>
/swarm <issue, branch or task> full
```

- **Light, the default:** you build, `qa-engineer` checks, and `product-manager` joins if users
  will see or read the change.
- **Full, for a new screen or area:** adds a feature doc, a design and an architecture plan before
  the build, and a design critique after QA.

You decide which findings get fixed, and whether to push. The full flow also stops for your yes
on the feature doc, then on the plan and design.

## Agents

| Agent | Role | Can write | Default model |
| --- | --- | --- | --- |
| `orchestrator` | Phases, roadmap, briefs, gates | `docs/`, each app's `docs/adr/`, `ARCHITECTURE.md`, `CLAUDE.md`, `README.md` | `opus` |
| `product-designer` | Design and copy, critique of the build | `docs/ux/` | `opus` |
| `architect` | Plan, folder tree, slices, draft ADRs | nothing | `opus` |
| `developer` | Builds one slice: large ones in parallel, or any for the orchestrator | app code | `claude-opus-5-6` |
| `qa-engineer` | Checks the running app, reviews tests, lists defects | nothing | `sonnet` |
| `product-manager` | Feature doc, user stories, terms, definition of done; validates the result | `docs/features/`, `docs/GLOSSARY.md` | `opus` |
| `devops-engineer` | CI, delivery, dependencies | everything but app code | `sonnet` |

Opus goes to building and to open-ended judgment, where a miss is expensive. `sonnet` goes to
work that follows a checklist. To change a default, edit `model` in the agent's file in
`.claude/agents/`. `opus` and `sonnet` are aliases, so they follow new releases;
`developer` is pinned to Opus 5.6. With `/swarm`, the main
session keeps whatever model you started it with.

## Skills

A skill holds how we do one kind of work, in `.claude/skills/<name>/SKILL.md`. To save context, an agent's
`skills` list, which loads in full at every start, holds only what it always needs. It opens the rest with Read
when the task calls for it. Before adding a skill to that list, ask whether most of its tasks use it.

| Skill | What it holds | Used by |
| --- | --- | --- |
| `angular` | components, state, forms, server rendering, tests | `architect`, `developer` |
| `fastapi` | modules, endpoints, errors, time, tests | `architect`, `developer` |
| `supabase-data` | migrations, access rules, constraints | `architect`, `developer` |
| `booking-cases` | 28 numbered cases with the expected result | `architect`, `developer`, `qa-engineer`, `product-manager` |
| `feature-doc` | template, and what makes a good criterion | `product-manager` |
| `ui-copy` | voice and patterns in Spanish and English | `product-designer`, always; `product-manager` |
| `design-arbiter` | which design skill leads, and who wins when they disagree | `product-designer`, always |
| `frontend-design` | from Anthropic: visual identity | `product-designer` |
| `impeccable` | from pbakaus: screens, states, critique | `product-designer` |
| `security-check` | what to try against each requirement | `qa-engineer`, always |
| `write-adr` | when, where and how to record a decision | `architect`, `orchestrator` |
| `delivery` | containers, CI, dependencies, configuration | `devops-engineer`, always |
| `wrap-up-branch` | checks, review, commit, push and pull request | the main session, when you ask |

`/swarm` loads the ones it needs before it builds. The ADRs say what we decided, and a skill says how to
do it: if they disagree, the ADR wins and the skill gets fixed. Run an example again before changing it.

**Design skills from outside.** `frontend-design` is from `anthropics/skills` at `719bc4d`, and `impeccable`
4.13.21 from `pbakaus/impeccable` at `6e77654`, both Apache 2.0. Their text is unedited, so an update is a
copy: our own rules go in `design-arbiter`. `impeccable` comes without its `scripts/` folder, hooks and extra
agents, because its launcher downloads and runs a program. That leaves out its automatic detector and live
mode. Read a new version before replacing one.

## Vendors

A different vendor checks the work than the one that built it, so the two are less likely to
share a blind spot. Every role not listed here runs on Claude, with the default model above.

| Role | Definition | Provider | Model |
| --- | --- | --- | --- |
| Second code reviewer, beside `qa-engineer` | `.claude/agents/qa-engineer.md`, sections 1 and 3 | `codex` | `gpt-6.2-sol` |
| `product-manager`, to validate only | `.claude/agents/product-manager.md`, section 2 | `antigravity` | `gemini-4-hydrogen` |

To start one, the orchestrator or `/swarm` calls T3 Code's `delegate_task`:

- `target` is the provider (`providerInstanceId`) and model in the table, and `isolation` is
  `worktree`. The child gets a separate checkout of the last commit, so commit first.
- `task` is the usual brief, plus: "Read `<definition>` in this checkout and act as that role,
  including its Guardrails. Read each skill in its `skills` list, and
  the ones it names for this task, at `.claude/skills/<name>/SKILL.md`. This checkout is the one you work in. Change no file."
- Paste in anything the child needs that is not committed. Never include a secret or real
  customer data: the brief and the code go to that vendor.

The `product-manager` that defines a feature always runs on Claude, so a different vendor
validates it. Keep other vendors to checking. The guard is a Claude Code hook and does not run for them, so
they have only their written guardrails. Afterwards, check that their work left no commit or
changed file.

Without T3 Code's tools, as in a plain terminal, `product-manager` runs on Claude and the second
review is skipped; the report says so. If T3 Code is there but the vendor or model is not
available, tell the person and let them choose.

This split is a trial. The report line on who found which defect shows whether to keep it.

## The guard

`.claude/hooks/agent-guard.py` refuses pushes, PR edits, live-environment commands and writes
outside a role. It needs `python3` and `git`. It matches command patterns, so it is a backstop
and not a sandbox.

**Trust the folder first.** Claude Code skips agent hooks, and so the guard, in a folder you have
not trusted. Run `claude` once in the repo root and accept the prompt. Until then, the agents
run on their written guardrails alone.

The orchestrator may push and open a PR once you approve it, but never force-push or merge.

The shared guardrails are repeated in the six agents it briefs. Change one in each of them, and
in the guard if it enforces that rule.

## What the ADRs still have to settle

The agents read `docs/adr/` and each app's own `docs/adr/`, and stop when a decision they need is missing. Until these are
recorded, `/swarm` can write feature docs, designs and draft ADRs, but not build:

- the map and email providers, and where browser sessions are kept;
- the component library;
- the exact check commands, and how the app is run locally, which Foundation adds to `CLAUDE.md`;
- the browser tool QA uses;
- the container service. Add its command-line tool to the guard's live-environment list.

The list of ADRs still to write is in [docs/adr/](adr/README.md).
