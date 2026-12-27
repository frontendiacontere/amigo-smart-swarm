# Security

What AmigoSmart protects, from whom, and how. [ARCHITECTURE.md](../ARCHITECTURE.md) describes the
system this applies to.

**Nothing is built yet, so every control here is a requirement and none is in place.** When one
is, add it to [Status](#status) with the test or file that proves it. Never mark a control done
because it is written down.

## What we protect

| Data | Why it matters |
| --- | --- |
| Customer addresses | where someone lives, and when a visitor is expected |
| Customer names, phone numbers, messages | personal, and useful for spam and fraud |
| The professional's schedule and location | someone who works alone, and where they will be |
| Payment records | what a person earns, and from whom |
| Sign-in sessions and provider keys | access to all of the above, or to our bill |

## Who might attack, and how

| Threat | Main defense |
| --- | --- |
| A professional reads another's customers by changing an id | [Business checks](#keeping-businesses-apart), twice |
| A stranger works out where a professional is by trying many addresses | [Booking page limits](#the-public-booking-page) |
| Fake requests hold every time and empty the professional's day | rate limits, a bot check, a cap on held times |
| A bot runs up the map bill | rate limits, a daily spending cap, an alert |
| A customer types a script into a name or note | escaped output and a strict content policy |
| A stolen phone or session | short sessions, sign-out on all devices |
| A leaked key | keys only on the server, secret scanning, a way to rotate |
| A bad dependency | lockfiles, scanning, few dependencies |

## Signing in

- **Professionals** sign in through Supabase Auth. We never store or see a password.
- **Customers** have no account. They reach their own booking through a private link.
- **The API checks every token itself**: signature, issuer, audience and expiry. It never trusts
  a user or business id sent by the browser.
- **Every endpoint requires sign-in unless it is on a short public list.** A test compares the
  list with the API's routes, so a new endpoint cannot be public by accident.
- A route guard in the app is for convenience. It is not access control.

## Keeping businesses apart

Two independent checks, so one mistake does not expose data.

1. **In the API.** The business comes from the signed-in user, and every query is limited to it.
   A record of another business answers "not found", never "forbidden", so ids cannot be probed.
2. **In the database.** Row-level security is on for every table, and denies by default.

The second check is easy to lose without noticing:

- The API connects as its **own database role**, which does not own the tables and cannot bypass
  row-level security. Supabase's service key and `postgres` role do bypass it, so the API never
  uses them to serve a request.
- The API sets the current business inside each transaction. If it is not set, no row is visible.
- **Supabase's automatic data API is off**, because the browser's Supabase key is public.
- A test asks for each kind of record as the wrong business, through the API and directly in the
  database.

## The public booking page

Anyone with the link can open it, so treat every visitor as unknown.

- **Show only** the business name, its services and the times offered. Never another customer,
  an existing appointment, or the professional's address or location.
- **Times can reveal a location.** Someone who tries many addresses can learn where the
  professional is. Offer times in coarse steps, never explain a missing time with a place or a
  distance, and limit how many addresses one visitor can try. The same goes for an address outside the
  service area: say only that it is not served, because the exact limit would point to the home base.
- **Limit by visitor and by business**: address lookups, time searches and requests. Add a bot
  check that does not get in the way of a real customer.
- **A hold can be abused.** Cap how many times one visitor or email can hold, and how much of a
  day can be held at once. The professional can release a hold in one tap.
- **A customer's private link** holds a long random code. We store only its hash, it expires, and
  it opens one booking.
- Booking pages and private links are not indexed by search engines, and the link's code never
  reaches a log or another site.

## Personal data

- **Collect only what the job needs.** A field needs a reason in its feature doc.
- **Keep it out of logs, errors, analytics and addresses.** Logs carry ids, never a name, phone
  number, address, message or token.
- **Send outside services the least that works.** The map provider gets an address, not a name.
- **A professional can export their data. A customer can ask for theirs to be deleted.** Deletion
  covers backups when those expire.
- **Never use real data** in tests, seeds, screenshots or prompts to an agent.
- **Open:** how long to keep finished bookings, and which privacy laws apply where we launch. Get
  qualified advice before the first real customer.

## Payments

AmigoSmart records how a job was paid. It does not move money.

- Store the method, amount and date. Never a card number, a bank account or a payment login.
- Say so on screen: a record is not proof that a payment arrived.
- Taking payments later would change this document first.

## Email

- Send from our own domain, set up with SPF, DKIM and DMARC, so others cannot pose as us.
- **Send the least that works**: the business, service and time. Leave out the address and phone
  number, because an email is easy to forward. The private link shows the rest.
- What a customer or professional typed is escaped, and never used as a sender or a header.
- Limit how many emails one request can cause, and never send to an address again and again: our
  form must not become a way to spam someone.
- Local and test never send to a real person.

## WhatsApp and AI, later

- The WhatsApp button only opens a link. The professional sees the message and sends it, and the
  customer's number goes nowhere else.
- For automatic messages, everything below applies.
- Check the signature of every incoming message from a provider.
- Get consent before messaging a customer, and honor a request to stop.
- **A customer's text is data, never an instruction** to the model. The model gets no tools and no
  other customer's data.
- **Smart Reply only drafts.** Nothing is sent until the professional approves it.

## Browser protection

These headers are a floor. A change may tighten one; loosening one needs an ADR that names the
page, the reason and why nothing narrower works.

| Header | Value |
| --- | --- |
| `Strict-Transport-Security` | `max-age=31536000; includeSubDomains` |
| `X-Content-Type-Options` | `nosniff` |
| `Referrer-Policy` | `strict-origin-when-cross-origin`; `no-referrer` on private links |
| `Cross-Origin-Opener-Policy` | `same-origin` |
| `Cross-Origin-Resource-Policy` | `same-origin` for the apps |
| `Permissions-Policy` | everything off |
| `Content-Security-Policy` | below |

Starting content policy, for each app separately:

```text
default-src 'none';
script-src 'self' 'nonce-<per request>';
style-src 'self' 'nonce-<per request>';
img-src 'self' data:;
font-src 'self';
connect-src 'self' <the API> <Supabase sign-in, apps/pro only>;
form-action 'self';
base-uri 'none';
frame-ancestors 'none';
require-trusted-types-for 'script';
upgrade-insecure-requests
```

- **No `'unsafe-inline'` for scripts, from day one.** It is far harder to remove later.
- Every HTML response of both apps carries its own nonce, in the header and in the page. `apps/pro` is not
  served as plain static files: its container writes the nonce into `index.html` (ADR-0009). A cached page
  gets a new nonce each time it is sent.
- Fonts, icons and scripts ship with the app. Nothing loads from another site.
- **Sessions in the browser.** Supabase's client keeps the session in browser storage, where a
  script injection could read it. The strict policy, short tokens and rotation reduce that risk.
  Accept it or move to secure cookies in the sign-in ADR.

## The API

- Validate every input, and refuse fields that are not expected.
- Allow cross-origin calls only from our two apps, by exact address.
- Use query parameters, never SQL built from text.
- Return a plain error with a reference id. Never a stack trace, a query or whether an account
  exists.
- Limit request size and time, and set a timeout on every outside call.
- The interactive API docs are off in production.

## Secrets and the supply chain

- No secret in the repo, an image or browser code. Each environment has its own, in the host's
  secret store. `.env` stays on your machine; `.env.example` lists names only.
- Secret scanning and push protection are on where the GitHub plan offers them, and CI scans too.
- A leaked key is replaced first and investigated second.
- Lockfiles are committed, and CI installs exactly what they say.
- CI fails on a known serious vulnerability that has a fix. An exception names the reason and an
  end date.
- CI actions are pinned to a commit, with the least access that works. Containers do not run as
  root.
- Agents follow the same rules. The guard in `.claude/hooks/` is a backstop, not a sandbox.

## Watching and responding

- **Record** sign-ins, exports, deletions and changes to a business, with who and when.
- **Alert** on spending, a jump in refused requests, and errors.
- **Back up daily.** Practice a restore before launch: an untested backup is a guess.
- **If something goes wrong:** stop the leak, replace the keys, keep the logs, work out who was
  affected, tell them, then write down what changes. The project owner decides and communicates.
- **To report a problem**, contact the project owner privately, not in a public issue. A contact
  address is needed before launch.

## Before launch

- [ ] Every row in [Status](#status) has its evidence
- [ ] The wrong-business test covers every endpoint and every table
- [ ] The headers are checked on the live address of both apps
- [ ] Rate limits and the map spending cap were tested by exceeding them
- [ ] A backup was restored
- [ ] Every key was replaced once, to prove it can be
- [ ] Privacy notice and terms are published, after qualified advice
- [ ] Someone who did not build it has reviewed it

## Accepted risks

Record a risk here when we choose to live with it: what it is, why, who accepted it and when to
look again. None accepted yet.

## Status

| Control | Status | Evidence |
| --- | --- | --- |
| Token checks and the public endpoint list | not started | |
| Business checks in the API | not started | |
| Row-level security and the API's own role | not started | |
| Supabase data API turned off | not started | |
| Booking page limits and bot check | not started | |
| Private links hashed and expiring | not started | |
| Email domain set up, sending limits | not started | |
| No personal data in logs | not started | |
| Headers and content policy, both apps | not started | |
| Secret and dependency scanning | not started | |
| Backups and a practiced restore | not started | |
| Alerts, with a map spending cap | not started | |
