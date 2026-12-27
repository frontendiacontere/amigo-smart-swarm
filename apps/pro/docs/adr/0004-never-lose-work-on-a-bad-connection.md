# 0004. Never lose work on a bad connection

Status: Accepted
Date: 2026-12-26

## Context

Professionals work from a van, where the signal comes and goes. Full offline use would need local
storage of customers' data and a way to settle conflicts, which is too much for a first release.

## Decision

1. What someone typed stays on the screen until the API confirms it was saved.
2. A failed request is reported once, where it happened, with a retry. A retry never creates a
   second record (API-0004).
3. A screen that cannot refresh keeps what it already shows, and says how old it is.
4. A button that saves shows that it is working, and cannot be pressed twice.
5. The app does not work offline, and says so when there is no connection.

## Consequences

- Someone with no signal cannot see tomorrow's schedule unless the screen is already open.
- Look again after the first trial. If that hurts, a read-only copy of today's schedule is the
  first thing to add.
