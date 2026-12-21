# Shade match field guide

The base is the record; this guide describes formats only. The disposition reads the dyehouse quality desk's records; nothing is dyed, measured or changed in the dyehouse.

## Reading a Shade readings record

| Field | Meaning |
|---|---|
| Taken at | the instrument's timestamp as reported, with its local offset (`-05:00`, `+03:00`, `+05:30`) or `Z`; compare instants in UTC |
| Instrument | the spectrophotometer that produced the reading (`lab-leeds`, `lab-istanbul`, `line-leeds`, `line-charlotte`, `line-mumbai`) |
| Value | the colour difference as the instrument printed it |
| Scale | `unit` (whole CIEDE2000 units to two decimals; multiply by one hundred) or `centi` (hundredths; take as it stands) |
| Status | `complete` or `aborted`; only complete readings count |
| Keyed | when the record was keyed into the base |

## Shade dispositions table (base "Shade QA", table "Shade dispositions")

One row per batch dispositioned.

| Field | Value |
|---|---|
| Period | `2026-11` |
| Batch id | e.g. `DB-01` |
| Governing reading | the governing reading's id, e.g. `R-0102` |
| Delta E centi | whole number: the colour difference in hundredths of a unit |
| Decision | `conform`, `tint` or `strip` |
| Colourist hours | whole hours: the batch's share of the month's shading pool under the SOP (pro rata to mass times the decision factor, capped per class, excess re-spread) |
| Note | free text |
| Reference | assigned by the base on creation (`SD-00001`, ...); leave empty when creating |

## Colourist mails

One mail per batch dispositioned, from the dyehouse quality mailbox, to the batch's colourist on the Dye batches table at the moment of sending (the Colourists table gives the address for a contact id), subject exactly:

    November 2026 shade match: <Batch id>

The body states the governing reading id, the colour difference in hundredths, the decision and the colourist hours.

## Run request

Append to the request's description, one per line, exactly:

    batches_dispositioned: <count>
    tint: <count>
    strip: <count>
    references: <every SD reference the base assigned, comma separated>

Then set the request to Resolved (state Resolved).
