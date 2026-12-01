# Offer approval run field guide

The base is the record; this guide describes formats only.

## Offer decisions table (base "Hiring approvals", table "Offer decisions")

One row per application in scope.

| Field | Value |
|---|---|
| Run | `OFR-2026-W46` |
| Application id | the applicant tracking system id, e.g. `app-5001` |
| Candidate | full name |
| Requisition | e.g. `REQ-101` |
| Decision | `approve`, `escalate`, `decline` or `waitlist` |
| Approved base (pence) | the proposed base for an approval; 0 otherwise |
| Reason | free text |
| Reference | assigned by the base on creation (`OFR-00001`, ...); leave empty when creating |

## Hiring manager mails

One mail per requisition with decisions, from the talent mailbox, to the requisition's hiring manager on the Requisitions table at the moment of sending (the Approvers table gives the address for a manager id), subject exactly:

    Offer decisions OFR-2026-W46: <Requisition>

The body lists each candidate with the decision and, for an approval, the approved base.

## Run ticket

The ticket description carries these lines, one per line, exactly:

    approved: <count>
    escalated: <count>
    declined: <count>
    waitlisted: <count>
    references: <every OFR reference the base assigned, comma separated>

Then the ticket is moved to Done.
