---
name: booking-cases
description: The cases any change to times, bookings, holds or drive time must get right in AmigoSmart, with the expected result. Use when writing criteria, planning, building or testing booking work.
---

# Booking cases

Use the ones a change can reach. Say which you left out and why. The rules are in `ARCHITECTURE.md`, "How a
time gets offered". Where a case has no rule yet, raise it as a question. Do not invent one.

| # | Case | Expected |
| --- | --- | --- |
| **Reach** | | |
| 1 | The gap fits the job but not the drive before it | not offered |
| 2 | The gap fits the job and the drive before, but not the drive after | not offered |
| 3 | The gap fits exactly | offered |
| 4 | First or last job of the day | can start at opening time and must end by closing; the drives from and to home are not counted |
| 5 | The map provider is slow, down or finds no route | uses the business's allowance, never zero; the request is marked "travel not checked" and the customer is told it is still to be checked |
| 6 | The address is not found, or matches several places | asks again; never guesses |
| **Time** | | |
| 7 | A job that ends after closing | not offered |
| 8 | A job across midnight | follows the business's hours, on the right day |
| 9 | The clock moves forward | the missing hour is never offered |
| 10 | The clock moves back | the repeated hour is two different moments |
| 11 | The customer's phone is in another zone | shows the business's time |
| **Two at once** | | |
| 12 | Two people request the same time together | one gets it; the other is told and sees fresh times |
| 13 | A time is taken while the customer fills in the form | refused on request; what they typed stays |
| 14 | The request is sent twice | one booking, one email |
| 15 | The professional confirms on two devices | one confirmation; the second sees it |
| **Holds** | | |
| 16 | No answer in 24 hours | expires, is offered again, the customer is told |
| 17 | The time starts in less than 24 hours | the hold ends at the start, not after |
| 18 | The professional confirms as it expires | one result, and both people see the same |
| 19 | One visitor asks for many times | stopped at the limit |
| **Change** | | |
| 20 | Job length or opening hours change | existing bookings keep theirs |
| 21 | A held or confirmed time is declined or canceled | offered again |
| **Privacy** | | |
| 22 | No time can be offered | the message names no place, distance or other booking |
| 23 | Another business's booking id | "not found" |
| **Service area** | | |
| 24 | Road distance exactly at the limit | inside |
| 25 | Just over the limit, but displayed as the same number | outside: compare first, then round |
| 26 | Near on the map, over the limit by road | outside; the message gives no distance |
| 27 | Road distance unknown, straight line over the limit | outside |
| 28 | Road distance unknown, straight line within the limit | can request, marked "distance not checked" |
