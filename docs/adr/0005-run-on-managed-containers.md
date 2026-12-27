# 0005. Run on managed containers

Status: Accepted
Date: 2026-12-26

## Context

We need to run a server-rendered app, a signed-in app, an API and a small background worker, for
few users at first and without someone to operate them full time.

We considered Kubernetes, which is the most control and by far the most to run, and serverless or
edge platforms, which are very fast for pages but a poorer fit for a Python API with database
connections and background work.

## Decision

1. Each app is one container image on a managed container service. We run no cluster.
2. **The worker is the API's image with a different start command.** It ends expired holds and
   sends queued messages. Two workers running at once must be safe.
3. An image is built once and moves from test to production unchanged. Configuration comes from
   the environment when it starts, and secrets from the host's secret store.
4. Browser configuration is read at startup and is public, so it never holds a secret.
5. Images use a small base, pinned, and run without root.
6. Each container has a health check, and stops cleanly when asked.
7. Migrations run as their own step before a release, and work with the version already running.
8. A release can be rolled back with one command. Production releases need a person's approval.
9. The API runs in a region close to the database.

## Consequences

- Little to operate, and a normal container can move to another host or to a cluster later.
- A service that scales to zero is cheap but slow to wake. The booking page must not be the thing
  that wakes it, so the booking app and the API may need one instance always running, which costs
  money every month.
- The worker must run all the time, or on a schedule short enough for holds to end on time.
- Many small instances can use up database connections. The API uses a pool with a limit.
- The service and its region are still to be chosen. Until then nothing may depend on one host's
  features.
