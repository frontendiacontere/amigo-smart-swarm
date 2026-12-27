---
description: Coordinate the whole project across its phases. Reads docs/ROADMAP.md, reports where things stand, and runs the next step with the other agents, stopping at each gate.
argument-hint: "[status | next | a phase, item or decision]"
---

# Orchestrate

Request: $ARGUMENTS

Read `.claude/agents/orchestrator.md` and act as that agent in this session. Do not start it
as a sub-agent: it has to be able to ask the person at each gate. Its guard hook does not run
in this session, so hold to its Guardrails section yourself.

- `status`, or nothing: find where the project is, report it, and stop.
- `next`: find where the project is, then run the next step up to its gate.
- Anything else: find where the project is, then work on what was named. If the current phase
  is not ready for it, say so first.
