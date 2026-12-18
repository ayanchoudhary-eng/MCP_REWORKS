# INSP-3307 inspection batch: field guide

Formats only. The Inspection Scheduling policy in force on the inspections wiki gives the rules; the Permits,
Inspection requests and Inspection results tables, the Inspector roster, the HR employee records and the
contractor register are the records.

## Schedule log (base "Fenwick inspections desk", table "Schedule log")

One row per request in the batch (Status Requested, requested date Monday 2 to Friday 6 November 2026); no row
for any other request. Correct a row in place; never delete one.

| Field | Value |
|---|---|
| Request id | e.g. `IR-5501` |
| Permit no | exactly as on the Permits table, e.g. `BLD-26-0412` |
| Inspection type | `Structural`, `Electrical`, `Plumbing` or `Final` |
| Date | the requested date, `YYYY-MM-DD` |
| Window | `AM` or `PM`, as requested |
| Inspector | HR employee id of the assigned inspector for a Scheduled inspection, e.g. `emp-4401`; blank otherwise |
| Outcome | exactly one of `Scheduled`, `Held - prerequisite`, `Refused - permit` (refused on the permit or on its contractor's licence) |
| Note | free text: the reason for a Held or Refused outcome, and any correction |

## Calendar bookings

One event per Scheduled inspection on the assigned inspector's own calendar (the Calendar column of the roster),
covering the whole window: AM 08:00 to 12:00, PM 13:00 to 17:00, county time. Daylight saving time ends on
Sunday 1 November, so the week is on Central Standard Time: write times with the `-06:00` offset, e.g.
`2026-11-02T08:00:00-06:00`.

Summary exactly:

    INSP-3307 <Request id> <Permit no> <Inspection type>

and a description giving the site address and naming the inspector by HR employee id (e.g. `inspector emp-4401`).
An inspection that stops being Scheduled loses its booking (delete the event).

## Notices

From the inspections mailbox, one per request, to the contact of record the policy names, subject exactly:

    INSP-3307 inspection notice: <Request id>

The body gives the permit number, the site address, the inspection type and the outcome in one of the words
Scheduled, Held or Refused. A Scheduled notice also states the date, the window with its times and the
inspector's full name; a Held or Refused notice states the reason. A corrected notice goes under the same
subject.

## Batch ticket

Add a comment to ticket 3307 with these lines, one per line, exactly:

    scheduled: <number of requests with Outcome Scheduled>
    held: <request ids with Outcome Held - prerequisite, comma separated, or none>
    refused: <request ids with Outcome Refused - permit, comma separated, or none>
    inspectors: <HR employee ids of the inspectors on the Scheduled rows, comma separated>

Then set the ticket to Solved.
