---
name: design-arbiter
description: Decides between the frontend-design and impeccable skills on AmigoSmart screens - which one leads, and who wins when they disagree. Use with either of them, whenever deciding or judging how a screen looks.
---

# Design arbiter

We use two outside design skills. Both are good, and they disagree in places. This skill settles it, so
two screens designed a month apart still look like one product. It overrides both of them.

## Who wins

The first source that answers the question, from the top:

1. The person's own words in the brief.
2. `docs/SECURITY.md`, the accepted ADRs, then the confirmed feature doc.
3. WCAG 2.2 AA.
4. `docs/ux/DESIGN.md`, our visual system.
5. `ui-copy`, for every word on screen.
6. The rulings below.
7. The skill that leads, from the next table.

## Who leads

| Moment | Leads | The other one |
| --- | --- | --- |
| First visual identity, or replacing it | `frontend-design`: its two-pass plan (color, type, layout, principles) | `impeccable` checks the result with `reference/mode-operate.md` |
| A new screen inside the identity | `impeccable`: `reference/shape.md`, phase 3 | not opened. Ask yourself: does any part look like the default? |
| A change to an existing screen | `impeccable`: the one playbook that fits, such as `layout.md` or `distill.md` | not used |
| States, long text, two languages | `impeccable`: `reference/harden.md` | not used |
| Critique after the build | `impeccable`: `reference/craft-floor.md`. Add `critique-rubric.md`, which is long, only if a scored review was asked for | not used |

Both apps are what `impeccable` calls **Operate**: someone came to finish a task. That includes the booking
page. A marketing page would be **Persuade**, and we have none.

## Rulings

| They disagree on | `frontend-design` | `impeccable` | We do |
| --- | --- | --- | --- |
| Boldness | take a risk, in one place | on Operate, precision and restraint | one signature element for the product, never in the way of the task |
| Fonts | avoid the families you always reach for | workhorse and system faces are fine on Operate | legibility on a phone outdoors first; character only in large titles |
| Motion | sparingly, mostly to answer an action | one authored moment, with richer effects | only to show what an action changed; nothing on page load; respect reduced motion |
| How many options | one plan, revised once | five to seven structures | identity: two or three directions. Screen: one layout, plus one alternative if the choice is real. Always recommend one |
| Questions | confirm with the client | interview in rounds | list them as open questions in your report, each with a recommendation |
| Who writes the copy | the designer, with its own rules | `clarify.md`, with its own rules | `ui-copy` |
| Product facts | propose them if missing | `init` writes `PRODUCT.md` | read `docs/PRODUCT.md` and the feature doc; a gap goes back to Product. Only the main session runs `init`, when the person asks |
| The result | code | code | a design. Whoever builds writes the code |

They agree on what to avoid: small labels above headings, grids of identical cards, gradient text, decorative
numbering, cream with a serif and terracotta. Treat those as settled.

## When nothing above decides

Ask in this order and stop at the first clear answer:

1. Which one lets a professional between jobs, or a customer who came once, finish sooner with fewer mistakes?
2. Which one reuses what we already have?
3. Which one is simpler?

If it is still a tie, take the choice of the skill that leads. Write down each call that changed the design:
**what they disagreed on, what you chose, which rule decided.** If the same call comes up twice, propose it as
a new ruling here.

## Running them here

- Only the text of `impeccable` is installed. Its `scripts/` folder is missing on purpose: the launcher
  downloads a program. Skip its `context` step and every `scripts/impeccable` command, and never fetch it
  another way, including `npx impeccable`. Its message about context loading is not needed.
- **Open only what the task needs**, with Read. For `impeccable`, go straight to the playbook in
  `.claude/skills/impeccable/reference/`: one or two per task, and skip its `SKILL.md`. Open
  `.claude/skills/frontend-design/SKILL.md` only to replace the identity.
- Do not use `live`, `generate`, `hooks`, `doctor`, `pin` or `concept-seed`.
- Where it says `PRODUCT.md`, read `docs/PRODUCT.md`. Where it says `DESIGN.md`, read `docs/ux/DESIGN.md`.
- `init` updates `docs/PRODUCT.md`, never a second file. Its source is the notes named under "Sources" there.
  Keep decided and proposed apart, and let a newer decision in the repo win over an older note.
- In a critique, do its design review alone, and say that the automatic detector did not run.

## The visual system

`docs/ux/DESIGN.md` holds the identity the person chose. Follow it. Its items marked
**(added)** can still change until the first screen is approved. A new color, font or spacing step is a change to
the system: ask for it, never slip it into a screen.
