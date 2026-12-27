---
description: Build a task in this session, then have independent agents check it (qa-engineer, and product-manager when users will see the change). Add "full" for a new screen or area, which also gets a feature doc, a design and an architecture plan first.
argument-hint: <issue, branch or task> [full]
---

# Swarm

Task and options: $ARGUMENTS

You build it; someone who did not build it checks it. That check is the point of this flow,
so do not add agents beyond it without a reason you can name.

## Choose the flow

- **Light, the default.** This session builds, then QA checks.
- **Full**, when the person says `full`. If the task is a new screen or a new area and they
  did not say it, recommend it in one line and let them choose.

| Agent | Light | Full |
| --- | --- | --- |
| `product-manager`, to define (feature doc, terms) | no | yes |
| `product-designer` (design) | no | yes |
| `architect` (plan) | no | yes |
| `qa-engineer` | always, one | one, or one per area |
| second code reviewer, another vendor | if app code changes | same |
| `product-manager`, to validate | if users will see or read the change | same |
| `developer` | no, you build | only for two or more large slices that share no file |
| `devops-engineer` | only if delivery, CI or a dependency changes | same |

Each agent's definition sets its default model. "Vendors" in `docs/SWARM.md` lists the roles
that run on another vendor and how to start them. Override either only when the person asks.

## Light

1. **Set up.** Read the task, `docs/PRODUCT.md`, `ARCHITECTURE.md`, `docs/SECURITY.md`, `CLAUDE.md` if there is one, and the ADRs in
   `docs/adr/` and the app's own `docs/adr/` that cover the area. If the task needs a decision no ADR makes (a framework, a
   database, a vendor), stop and put it to the person. Work on a branch, never on `main`.
2. **State what done means.** Take the criteria from the task's feature doc in
   `docs/features/` if it has one; otherwise number them yourself. Show them with any open
   question and your recommendation. Wait only if a question changes what you would build.
3. **Build**, following the ADRs. First load the skills for what you will touch: `angular`,
   `fastapi`, `supabase-data`, `booking-cases`, `ui-copy` for any text, `design-arbiter` if you change how a screen
   looks and there is no design for it, `delivery` for anything
   outside app code.
4. **Check your own work** with the format, lint, type-check, test and build commands that
   `CLAUDE.md` or the ADRs name. If none are named, say so.
5. **Freeze.** Commit on the branch, not pushed. Edit nothing until the checks below are
   back: QA tests that commit.
6. **Independent check, in one message.** Whoever validates is a new `product-manager`, never
   the one that wrote the feature doc. `qa-engineer`, holding the browser, and
   the second code reviewer and `product-manager` if they apply. Each brief gives the task text, the numbered criteria, the
   decisions made, the checkout path, the commit and its range. QA's also says how to reach
   the running app and which browser tool to use. Do not give them your opinion of the change.
7. **Triage.** Confirm each finding in the code yourself. Sort them: defect, product
   decision, docs follow-up, not a defect. **Gate: the person says what gets fixed.**
8. **Fix** it here, rerun step 4, and commit. Ask the same QA agent to recheck only the
   criteria the fixes touch. If a decision changed the feature, `product-manager` updates its
   feature doc.
9. **Ship.** Run `/code-review` on the branch. **Gate: the person approves the push and the
   PR.** Then follow the `wrap-up-branch` skill.

## Full

The light flow, with these before step 3:

1. **Define.** `product-manager` writes the feature doc and its terms. **Gate: the person
   confirms it.** Its criteria and definition of done replace step 2's. Commit it.
2. **Plan and design, in parallel.** `architect` and `product-designer`. **Gate: the person
   approves the plan, the design and any draft ADR.** Save an accepted ADR in `docs/adr/` or the app's own
   before the build. The architect's staffing is a proposal: the table above decides.
3. After QA, `product-designer` critiques its screenshots.

If developers do run in parallel: one checkout, each brief with its exact files, and you run
step 4 once when all are done. A file changed outside every list is a finding.

## Rules

- Say of every claim you pass on whether you confirmed it, ran it, or are repeating an agent.
- One agent at a time uses the browser. Tell the person while it runs.
- Nothing outward without the person's word: no push, PR, message or issue change.
- If an agent stops for a missing input, supply it. Never tell it to guess.
- If an agent reports a secret it saw, tell the person where it is and never repeat the value.

## Report

What was built, each check with its pass or fail line, the findings and their status, what
was not checked or pushed, and what waits on the person. Then one line: tokens per agent, the
real defects each reviewer found (QA, the second reviewer, `product-manager`, `/code-review`),
and which of them only that reviewer found. That line shows whether each is worth its cost.
