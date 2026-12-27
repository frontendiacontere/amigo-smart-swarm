# 0003. Store instants in UTC and decide in the business time zone

Status: Accepted
Date: 2026-12-26

## Context

"Open from 9 to 5" is about local time, and a booking is a moment. Mixing them breaks bookings
twice a year, when clocks change, and for anyone whose phone is in another zone.

## Decision

1. A moment is stored in UTC and sent with its offset. A time without a zone is refused.
2. Business hours are stored as local times, next to the business's named zone, such as
   `America/Los_Angeles`.
3. Which day it is, and whether the business is open, is worked out in the business's zone.
4. The apps show times in the business's zone, not the phone's.
5. Code asks one clock for the current time, so tests can set it.
6. Tests cover midnight, both clock changes and a customer in another zone.

## Consequences

- Every date calculation has to name its zone.
- If a business moves to another zone, existing bookings keep their moment, and the person is told.
