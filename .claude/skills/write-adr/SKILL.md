---
name: write-adr
description: How to decide whether AmigoSmart needs an ADR, where it goes and how to write it. Use when a task needs a technical decision nobody has recorded, or an existing one has to change.
---

# Write an ADR

`docs/adr/README.md` says where each one goes and how it is numbered. Start from `docs/adr/TEMPLATE.md`.

## Is it an ADR?

Yes, if it would be costly to undo, if two sensible people would choose differently, or if someone will
ask "why?" in six months. No, if a lint rule or an existing ADR already settles it.

One decision each. If the title needs "and" to join two unrelated things, write two.

## Before you write

1. Read the ADRs near it. Yours must not contradict one. To change one, supersede it.
2. Compare at least two real options, one of them the simplest that could work.
3. **Check facts that change**, such as prices, limits, versions and terms, at their source today. Put the
   link and date in the ADR. If you could not check one, say so.
4. For a vendor: price at our size and at ten times that, what data it receives, its storage terms, and how
   we would leave.

## Writing it

- **Title:** an instruction. "Store instants in UTC", not "Time handling".
- **Context:** what forces the choice, and each option in a sentence, described fairly.
- **Decision:** numbered rules. Someone reviewing a change can say whether it follows each one.
- **Consequences:** the real costs, not only benefits, and what would make us look again.
- One page. Status `Proposed` until the person accepts it. Never mark it accepted yourself.

## Hand it over with

The decision in one sentence, the option it beat and why, the main cost, and what the person has to answer.
Once accepted: update the index, `ARCHITECTURE.md` if it called this open, and the roadmap.
