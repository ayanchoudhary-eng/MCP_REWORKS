# Gauge datum reconciliation field guide

The base is the record; this guide describes formats only. The reconciliation reads the tidal datum desk's records; it touches no gauge, level or benchmark.

## Reading a Levelling ties record

| Field | Meaning |
|---|---|
| Levelled at | the level's or logger's timestamp as reported, with its local offset (`+01:00`) or `Z`; compare instants in UTC |
| Benchmark | the benchmark the gauge zero was tied to (`BM-SEV-01`, ...); its height above ODN is on the Benchmarks table |
| Height difference | the gauge zero below the benchmark, in the Unit |
| Unit | `mm` or `cm` (ten millimetres to the unit) |
| Closure mm | the levelling loop closure |
| Status | `accepted` or `rejected`; only accepted ties count |
| Keyed | when the record was keyed into the base |

## Datum records table (base "Gauge datum", table "Datum records")

One row per gauge reconciled.

| Field | Value |
|---|---|
| Period | `2026-10` |
| Gauge id | e.g. `TG-01` |
| Governing tie | the governing tie's id, e.g. `LT-0101` |
| Zero offset mm | whole number: the gauge zero above the laboratory chart datum (benchmark height ODN plus LCD below ODN less the height difference) |
| Drift mm | whole number, sign kept: the zero offset less the gauge's Registered zero |
| Decision | `stable`, `shifted` or `resurvey` |
| Note | free text |
| Reference | assigned by the base on creation (`DTR-00001`, ...); leave empty when creating |

## Controller summary

One mail, from the tidal datum mailbox, to the laboratory datum controller of record (the Surveyor contact of the Network row on the Tide gauges table at the moment of sending; the Surveyors table gives the address), subject exactly:

    October 2026 gauge datum reconciliation: summary

The body lists every gauge reconciled with its decision and its drift in millimetres. Individual surveyors are not mailed.

## Run request

Append to the request's description, one per line, exactly:

    gauges_reconciled: <count>
    resurvey: <count>
    shifted: <count>
    references: <every DTR reference the base assigned, comma separated>

Then set the request to Resolved.
