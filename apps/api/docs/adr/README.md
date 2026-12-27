# API decisions

Decisions that constrain only the API. Cite them as `API-0001`. Those that cross apps are in the
[root ADRs](../../../../docs/adr/README.md), which also say how to write one, and apply here too.

## Index

| ADR | Decision | Status |
| --- | --- | --- |
| [0001](0001-return-every-error-in-one-shape.md) | Return every error in one shape | Accepted |
| [0002](0002-give-every-request-one-business-and-one-transaction.md) | Give every request one business and one transaction | Accepted |
| [0003](0003-store-instants-in-utc-and-decide-in-the-business-time-zone.md) | Store instants in UTC and decide in the business time zone | Accepted |
| [0004](0004-make-every-write-safe-to-repeat.md) | Make every write safe to repeat | Accepted |

## Not yet written

- The 24-hour hold and its expiry
- Reachable times: the calculation and its limits
- Caching drive times, once the map provider is chosen
- Logging without personal data
- Rate limits
- Database migrations
