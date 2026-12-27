# 0002. Keep everything in one Nx workspace

Status: Accepted
Date: 2026-12-26

## Context

A feature usually changes a screen, an endpoint and a table together. In separate repositories
that is three changes to keep in step. One repository without rules has the opposite problem:
over time everything imports everything.

People and agents both build here, sometimes at the same time, so it must be clear which files
belong to which area.

## Decision

1. The two apps, the API, the libraries and the database migrations live in this repository. The
   Nx workspace is at its root, and every command runs from there.
2. Every project has the same targets, where they apply: `lint`, `typecheck`, `test`, `build`. The
   API's targets call Python tools through Nx, so one command covers both languages.
3. Nx tags enforce the import table in
   [ARCHITECTURE.md](../../ARCHITECTURE.md#who-may-import-whom). A domain library never imports
   another, and `ui` never fetches.
4. In the API, an import check enforces the same idea: a module uses another only through its
   `service.py`.
5. CI is GitHub Actions. A branch runs the projects its change affects. `main` runs everything.
6. A file outside a project that a target reads is declared as that target's input. Otherwise a
   change to it tests nothing.

## Consequences

- One pull request can hold a whole feature, and one version of the repo always fits together.
- Two toolchains to install. Setup has to be one documented command.
- Nx does not understand Python imports, so a change in the API runs all of the API's checks.
- A shared need between two domains means moving code to `core` or `ui`, which is slower than
  importing it. That friction is the point.
