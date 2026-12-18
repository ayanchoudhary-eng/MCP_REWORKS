# Cure profile review field guide

The base is the record; this guide describes formats only. The review reads the cure laboratory desk's records; nothing is cured, scanned or changed in the laboratory.

## Reading a DSC scans record

| Field | Meaning |
|---|---|
| Run at | the instrument's timestamp as reported, with its local offset (`-05:00`, `+02:00`, `+05:30`) or `Z`; compare instants in UTC |
| Instrument | the DSC that produced the scan (`dsc-central-1`, `dsc-central-2`, `dsc-reference`, `dsc-rotterdam`, `dsc-houston`, `dsc-pune`) |
| Tg value | the midpoint glass transition as the instrument printed it |
| Tg scale | `C` (degrees Celsius; take as it stands) or `K` (kelvin; subtract 273.15 first) |
| Status | `valid` or `aborted`; only valid scans count |
| Keyed | when the record was keyed into the base |

## Cure verdicts table (base "Cure QA", table "Cure verdicts")

One row per lot reviewed.

| Field | Value |
|---|---|
| Period | `2026-10` |
| Lot id | e.g. `CL-01` |
| Governing scan | the governing scan's id, e.g. `S-0101` |
| Tg tenths | whole number: the glass transition in tenths of a degree Celsius, half up |
| Floor margin tenths | whole number, signed: Tg tenths less the acceptance floor (target less the house allowance); negative below the floor |
| Decision | `sound`, `post-cure` or `scrap` |
| Note | free text |
| Reference | assigned by the base on creation (`CV-00001`, ...); leave empty when creating |

## Manager summary mail

One mail for the whole review, from the cure laboratory mailbox, to the cure laboratory manager of record on the Laboratory roles table at the moment of sending (the Formulators table gives the address for a contact id), subject exactly:

    October 2026 cure profile review: summary

The body lists every lot reviewed with its decision and its floor margin in tenths (the number of tenths above or below the acceptance floor).

## Run request

Append to the request's description, one per line, exactly:

    lots_reviewed: <count>
    post_cure: <count>
    scrap: <count>
    references: <every CV reference the base assigned, comma separated>

Then set the request to Resolved (state Resolved).
