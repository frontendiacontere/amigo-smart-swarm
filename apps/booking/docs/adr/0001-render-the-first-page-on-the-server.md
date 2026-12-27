# 0001. Render the first page on the server

Status: Accepted
Date: 2026-12-26

## Context

A customer opens the link once, on a phone, often on a weak signal. An empty page while the app
loads is where they leave. The link is also shared in chats, which show a preview only if the
server sends real content.

## Decision

1. The server renders the business name and its services. That page is readable before any script
   runs.
2. Available times are requested by the browser, after the customer enters an address. They are
   never rendered on the server or cached.
3. The rendered page may be cached for a short time, because it is the same for everyone. A page
   opened from a private link is never cached.
4. Code used here never touches `window`, `document` or browser storage while rendering.
5. An unknown business returns a real 404, and a failure returns a real error status.

## Consequences

- The booking app needs a running server, not only files.
- Every library it uses must render on a server, so a component that cannot is a defect.
- A change to a service can take as long as the cache to appear.
