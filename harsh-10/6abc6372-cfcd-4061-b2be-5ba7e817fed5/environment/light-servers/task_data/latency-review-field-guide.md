# Bid latency budget review field guide

The base is the record; this guide describes formats only. The review reads the serving performance desk's records; it retrains, redeploys, re-routes or changes no model.

## Reading a Latency samples record

| Field | Meaning |
|---|---|
| Window end at | the edge's timestamp as stamped, with its local offset (`-04:00`, `+02:00`) or `Z`; compare instants in UTC |
| Edge | the sampling edge (`core`, `ash`, `fra`) |
| P99 latency, Latency unit | the p99 latency as the edge logged it, in `ms` or `s` |
| Requests sampled | the sample size in thousands of requests |
| Status | `complete` or `truncated`; only complete samples count |
| Keyed | when the record was keyed into the base |

## Latency rulings table (base "Bid latency budget review", table "Latency rulings")

One row per model reviewed.

| Field | Value |
|---|---|
| Period | `2026-10` |
| Model id | e.g. `BM-01` |
| Governing sample | the governing sample's id, e.g. `LS-0101` |
| P99 ms | whole number: the p99 latency in milliseconds, half up |
| Decision | `serve`, `throttle` or `demote` |
| Profiling hours | whole hours: the model's share of the cycle's profiling-hour pool under the policy (pro rata to daily requests times the ruling factor, capped per tier, excess re-spread) |
| Note | free text |
| Reference | assigned by the base on creation (`LBR-00001`, ...); leave empty when creating |

## Cycle summary

One mail for the cycle, from the serving performance mailbox, to the serving programme lead of record: the Owner contact of the programme row (`BM-00`) on the Bid models table at the moment of sending (the Serving contacts table gives the address for a contact id), subject exactly:

    October 2026 bid latency budget review: programme summary

The body lists every model reviewed with its ruling, its p99 in milliseconds and its profiling hours.

## Run request

Append to the request's description, one per line, exactly:

    models_reviewed: <count>
    serve: <count>
    throttle: <count>
    demote: <count>
    profiling_hours_allocated: <hours>
    references: <every LBR reference the base assigned, comma separated>

Then set the request to Resolved.
