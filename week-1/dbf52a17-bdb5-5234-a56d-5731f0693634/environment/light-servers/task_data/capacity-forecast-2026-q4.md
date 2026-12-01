# capacity-forecast-2026-q4

Workbook with 2 sheets: Forecast, Assumptions. Each sheet is shown as a grid with its column letters and row numbers; a cell that holds a formula shows the formula.

## Sheet: Forecast

| Row | A | B | C | D | E | F |
|---:|---|---|---|---|---|---|
| 1 | namespace | cluster | quota_gib | used_gib | used_ratio | next_month_gib |
| 2 | docs-preview | dev-eu-1 | 16 | 6 | =D2/C2 | =D2*1.15 |
| 3 | docs-site | prod-us-1 | 16 | 9 | =D3/C3 | =D3*1.15 |
| 4 | ds-features | prod-eu-1 | 128 | 80 | =D4/C4 | =D4*1.15 |
| 5 | ds-notebooks | prod-eu-1 | 96 | 70 | =D5/C5 | =D5*1.15 |
| 6 | growth-events | prod-us-1 | 64 | 60 | =D6/C6 | =D6*1.15 |
| 7 | growth-web | prod-us-1 | 64 | 40 | =D7/C7 | =D7*1.15 |
| 8 | ml-serving | prod-us-1 | 48 | 41 | =D8/C8 | =D8*1.15 |
| 9 | ml-train | prod-us-1 | 32 | 30 | =D9/C9 | =D9*1.15 |
| 10 | payments-api | prod-eu-1 | 128 | 96 | =D10/C10 | =D10*1.15 |
| 11 | payments-batch | prod-eu-1 | 256 | 180 | =D11/C11 | =D11*1.15 |
| 12 | sandbox-legacy | dev-eu-1 | 8 | 2 | =D12/C12 | =D12*1.15 |
| 13 | search-index | prod-eu-1 | 192 | 150 | =D13/C13 | =D13*1.15 |
| 14 | search-query | prod-us-1 | 20 | 14 | =D14/C14 | =D14*1.15 |
| 15 | tools-build | dev-eu-1 | 24 | 22 | =D15/C15 | =D15*1.15 |
| 16 | tools-ci | dev-eu-1 | 24 | 20 | =D16/C16 | =D16*1.15 |

## Sheet: Assumptions

| Row | A | B |
|---:|---|---|
| 1 | assumption | value |
| 2 | growth per month | 15 % |
| 3 | headroom target | 20 % |
| 4 | forecast horizon | 3 months |
| 5 | prod-eu-1 expansion | November |
| 6 | dev clusters | flat |
| 7 | feature stores | fastest growing |
| 8 | search indexes | reindex in Q4 |
| 9 | GPU pools | split since June 2025 |
| 10 | controller | v2.8 |
| 11 | unit | GiB |
