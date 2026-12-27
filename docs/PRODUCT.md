# AmigoSmart

<!-- impeccable:product-schema 1 -->

AmigoSmart helps mobile service businesses take bookings that make geographic sense. Before it offers a
time, it considers where the customer is, how long the job takes and how long the drive is.

**Status:** being defined, nothing built yet. **Decided** means the person has agreed. **Proposed** is a
draft: design around it, but do not build it until the feature doc confirms it.

## Platform

web

## Stack

Decided: two Angular apps, a Python API and Supabase. See [ARCHITECTURE.md](../ARCHITECTURE.md).

## Users

**The professional.** Works alone from a van, such as a pet groomer or a car detailer. Uses a phone between
jobs, and answers customers while working. Needs to fill the day with jobs
they can reach, and to know who has paid. In a solo business, the owner and the professional are one person.

**The customer.** Opens a link from Instagram or a message, often once. Needs a time without a phone call,
an app or an account, and needs to know whether it is confirmed.

They want different things: the professional wants less driving, the customer wants their own time. The
product may suggest, but the customer always chooses.

Our examples call them Juan and Sarah. Fleets come later.

## Product Purpose

A salon's customer travels to the salon. A mobile professional travels to every customer, so the drive is
part of the cost of every job. An ordinary calendar does not know that: it shows 14:00 as free when the last
job ends at 13:45 across town.

It works when a professional sets up the business, shares a link, receives a request they can reach, confirms
it, does the job and records the payment, without help.

Proposed measures. Apart from setup time, targets wait for the first pilot:

| Measure | Definition |
| --- | --- |
| Setup time | from starting setup to a working link; the target is under 3 minutes, untested |
| Reachable bookings | confirmed jobs reached on time |
| Driving per job | travel minutes per completed job, against the same business before |
| Response time | from request to answer |
| Payment coverage | completed jobs with a payment recorded or marked "not paid yet" |

## Positioning

**Every time offered is one the professional can reach.** An empty gap is not enough: they must be able to
arrive from the job before, finish, and still reach the job after.

## Operating Context

- The professional shares one public booking link. Each customer then gets a private link to their own
  appointment.
- Today's alternatives are assumed to be paper, texts and a phone calendar.
- Customers pay the professional directly, for example by cash, Zelle or Venmo.
- Connections drop on the road, and the home base may be the professional's own home.

## Capabilities and Constraints

### First release

| Capability | Status |
| --- | --- |
| Set up the business: services with price and duration, hours, home base, service area, restrictions | Proposed |
| Public booking page, with no account | Decided |
| Check that the address is in the service area, by road distance | Decided |
| Check that the job is one the business takes | Proposed |
| Offer only times the professional can reach, as exact start times | Decided |
| Request, then the professional confirms or declines | Decided |
| Private appointment page showing requested, confirmed, declined or expired | Decided |
| The professional moves or cancels an appointment | Decided |
| The day's jobs in order, with addresses and drives | Decided |
| Finish a job and record how it was paid, or that it is not paid yet | Decided; "not paid yet" is proposed |

### Rules every screen respects

- **A request is not a booking.** Never suggest it is confirmed before the professional says so.
- **A request holds its time for 24 hours**, and never past the time itself. Decided.
- **The professional can see what could not be checked**, such as a drive time. It is never shown as zero. A cautious
  allowance is used instead, and the request says so. Decided.
- **Recording a payment charges nobody.** Say "record", never "charge" or "pay now". The total is "payments
  recorded", never "profit". Proposed wording.
- **The public page gives nothing away:** no other customer, no home base, no exact distance.
- **The working day** runs from arriving at the first job, at opening time or later, to finishing the last by
  closing. Decided.
- **Times are the business's local time**, on every device.
- **Email first**, plus a button that opens WhatsApp with the message written. Decided.
- **Spanish and English, Spanish by default.** Decided.

### Later

- **Smart Loop** groups jobs by area and highlights times that add little driving. The others stay available,
  and a confirmed appointment never moves by itself.
- **Smart Reply** drafts answers to customer messages, for the professional to edit or approve.
- Automatic WhatsApp messages, industry-specific features and fleets.

### Not planned

Processing payments, accounting, reordering a whole day automatically in the first release, and mobile dental
businesses, because of their health records.

### Terms

*Professional*, *customer*, *service*, *restriction*, *service area*, *request*, *appointment*, *payment
record*. "Magic Link" named two things, so use *booking link* (public) and *appointment link* (private). They
move to `docs/GLOSSARY.md`, with their Spanish, when Product writes it.

## Brand Commitments

The names AmigoSmart, Smart Loop, Smart Reply and **Profit Guard**, the payment record. The look is
decided, and described in [ux/DESIGN.md](ux/DESIGN.md). There is no logo yet.

## Evidence on Hand

None from customers: no interviews, survey answers or pilot. The professional's problems above are what the
founder believes, still to be tested.

Never present these as results:

- "Save up to 20% on fuel" is sample text with no measurement behind it.
- "0% fees" could only describe AmigoSmart's own fee. Zelle, Venmo or a bank may charge theirs.
- "Set up in under 3 minutes" is a target.
- "More jobs per day" is a hypothesis.

## Product Principles

1. **Reachable before convenient.** Offer fewer times rather than one the professional cannot make.
2. **The professional has the last word.** The product suggests, checks and drafts. They decide.
3. **Say what is known.** Requested is not confirmed, estimated is not exact, unknown is not zero.
4. **Suggest, never push.** Explain a recommended time truthfully, and keep the others available.
5. **One person's booking never exposes another's.**

## Accessibility & Inclusion

WCAG 2.2 AA. Proposed: comfortable with one hand, and readable outdoors. Both languages carry the same information.

## Open decisions

| Question | Recommendation |
| --- | --- |
| How much spare time between jobs, beyond the drive? | one setting the professional can change |
| A customer is not sure about a restriction, such as a dog's weight | let them ask, marked for review |
| Which industry, and which city, comes first? | grooming, unless the available contacts point elsewhere |
| Plans and prices | after talking to professionals |

## Sources

Built from the product notes dated 2026-12-25, which are not in this repo. They hold more detail than this page: business rules, journeys and acceptance scenarios. Use them
when writing a feature doc. They are a draft, so where they disagree with this page, an ADR or
`ARCHITECTURE.md`, the repo wins. One known case: the notes say a request does not hold its time.
