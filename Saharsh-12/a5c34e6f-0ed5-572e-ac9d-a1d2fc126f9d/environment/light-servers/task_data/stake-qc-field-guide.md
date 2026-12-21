# Stake QC field guide

The base is the record; this guide describes formats only. The QC reads the glaciology data desk's records; it visits, moves or re-reads no stake.

## Reading a Surveys record

| Field | Meaning |
|---|---|
| Surveyed at | the camp logger's timestamp as reported, with its local offset (`+02:00`, `-02:00`) or `Z`; compare instants in UTC |
| Camp | the camp or hut whose logger produced the record |
| Surface lowering | the change in exposed stake length since the spring visit, in the Lowering unit |
| Lowering unit | `m` or `cm`; the house figure is centimetres |
| Density kg/m3 | the surface density applied to the lowering |
| Status | `complete` or `partial`; only complete surveys count |
| Keyed | when the record was keyed into the base |

## Stake results table (base "Stake network", table "Stake results")

One row per stake reviewed.

| Field | Value |
|---|---|
| Period | `2026-11` |
| Stake id | e.g. `MB-01` |
| Governing survey | the governing survey's id, e.g. `SV-0101` |
| Ablation cm we | whole number: lowering in centimetres times density over one thousand, half up |
| Deviation cm | whole number: the absolute difference between the ablation and the band's expected ablation |
| Decision | `retained`, `provisional` or `struck` |
| Reanalysis hours | whole hours: the stake's share of the season's reanalysis pool under the policy (pro rata to deviation times the decision factor, capped per band, excess re-spread) |
| Note | free text |
| Reference | assigned by the base on creation (`SQC-00001`, ...); leave empty when creating |

## Season summary

One mail, from the glaciology data desk mailbox, to the network coordinator: the Observer contact of the index stake (Role `index`) on the Stakes table at the moment of sending (the Field team table gives the address for a contact id), subject exactly:

    Balance year 2025/26 stake QC: season summary

The body lists every stake reviewed with its decision, its ablation in centimetres water equivalent and its reanalysis hours.

## Run request

Append to the request's description, one per line, exactly:

    stakes_reviewed: <count>
    provisional: <count>
    struck: <count>
    references: <every SQC reference the base assigned, comma separated>

Then set the request to Resolved (state 6).
