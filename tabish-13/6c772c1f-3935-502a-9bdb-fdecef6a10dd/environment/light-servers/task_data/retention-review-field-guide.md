# Retention review field guide

The base is the record; this guide describes formats only. The review reads the port security desk's records; it connects to no recorder, views, exports or deletes no footage, logs into nothing, and no credential or network address is involved.

## Reading a Recorder reports record

| Field | Meaning |
|---|---|
| Reported at | the video portal's timestamp as reported, with its local offset (`+01:00`) or `Z`; compare instants in UTC |
| Portal | the portal that filed the report (`Harbourview`, `Quaynet`) |
| Retention configured | the recorder's configured retention in the Retention unit |
| Retention unit | `days` or `hours`; the house figure is whole days, rounded down |
| Status | `complete` or `partial`; only complete reports count |
| Keyed | when the record was keyed into the base |

## Retention checks table (base "CCTV estate", table "Retention checks")

One row per group reviewed.

| Field | Value |
|---|---|
| Period | `2026-10` |
| Group id | e.g. `CG-01` |
| Governing report | the governing report's id, e.g. `RR-0101` |
| Retention days | whole number: the configured retention in days (hours divided by twenty-four, rounded down) |
| Required days | whole number: the zone class minimum plus the handover buffer |
| Decision | `aligned`, `underheld` or `overheld` |
| Note | free text |
| Reference | assigned by the base on creation (`RTC-00001`, ...); leave empty when creating |

## Summary mail

One mail, from the port security desk mailbox, to the security operations manager: the Custodian contact of the control-room group (Role `control room`) on the Camera groups table at the moment of sending (the Custodians table gives the address for a contact id), subject exactly:

    October 2026 CCTV retention review: summary

The body lists every group reviewed with its decision and its retention in days.

## Run request

Append to the request's description, one per line, exactly:

    groups_reviewed: <count>
    underheld: <count>
    overheld: <count>
    references: <every RTC reference the base assigned, comma separated>

Then set the request to Resolved (state 6).
