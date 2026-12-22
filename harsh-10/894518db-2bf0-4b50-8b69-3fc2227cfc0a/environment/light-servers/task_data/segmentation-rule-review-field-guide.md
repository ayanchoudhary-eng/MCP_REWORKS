# Segmentation rule review field guide

The base is the record; this guide describes formats only. The review reads the network security desk's records; it changes no rule, firewall or device, logs into nothing, and no address, rule text or credential is involved.

## Reading a Rule captures record

| Field | Meaning |
|---|---|
| Captured at | the capturing console's timestamp as reported, with its local offset (`+01:00`, `-04:00`) or `Z`; compare instants in UTC |
| Source | the console that produced the capture (`fw-core`, `msp-console`, `fw-legacy`) |
| Rule count | the rules in the zone's policy at the capture |
| Open rules | the any-to-any rules among them |
| Status | `complete` or `partial`; only complete captures count |
| Keyed | when the record was keyed into the base |

## Zone reviews table (base "Network segmentation", table "Zone reviews")

One row per zone reviewed.

| Field | Value |
|---|---|
| Period | `2026-10` |
| Zone id | e.g. `Z-01` |
| Governing capture | the governing capture's id, e.g. `RC-0101` |
| Rule count | whole number: the governing capture's rule count |
| Drift pct | whole number: rule count less baseline over baseline in percent, half up (negative when below the baseline) |
| Open rules | whole number: the governing capture's open rules |
| Decision | `aligned`, `prune` or `lockdown` |
| Review hours | whole hours: the zone's share of the quarter's rule-review pool under the standard (pro rata to rule count times the decision factor, capped per class, excess re-spread) |
| Note | free text |
| Reference | assigned by the base on creation (`ZR-00001`, ...); leave empty when creating |

## Summary mail

One mail, from the network security mailbox, to the estate owner on the Zones table (the estate row `Z-00`) at the moment of sending (the Zone owners table gives the address for a contact id), subject exactly:

    October 2026 segmentation rule review: summary

The body lists every zone reviewed with its decision, governing capture id, rule count, drift in percent, open rules and review hours.

## Run request

Append to the request's description, one per line, exactly:

    zones_reviewed: <count>
    prune: <count>
    lockdown: <count>
    references: <every ZR reference the base assigned, comma separated>

Then set the request to Resolved (state Resolved).
