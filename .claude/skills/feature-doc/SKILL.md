---
name: feature-doc
description: The template and quality bar for an AmigoSmart feature doc in docs/features/. Use when defining a feature, its user stories, acceptance criteria or definition of done.
---

# Feature doc

One file, `docs/features/<task>.md`, that can be read in two minutes.

```markdown
# <Feature name>

Status: Draft | Confirmed on YYYY-MM-DD
Release: first | later

## Problem
Who has it, when, and what it costs them.

## Stories and criteria

### S1. As a <professional or customer>, I want <what>, so that <why>.
- **S1.1** Given <situation>, when <action>, then <what is seen>.
- **S1.2** <what happens when it goes wrong>

## Terms
| Spanish | English | Meaning |

## Data
Each personal field collected, and why the job needs it.

## Done when
- [ ] Every criterion passes in the running app, at phone width, in Spanish and English
- [ ] <anything else this feature needs>

## Out of scope

## Questions
| Question | Recommendation | Blocks |
```

## A good criterion

- Someone who did not write it can check it and answer yes or no.
- It says what a person sees, not how it is built.
- It has numbers where they matter: "within 24 hours", not "soon".

| Weak | Better |
| --- | --- |
| Booking is fast and easy | From the link, a customer requests a time in four steps or fewer |
| Handles errors | If the address is not found, the page asks for it again and keeps the rest |
| Only valid times | A time is not offered if the drive to the next job would make it late |

## Before you hand it over

- Every story has a criterion for failure, not only success.
- Anything about times or bookings was checked against the `booking-cases` skill.
- Nothing from "Later" in `docs/ROADMAP.md` crept in.
- Two criteria do not contradict each other.
- Each question is one only the person can answer, and has a recommendation.
