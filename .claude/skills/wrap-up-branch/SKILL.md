---
name: wrap-up-branch
description: Finish an AmigoSmart branch - run its checks, repair what fails, review the diff, commit, push and open a pull request. Use when the person asks to wrap up, finish or ship the current branch.
---

# Wrap up a branch

Take the branch from "the work is done" to an open pull request. Being asked to wrap up is the approval to
commit, push this branch and open its pull request. It is never approval to merge, force-push or push `main`.

If a step fails, keep the work, stop, and say exactly where. Never weaken a check to get past it.

## 1. Look before touching

1. Run `git status --short --branch` and `git fetch origin`. The base is `origin/main` unless the person names
   another. Stop if you are on the base, HEAD is detached, or the fetch fails.
2. Read the whole diff from the merge base, not only the last commit.
3. Include uncommitted changes that clearly belong to the branch. If you cannot tell whose a file is, ask before
   staging anything. Never stage `.DS_Store`, `.env*`, caches or build output.

## 2. Run the checks

| The diff has | Run |
| --- | --- |
| App code | the commands `CLAUDE.md` or the ADRs name: format, lint, types, tests, build |
| New or changed text on screen | `ui-copy`, and check that both languages have every key |
| Documents | every relative link opens, and no document contradicts an ADR or `docs/PRODUCT.md` |
| `.claude/` | the hook compiles, and every skill or file an agent names exists |

If the diff has app code and no command is named, stop and say so. Never report a check you did not run.

**Three attempts at most.** Start with the quick checks. At the first failure, stop, find the cause, fix it and
start again from the first check: that is the next attempt. After a third failure, report it. Do not commit or
push.

## 3. Check what people see

If the diff changes a screen, it needs a QA report on this version of the code, from `/swarm` or a new
`qa-engineer`. If it cannot run, go on, and say so in the pull request.

Open each screenshot before it leaves the machine. Drop any that shows a real person, an address, a token or
production.

## 4. Review the diff

Run `/code-review medium` when the diff has app code, a migration, a dependency or CI, unless it already ran on
this version. Fix the real defects the branch introduced, then go back to step 2: it counts as an attempt.
List the rest in the pull request.

## 5. Commit and push

1. Read the staged diff once more, looking for secrets, personal data and files that do not belong.
2. Commit as the repo does: one plain sentence saying what changed. No empty commit.
3. Update `docs/ROADMAP.md` if the branch finishes an item, with its evidence.
4. `git push -u origin HEAD`.

## 6. Open the pull request

Look for one on this branch first, and update it instead of opening a second. Use T3 Code's pull request tools
if they are there, or `gh`. If neither works, give the person the link GitHub prints after a push, with the title
and body ready to paste.

```markdown
## What changes
For the people who use it, or for the team. Two or three sentences.

## Decisions
ADRs or product decisions it follows or adds.

## Checked
Each command or check that ran, and its result.

## Not checked
What was skipped or could not run, and why. Never leave this out: write "Nothing" if it is true.
```

## 7. Report

The branch, the commit, the pull request's URL, attempts used, what was repaired, and what waits on the person.
Without a URL, it is not finished: say what is missing.
