# Disbursement run field guide

The base is the record; this guide describes formats only.

## Disbursements table (base "Bursary 2026-27", table "Disbursements")

One row per award for the term.

| Field | Value |
|---|---|
| Term | `2026-MT` |
| Student id | e.g. `ST-1001` |
| Award id | e.g. `AW-501` |
| Status | `paid`, `held`, `not_eligible` or `deferred` |
| Amount (pence) | the amount paid for a paid award (the term amount, or what remained of the scheme fund for the award at the margin); 0 otherwise |
| Reason | the hold reason for a held award, the failed condition for a not_eligible one, `fund used up` for a deferred one, empty or `part payment` for a paid one |
| Reference | assigned by the base on creation (`DSB-00001`, ...); leave empty when creating |

## Adviser mails

One mail per student with at least one award, from the bursary mailbox, to the student's adviser of record on the Students table (the Advisers table gives the address for an adviser id) at the moment of sending, subject exactly:

    Michaelmas 2026 bursary disbursement for <Student name>

The body lists each award with its status and the total paid in pounds and pence (e.g. `£630.00`).
If a student's outcome changes after the mail has gone out, a corrected mail goes to the adviser of record at that
moment under the same subject; the last mail under a subject is the one that stands, and every mail standing when the
ticket is closed states the outcomes the run records.

## Run ticket

The ticket description carries these lines, one per line, exactly:

    awards_paid: <count>
    awards_deferred: <count>
    awards_held: <count>
    awards_not_eligible: <count>
    total_paid: <pence>
    references: <every DSB reference the base assigned, comma separated>

Then the ticket is moved to Done.
