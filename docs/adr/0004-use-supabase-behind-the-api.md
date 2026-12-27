# 0004. Use Supabase for data and sign-in, behind the API

Status: Accepted
Date: 2026-12-26

## Context

Bookings are relational: they belong to a business, must not overlap, and are searched by time
and place. That suits Postgres, with PostGIS for locations. Professionals need sign-in, and we do
not want to store passwords.

We considered Postgres with Auth0, which is two vendors for one small product, and Firebase, whose
document database makes overlaps and location searches harder.

Supabase also lets a browser query the database directly. That is quick to start with, but every
booking rule would then need a second home in database policies, and a missing policy would be
public at once.

## Decision

1. Supabase provides Postgres and professionals' sign-in. Customers have no account.
2. **The browser uses Supabase only to sign in.** All data goes through the API, and Supabase's
   automatic data API is off.
3. The API verifies each token against Supabase's published keys: signature, issuer, audience and
   expiry. It finds the business from the signed-in user, never from the request.
4. **Row-level security is on for every table and denies by default**, as a second check.
5. The API connects as its own role, which owns no table and cannot bypass row-level security. It
   sets the current business inside each transaction. The service key and the `postgres` role never
   serve a request.
6. Public booking endpoints have no signed-in user. They set the business from the booking link,
   and use narrow queries that return only what [SECURITY.md](../SECURITY.md#the-public-booking-page)
   allows.
7. Schema and access rules are SQL files in `supabase/migrations/`. Local, test and production are
   separate, and nobody edits a shared one by hand.
8. Overlapping bookings are refused by a database constraint.

## Consequences

- More API code than querying from the browser, in exchange for one place that decides access.
- Row-level security fails quietly if the API ever connects with the wrong role. A test must query
  as the wrong business, both through the API and directly.
- One vendor holds data and sign-in. The data is plain Postgres and can move. Moving sign-in would
  be harder, so only `core` and the API's sign-in check may know Supabase is there.
- Production needs a paid plan, for backups and so that it is never paused. Confirm the current
  price and limits before launch.
- Where sessions are kept in the browser is a separate decision, still open.
