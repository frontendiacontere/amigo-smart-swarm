# 0003. Build the API with FastAPI and generate its client

Status: Accepted
Date: 2026-12-26

## Context

Deciding which times a professional can reach is the core of the product. It needs one owner,
good tests, and room to grow into route optimization with Smart Loop, where Python's libraries
are strong.

We considered NestJS, which would share a language and types with the front end, and using the
database platform alone, which is less code but spreads booking rules across database policies
and functions. We chose Python. What that loses is shared types, and copying them by hand is how
a front end and an API drift apart.

## Decision

1. `apps/api` is one FastAPI service, split into the modules listed in
   [ARCHITECTURE.md](../../ARCHITECTURE.md#api).
2. Each module has `router.py` for HTTP, `schemas.py` for input and output, `service.py` for rules
   and `repository.py` for queries. A rule never lives in a router or a query.
3. **The API's published schema is the contract.** `libs/api-client` is generated from it and
   committed. CI generates it again and fails if anything differs. Nobody edits it by hand.
4. Every endpoint declares its response type, its errors and a stable operation name, because the
   generated client is only as good as the schema.
5. A value that may be unknown is optional in the schema. It is never sent as `0` or an empty text.
6. Only `travel` calls the map provider and only `notifications` calls a message provider, each
   behind an interface that tests can replace.
7. Dependencies are managed with `uv`. Ruff formats and lints, a strict type checker runs in CI,
   and pytest runs against a real Postgres.

## Consequences

- Two languages to know. A change to an endpoint includes a regenerated client in the same pull
  request.
- An API change that breaks the front end fails its type check, before anyone opens a browser.
- During a release the old front end can meet the new API. A field is removed only after nothing
  deployed uses it.
- Look again if the API stays thin and Smart Loop turns out not to need Python.
