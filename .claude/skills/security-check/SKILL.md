---
name: security-check
description: How to check an AmigoSmart change against docs/SECURITY.md, with concrete tries and expected results. Use when testing or reviewing anything that touches data, sign-in, a public page, a message or an outside service.
---

# Security check

Only against a local app with invented data, or a test environment your brief names. Never production.
Report the requirement, what you tried, what happened and whether you saw it or read it.

Pick what the change can reach:

| Touches | Try | Expected |
| --- | --- | --- |
| Any endpoint | call it with no token, an expired one, and one with a changed character | 401 each time |
| Any record | as business A, use an id that belongs to B: read, change, delete, list, search | 404, and B's data unchanged |
| Any input | send an extra `business_id` | refused |
| A new endpoint | is it on the public list? should it be? | public only on purpose |
| A new table | read the migration: security on, a policy, its test | all three |
| Database access | which role is used; is the business set per transaction? | `amigo_api`, and yes |
| Text shown to someone | save `<img src=x onerror=alert(1)>` as a name, then open every screen and email that shows it | shown as text |
| Public booking page | read the raw responses, not only the page | no customer, booking, address or location |
| Times offered | ask for several nearby addresses | nothing explains where the professional is |
| Limits | go past the limit | 429, and the page explains |
| Private link | change a character; use it after it expires | not found |
| Errors | cause one | a code and a reference; no stack trace, query or typed value |
| Logs | search them for the name, phone, address, email and token you used | none |
| Email | read what was sent | no address or phone; the right language |
| Page headers | `curl -sI` each app | every header in `docs/SECURITY.md` |
| Content policy | the browser console while using the change | nothing blocked, and no new exception |
| Browser code | search the build for keys and server settings | none |
| A new package | who maintains it, known problems, does it run a script on install? | justified |

## Reporting

- **Blocks release:** someone can read or change what is not theirs, a secret is exposed, or personal data
  reaches a log or a stranger.
- **Fix before launch:** a missing limit, header or expiry.
- Never paste a token or personal data as proof. Say where it is.
- A row you could not try goes under "Not checked".
