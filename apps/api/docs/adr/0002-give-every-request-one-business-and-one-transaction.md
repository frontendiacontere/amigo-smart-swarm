# 0002. Give every request one business and one transaction

Status: Accepted
Date: 2026-12-26

## Context

Keeping businesses apart depends on two checks (ADR-0004). Both fail if one endpoint opens its own
connection or forgets to say whose data it wants.

## Decision

1. One shared dependency works out the business, opens the transaction and sets the business in it.
   An endpoint cannot reach the database any other way.
2. The business comes from the signed-in user or the booking link, never from the body or a query.
3. A request is one transaction: all of it is saved, or none.
4. Outside services are never called while a transaction is open.
5. The worker sets a business for each item it handles, and follows the same rules.
6. Every endpoint has a test that asks for its data as the wrong business.

## Consequences

- An endpoint that needs an outside answer does it in steps: read, call, then check again and save.
- Work across all businesses, such as a report, needs its own role and its own ADR.
