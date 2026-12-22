# reconciliation-worksheet-template

Workbook with 2 sheets: Worksheet, Help. Each sheet is shown as a grid with its column letters and row numbers; a cell that holds a formula shows the formula.

## Sheet: Worksheet

| Row | A | B | C | D | E | F |
|---:|---|---|---|---|---|---|
| 1 | host | instance_id | hostname | owner | env | state |
| 2 | example-01 | i-0example000001 |  |  |  | =IF(C2="","open","done") |
| 3 | example-02 | i-0example000002 |  |  |  | =IF(C3="","open","done") |
| 4 | example-03 | i-0example000003 |  |  |  | =IF(C4="","open","done") |
| 5 | example-04 | i-0example000004 |  |  |  | =IF(C5="","open","done") |
| 6 | example-05 | i-0example000005 |  |  |  | =IF(C6="","open","done") |
| 7 | example-06 | i-0example000006 |  |  |  | =IF(C7="","open","done") |
| 8 | example-07 | i-0example000007 |  |  |  | =IF(C8="","open","done") |
| 9 | example-08 | i-0example000008 |  |  |  | =IF(C9="","open","done") |
| 10 | example-09 | i-0example000009 |  |  |  | =IF(C10="","open","done") |
| 11 | example-10 | i-0example000010 |  |  |  | =IF(C11="","open","done") |
| 12 | example-11 | i-0example000011 |  |  |  | =IF(C12="","open","done") |
| 13 | example-12 | i-0example000012 |  |  |  | =IF(C13="","open","done") |
| 14 | example-13 | i-0example000013 |  |  |  | =IF(C14="","open","done") |
| 15 | example-14 | i-0example000014 |  |  |  | =IF(C15="","open","done") |
| 16 | example-15 | i-0example000015 |  |  |  | =IF(C16="","open","done") |
| 17 | example-16 | i-0example000016 |  |  |  | =IF(C17="","open","done") |
| 18 | example-17 | i-0example000017 |  |  |  | =IF(C18="","open","done") |
| 19 | example-18 | i-0example000018 |  |  |  | =IF(C19="","open","done") |
| 20 | example-19 | i-0example000019 |  |  |  | =IF(C20="","open","done") |
| 21 | example-20 | i-0example000020 |  |  |  | =IF(C21="","open","done") |

## Sheet: Help

| Row | A | B |
|---:|---|---|
| 1 | column | meaning |
| 2 | host | name as the cloud reports it |
| 3 | instance_id | the key |
| 4 | hostname | host key per the standard |
| 5 | owner | team alias |
| 6 | env | prod, staging or dev |
| 7 | state | worked by the formula |
