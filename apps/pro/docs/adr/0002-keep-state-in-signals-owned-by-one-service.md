# 0002. Keep state in signals owned by one service

Status: Accepted
Date: 2026-12-26

## Context

The app is a handful of screens over an API. A state library adds ceremony we do not need yet. No
rule at all ends with two screens holding different copies of the same booking.

## Decision

1. State the API owns, such as bookings, lives in one service per domain library. Components read
   it and never keep a copy.
2. State only a component needs stays in that component.
3. A service exposes read-only signals and named methods that change them. Anything that can be
   worked out is `computed`.
4. RxJS stops at the HTTP call.
5. After a change is saved, the app uses the API's answer, not its own guess.
6. No state library. Adding one needs an ADR.

## Consequences

- Less to learn, and each library stays independent.
- Two domains that need the same data each ask the API for it.
- Look again if several screens must stay in step with live updates.
