# 0001. Check sign-in in one place

Status: Accepted
Date: 2026-12-26

## Context

Every screen here needs a signed-in professional. If each screen handles sign-in its own way, one
will be missed, and an expired session will look different everywhere.

## Decision

1. Every route is behind one guard, except signing in and its return page. A new route is guarded
   unless it is listed as public.
2. One interceptor in `libs/core` adds the token, and only to calls to our own API.
3. When a session expires, the app renews it once. If that fails, it goes to sign-in and comes back
   to the same screen.
4. Signing out clears everything the app holds, in every open tab.
5. Only `libs/core` knows that Supabase provides sign-in.
6. The guard is for convenience. The API decides what a user may see.

## Consequences

- A screen can assume there is a signed-in business, which keeps it simple.
- Where the session is kept, browser storage or a secure cookie, is a separate decision and still
  open.
