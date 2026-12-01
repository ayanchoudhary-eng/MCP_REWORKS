# quota-request-tracker-2026-10

Workbook with 2 sheets: Requests, Caps. Each sheet is shown as a grid with its column letters and row numbers; a cell that holds a formula shows the formula.

## Sheet: Requests

| Row | A | B | C | D | E | F |
|---:|---|---|---|---|---|---|
| 1 | key | namespace | requested | submitted | status | caps_used |
| 2 | CAP-301 | payments-api | 200GB | 2026-10-02 | =IF(C2="","","check") | v2 caps |
| 3 | CAP-302 | search-index | 300GB | 2026-10-05 | =IF(C3="","","check") | v2 caps |
| 4 | CAP-303 | growth-web | 120G | 2026-10-08 | =IF(C4="","","check") | v2 caps |
| 5 | CAP-304 | ds-notebooks | 64GB | 2026-10-10 | =IF(C5="","","check") | v2 caps |
| 6 | CAP-305 | sandbox-legacy | 16Gi | 2026-10-12 | =IF(C6="","","check") | v2 caps |
| 7 | CAP-306 | tools-ci | 40GB | 2026-10-15 | =IF(C7="","","check") | v2 caps |
| 8 | CAP-307 | docs-site | 36Gi | 2026-10-15 | =IF(C8="","","check") | v2 caps |
| 9 | CAP-308 | ml-train | 56GB | 2026-10-16 | =IF(C9="","","check") | v2 caps |
| 10 | CAP-309 | payments-batch | 512Gi | 2026-10-17 | =IF(C10="","","check") | v2 caps |
| 11 | CAP-310 | search-query | 100GB | 2026-10-18 | =IF(C11="","","check") | v2 caps |
| 12 | CAP-311 | growth-events | 150GB | 2026-10-20 | =IF(C12="","","check") | v2 caps |
| 13 | CAP-312 | ds-features | 96Gi | 2026-10-19 | =IF(C13="","","check") | v2 caps |
| 14 | CAP-313 | tools-build | 80GB | 2026-10-21 | =IF(C14="","","check") | v2 caps |
| 15 | CAP-314 | docs-preview | 60G | 2026-10-22 | =IF(C15="","","check") | v2 caps |
| 16 | CAP-315 | payments-api | 320GB | 2026-10-23 | =IF(C16="","","check") | v2 caps |

## Sheet: Caps

| Row | A | B |
|---:|---|---|
| 1 | tier | cap |
| 2 | A | 256Gi |
| 3 | B | 128Gi |
| 4 | C | 32Gi |
| 5 | note | v2 caps, not updated |
| 6 | spare-1 |  |
| 7 | spare-2 |  |
| 8 | spare-3 |  |
| 9 | spare-4 |  |
| 10 | spare-5 |  |
| 11 | spare-6 |  |
