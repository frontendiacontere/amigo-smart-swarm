# 0002. Keep the steps in the URL and personal data out

Status: Accepted
Date: 2026-12-26

## Context

Customers go back, reload and switch apps in the middle of booking. If a step lives only in
memory, they start again. But a URL is stored in history, logs and chats, so it is the wrong
place for an address or a phone number.

## Decision

1. The business, the chosen service, the step and the language are in the URL. The browser's Back
   returns to the step before.
2. The address, name, phone, email and notes are never in the URL. They are kept in memory while
   the tab is open.
3. After a reload, the customer returns to the first step that is missing something, and the page
   says why.
4. A step opened too early leads to the first incomplete one.
5. Requesting a time ends the flow. Going back afterwards shows the request, not the form again.

## Consequences

- A reload loses what was typed. We accept that, rather than leave an address on a shared phone.
- Each step has to handle arriving without the data from the step before.
