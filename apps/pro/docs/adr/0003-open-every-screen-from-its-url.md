# 0003. Open every screen from its URL

Status: Accepted
Date: 2026-12-26

## Context

A professional opens the app from a notification, a bookmark or a link they sent themselves. A
screen that only works after clicking through another one fails all three.

## Decision

1. Every screen and side panel loads from its URL alone.
2. The day, filters and open item are in the URL. Personal data is not: a URL carries ids.
3. The browser's Back does what it says, including closing a panel.
4. An item that does not exist, or belongs to another business, shows the same "not found".

## Consequences

- Each screen loads its own data instead of receiving it from the one before.
- URLs become something people keep, so changing one needs a redirect.
