# 0001. Return every error in one shape

Status: Accepted
Date: 2026-12-26

## Context

Two apps in two languages have to explain what went wrong. If the API sends sentences, they arrive
in one language. If each endpoint has its own shape, the apps guess.

## Decision

1. Every error uses the standard problem format (RFC 9457), plus a stable `code` and a reference
   id that also appears in the logs.
2. The apps translate the `code`. The API never sends text meant for a user.
3. Codes are listed in one file and appear in the schema, so the generated client knows them.
4. Input errors name each field that is wrong.
5. Something that belongs to another business is "not found".
6. An unexpected failure returns the reference id and nothing about its cause.

## Consequences

- Adding an error means adding a code and its text in both languages.
- A code is part of the contract: it can be added, but not renamed.
