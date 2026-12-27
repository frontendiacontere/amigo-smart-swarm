---
name: supabase-data
description: How AmigoSmart changes its Postgres schema and keeps businesses apart. Use when planning, writing or reviewing a migration, a table, an access policy or a query.
---

# Data in AmigoSmart

The reasons are in ADR-0004, API-0002 and `docs/SECURITY.md`. The API is the only client. Supabase's data
API is off, and the browser never queries.

## Migrations

- One SQL file per change in `supabase/migrations/`. Never edit one that has been merged.
- It must work with the version of the API already running: add, move over, then remove in a later
  release.
- Run it from empty, and on top of the seed. Never run it against a shared environment yourself.
- Adding an index or a constraint to a table with data can lock it. Say so in the report.

## Every business table

It has `business_id`, row-level security, a policy and an index that starts with `business_id`.

```sql
create extension if not exists btree_gist;

create role amigo_api login noinherit nobypassrls;
grant usage on schema public to amigo_api;

create function current_business() returns uuid language sql stable as $$
  select nullif(current_setting('app.business_id', true), '')::uuid
$$;

create table bookings (
  id uuid primary key default gen_random_uuid(),
  business_id uuid not null,
  during tstzrange not null check (not isempty(during)),
  status text not null check (status in ('held', 'confirmed', 'declined', 'expired', 'canceled', 'done')),
  hold_until timestamptz check ((status = 'held') = (hold_until is not null)),
  exclude using gist (business_id with =, during with &&)
    where (status in ('held', 'confirmed'))
);
create index on bookings (business_id, lower(during));

alter table bookings enable row level security;
create policy own_business on bookings to amigo_api
  using (business_id = current_business())
  with check (business_id = current_business());
grant select, insert, update on bookings to amigo_api;
```

- `nullif` matters: after one transaction sets the value, later ones on the same connection see an
  empty text, not null. Without it the query fails instead of returning nothing.
- The role's password is set outside the migration, from the secret store.
- The constraint cannot look at the clock. An expired hold blocks its time until its status changes,
  so the worker expires holds, and a new request first expires any that are due for that business.
- Never grant `amigo_api` membership in `postgres` or another Supabase role: it would inherit their
  access.

## Every transaction

```sql
begin;
select set_config('app.business_id', '00000000-0000-0000-0000-000000000001', true);
-- queries
commit;
```

The `true` keeps the value inside this transaction. Without it, the next request on the same connection
sees another business's data.

Connect as `amigo_api`, directly or through Supabase's session pooler. The transaction pooler does not
support prepared statements. Never use the service key or `postgres` to serve a request.

## Types

UTC `timestamptz` for moments, `time` plus a named zone for opening hours, whole cents plus a currency for
money, PostGIS `geography` for places.

## Tests

As `amigo_api`, for every table: with no business set, no rows; as business A, none of B's; writing a row
for B fails. Then two overlapping requests at the same moment: exactly one succeeds.
