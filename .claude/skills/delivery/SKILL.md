---
name: delivery
description: How AmigoSmart builds, checks and ships - containers, GitHub Actions, dependencies and configuration. Use when changing or reviewing anything outside app code, or when a build is red.
---

# Delivery in AmigoSmart

The reasons are in ADR-0002, ADR-0005 and `docs/SECURITY.md`. The container service is not chosen: use
nothing that works on only one host.

## Containers

- One image per app. The worker is the API's image with another start command.
- Build in stages, so the final image has no compiler, package cache, source map or test.
- Pin the base by digest. Run as a normal user. Listen on the port given in the environment.
- Copy the lockfile and install before copying the code, so a code change does not reinstall.
- A `.dockerignore` keeps out `.git`, `.env*`, `node_modules`, `.venv` and `docs`.
- Handle the stop signal: finish current requests, then exit.
- Two health checks: "running", which touches nothing else, and "ready", which checks the database.
- No secret in a build argument or a layer: both can be read from the image.

## GitHub Actions

- `permissions: contents: read` at the top. Give a job more only where it needs it.
- Pin each action to a full commit, with its version in a comment.
- Install exactly what the lockfile says: `npm ci`, `uv sync --locked`.
- Pull requests run affected projects, and `main` runs everything. Fetch enough history to compare.
- Never run a pull request's code with secrets: no `pull_request_target` that checks it out.
- Cancel older runs of the same branch, but never a release.
- Checks: format, lint, import rules, types, tests, builds, client up to date, secrets, vulnerabilities.

## Dependencies

- Prefer what the platform already does. A package must save more than it costs to maintain.
- Check its licence, last release, size, install scripts and known problems.
- Commit the manifest and lockfile together. Never force past a conflict.
- An exception for a vulnerability has a reason and an end date.

## Versions

Angular decides the Node version. Read `engines` in the installed `@angular/core`, and set the same version
in the repo, CI and the images.

## Configuration

Read at startup and checked at once: a missing value stops the start and names itself. `.env.example` lists
every name with no value. Anything the browser reads is public.

## Red build

Read the first error, not the last. Reproduce it with the same command. Say whether it is the change, the
pipeline or an unstable test, and show the line. Never rerun until green.

## Before you report

Build the image, start it, call both health checks, stop it, and say how big it is.
