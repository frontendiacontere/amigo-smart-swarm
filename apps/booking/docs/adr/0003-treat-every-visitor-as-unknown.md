# 0003. Treat every visitor as unknown

Status: Accepted
Date: 2026-12-26

## Context

The page is open to anyone with the link, including bots, and a careful visitor could use it to
learn where a professional is. The rules are in
[SECURITY.md](../../../../docs/SECURITY.md#the-public-booking-page). This records what the app
itself does about them.

## Decision

1. The app shows only what the public API returns, and that is only the business name, its services
   and the times offered.
2. When no time is available, the message does not mention a distance, a place or another booking.
3. When a limit is reached, the page says so plainly and offers another way to contact the
   business, if there is one.
4. Scripts run only with the nonce of that request. Nothing loads from another site, except the bot
   check if one is adopted.
5. No analytics or tracking in the first release.
6. Private links are marked not to be indexed, and send no referrer.

## Consequences

- Some customers will not understand why there are no times. The copy has to help without giving
  the reason away.
- A bot check from another company needs its own exception in the content policy, and an ADR.
