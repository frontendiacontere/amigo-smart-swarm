# 0004. Make every write safe to repeat

Status: Accepted
Date: 2026-12-26

## Context

On a weak connection, a request can succeed while its answer is lost. The person tries again, and
now there are two bookings, two payments or two emails.

## Decision

1. A request that creates something carries a key made by the app. The same key returns the first
   result instead of creating another.
2. A key belongs to one business or visitor, and is kept for at least 24 hours.
3. A change of status, such as confirming, names the status it expects. If that is out of date, the
   API refuses and returns the current one.
4. Messages are saved with the change that causes them, and sent by the worker. Each has an id, so
   a retry does not normally send it twice.
5. The database refuses overlapping bookings, whatever the code does.

## Consequences

- The apps must create a key per action and reuse it when they retry.
- A provider can still deliver a message twice in rare cases. We accept that.
