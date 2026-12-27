# 0001. Split the front end into two Angular apps

Status: Accepted
Date: 2026-12-26

## Context

AmigoSmart has two users with little in common. A customer opens a booking link once, on a
phone, often on a slow connection, without an account. A professional is signed in and works in
the product every day.

We considered one Angular app with two lazy areas. It is simpler to build and run, but the
public page would share a build, an address and a content policy with the signed-in app, and a
change for one could slow or break the other. We considered another framework and saw no need
strong enough to give up the one we know.

## Decision

1. `apps/booking` is public and rendered on a server. `apps/pro` is signed in and runs in the
   browser.
2. Each has its own build, address, container and content policy.
3. An app holds only routing, layout and startup. Screens live in domain libraries, mounted
   through lazy routes.
4. The booking app never imports a library from `libs/pro/`.
5. Components are standalone and use signals. The apps are zoneless, and tested with Vitest.
6. Each app has a size budget that fails the build. Foundation sets the first numbers from a
   measured empty app.

## Consequences

- Two builds and two deployments. Shared code has to be kept in libraries on purpose.
- Server rendering adds a running process, and code in `libs/booking`, `core` and `ui` must work
  without a browser.
- A shared component that grows costs the booking page too, which is what the budget catches.
- Look again if the two apps end up sharing most of their screens.
