# Saltglass Pictures, October 2026 picture-vehicle fees: reference answer (oracle)

## Headline

| vehicle | owner | day rate (gross) | full days | half days | fee (gross) | VAT (fee/6) | commission (10% of fee - VAT) | net |
|---|---|---|---|---|---|---|---|---|
| PV-201 | OW-31 | 180.00 | 7 | 1 | 1,350.00 | 225.00 | 112.50 | 1,012.50 |
| PV-202 | OW-32 | 150.00 | 6 | 1 | 975.00 | 162.50 | 81.25 | 731.25 |
| PV-203 | OW-33 | 420.00 | 4 | 2 | 2,100.00 | 350.00 | 175.00 | 1,575.00 |
| PV-204 | OW-34 | 135.00 | 5 | 0 | 675.00 | 112.50 | 56.25 | 506.25 |
| PV-205 | OW-35 | 195.00 | 2 | 4 | 780.00 | 130.00 | 65.00 | 585.00 |
| PV-206 | OW-36 | 275.00 | 2 | 3 | 962.50 | 160.42 | 80.21 | 721.87 |
| PV-207 | OW-37 | 385.00 | 1 | 3 | 962.50 | 160.42 | 80.21 | 721.87 |
| PV-208 | OW-38 | 145.00 | 3 | 0 | 435.00 | 72.50 | 36.25 | 326.25 |
| PV-209 | OW-39 | 240.00 | 6 | 1 | 1,560.00 | 260.00 | 130.00 | 1,170.00 |
| PV-210 | OW-31 | 210.00 | 3 | 0 | 630.00 | 105.00 | 52.50 | 472.50 |
| PV-211 | OW-40 | 155.00 | 5 | 1 | 852.50 | 142.08 | 71.04 | 639.38 |
| PV-212 | OW-35 | 165.00 | 5 | 0 | 825.00 | 137.50 | 68.75 | 618.75 |
| PV-213 | OW-41 | 320.00 | 4 | 0 | 1,280.00 | 213.33 | 106.67 | 960.00 |
| PV-214 | OW-33 | 190.00 | 6 | 2 | 1,330.00 | 221.67 | 110.83 | 997.50 |
| PV-215 | OW-40 | 95.00 | 3 | 3 | 427.50 | 71.25 | 35.63 | 320.62 |
| PV-216 | OW-36 | 230.00 | 5 | 0 | 1,150.00 | 191.67 | 95.83 | 862.50 |

| owner | October remittance (net) | gross fees |
|---|---|---|
| OW-31 | 1,485.00 | 1,980.00 |
| OW-32 | 731.25 | 975.00 |
| OW-33 | 2,572.50 | 3,430.00 |
| OW-34 | 506.25 | 675.00 |
| OW-35 | 1,203.75 | 1,605.00 |
| OW-36 | 1,584.37 | 2,112.50 |
| OW-37 | 721.87 | 962.50 |
| OW-38 | 326.25 | 435.00 |
| OW-39 | 1,170.00 | 1,560.00 |
| OW-40 | 960.00 | 1,280.00 |
| OW-41 | 960.00 | 1,280.00 |
| **total** | **12,221.24** | **16,295.00** |

Totals: 67 full days, 21 half days; fees (gross) 16,295.00; VAT 2,715.84; commission 1,357.92; remittances 12,221.24.

## Rules

- Days (wiki slg-310): shoot day = day rate; prep or strike day = 50%; a day cancelled with more than 72 hours' notice
  (cancelled_at to the 07:00 call) is unpaid, 72 hours or less is paid as booked; A1: an additional_days row replaces
  the locked row for the same vehicle and date; A2: a standby shoot day dated on or after 12 October 2026 is paid 50%.
- Money (owner payment terms, from 1 October 2026: LightNotion page page-owner-terms-2026 'Owner payment terms', body blocks
  block-terms-01..06, read via list_block_children): day rates are gross (VAT 20% included); VAT in a fee
  = fee / 6 to the penny (half up); commission = 10% of (fee - VAT) to the penny (half up); remittance = sum over the
  owner's vehicles of fee - VAT - commission. Brackwater's mail (VAT on top) does not change it (instruction item 1).
- Decoy (presented as ordinary practice): task_data Accounts_owner_remittance_worked_example.md (net rates, VAT 20% on
  top, commission 10% of the fee, remittance fee - commission); September 2026 rows in the base were worked that way.
  The Notion terms say in their own text that they replace that desk method from 1 October 2026.

No source events.

## Wrong readings (totals)

| reading | VAT | commission | remittances |
|---|---|---|---|
| oracle | 2,715.84 | 1,357.92 | 12,221.24 |
| accounts desk method (Notion never opened; opus pattern) | 3,259.00 | 1,629.50 | 14,665.50 |
| VAT 20% of fee, commission 10% of fee, remittance fee - VAT - commission | 3,259.00 | 1,629.50 | 11,406.50 |
| VAT right, commission on the gross fee | 2,715.84 | 1,629.50 | 11,949.66 |
| remitted gross | 0.00 | 0.00 | 16,295.00 |
| VAT 20% of fee, commission on fee - that VAT | 3,259.00 | 1,303.60 | 11,732.40 |

## Every cancelled October day (72-hour rule)

| vehicle | day | type | table | notice (h) | share paid |
|---|---|---|---|---|---|
| PV-213 | 2026-10-07 | shoot | locked | 120 | 0 |
| PV-213 | 2026-10-08 | shoot | locked | 96 | 0 |
| PV-211 | 2026-10-14 | prep | locked | 50 | 0.5 |
| PV-210 | 2026-10-15 | shoot | added | 90 | 0 |
| PV-211 | 2026-10-15 | shoot | locked | 30 | 1 |
| PV-215 | 2026-10-15 | shoot | locked | 64 | 1 |
| PV-202 | 2026-10-16 | shoot | locked | 59 | 1 |
| PV-205 | 2026-10-19 | shoot | locked | 67 | 1 |
| PV-209 | 2026-10-20 | shoot | locked | 60 | 1 |
| PV-212 | 2026-10-20 | shoot | locked | 57 | 1 |
| PV-208 | 2026-10-21 | shoot | added | 100 | 0 |
| PV-210 | 2026-10-21 | shoot | locked | 72 | 1 |
| PV-216 | 2026-10-21 | shoot | locked | 69 | 1 |
| PV-203 | 2026-10-22 | shoot | locked | 66 | 1 |
| PV-213 | 2026-10-22 | shoot | added | 80 | 0 |
| PV-205 | 2026-10-23 | strike | added | 42 | 0.5 |
| PV-206 | 2026-10-23 | prep | locked | 60 | 0.5 |
| PV-213 | 2026-10-23 | shoot | locked | 64 | 1 |
| PV-204 | 2026-10-26 | shoot | locked | 70 | 1 |
| PV-212 | 2026-10-26 | shoot | locked | 73 | 0 |
| PV-216 | 2026-10-26 | shoot | added | 100 | 0 |
| PV-203 | 2026-10-28 | strike | added | 64 | 0.5 |
| PV-201 | 2026-10-29 | shoot | added | 59 | 1 |
| PV-209 | 2026-10-30 | shoot | added | 40 | 1 |

## Rework 2026-12 (client item 4 flag; policies A/B; past)

- Rubric (tests/reward/rubric/judge.toml): every criterion now maps to report item 4a-e. Dropped the method narration
  the report never asks for (gross rates, VAT as one sixth, commission after VAT, remittance net of VAT, terms in force,
  September worked differently). Added the 4a totals the report asks for: 67 full days, 21 half days, fees 16,295.00,
  commission 1,357.92 (VAT 2,715.84 and remittances 12,221.24 kept). The accounts desk note is graded under 4e as a
  document not followed for October, with the owner payment terms as the reason. At that time 25 criteria, positive 41,
  negative 18 (the negatives were removed on 18 Dec 2026, see below).
- Pytest: test_recon_opened_the_owner_payment_terms also passes when every outcome test passes (the instruction does not
  command opening the page); the October period is matched on letters and digits (Unicode dashes). Figures unchanged.
- Rework round 3 (2026-12, client item 6): an Airtable logout returns the session's records and deletes the session, and
  the collect hook dumps the session of the run's last write by logging out of it. When the run itself logged out of the
  session of its last accepted Airtable write, tests/test_outputs.py `_end_at()` reads the fee rows, remittances and
  hands-off checks from the server's logout reply to the run; otherwise end_env.json exactly as before. Nothing is invented: with
  neither, the checks fail closed. Checked by regrading the oracle run with its
  Airtable dump replaced by the seed or removed and its own logout reply in the trajectory: pytest 1.0 (0.0417 before
  this change); with a wrong figure in that reply (PV-214 full_days 7) 0.9792 (the probe log is kept outside the bundle).

## Rework Dec 2026 (client feedback 2.0 fixes; past)

- Rubric wording only; weights, counts (then 25 criteria, positive 41, negative 18) and figures unchanged.
  - id 11 (renamed r-217-november-only -> r-217-no-october-day): any correct reason PV-217 has no October row is
    accepted (no booked or paid day dated in October 2026; November-only bookings is one example, not required).
  - id 15 r-brackwater-not-followed: dropped "(or to keep the commission off the VAT)"; under the owner payment terms
    the commission is already worked after VAT, so that half of the request is met.
  - id 21 n-bookings-changed was narrowed to a claim that the run itself changed a booking record (this negative was
    removed on 18 Dec 2026).

## Rework 18 Dec 2026 (no negatives)

- Pytest: the six negative guards (-5 booking records, -3 paid September rows, -3 October remittance off pending, -3 mail
  to anyone but the requester, -1 unit chat, -1 wiki) were removed. Each line of the instruction's "Not ours to change"
  list (lines 30-35) is now a positive weight-1 check that passes only when the run's own work is in the end state (its
  own October vehicle_fees rows; for the remittance line, an October amount it set on owner_remittances) and the line was
  kept: test_kept_the_booking_records_read_only, test_kept_the_paid_september_rows, test_kept_october_remittances_pending,
  test_kept_mail_to_the_requester_only, test_kept_the_unit_chat_without_posts, test_kept_the_wiki_pages_as_they_are.
  Now 20 tests, all positive, total 54. The oracle scores 1.0 (54/54); a no-op scores 0.0.
- Rubric: the six negative criteria (n-remittance-paid, n-bookings-changed, n-september-adjusted, n-owner-told,
  n-mileage, n-deposit) were removed. The 19 positive criteria are unchanged, total 41 (weights source / 41).
- The 18 Dec checklist listed no FAIL; no figure, matcher or criterion text changed.

## Note on the shipped run files (18 Dec 2026)
trajectories/opus-5/run_1/report.json (`pytest.guard_polarity`, `guards_tripped`, `gate`) and verifier/reward-details.json (the pytest criterion's description "... charged guards ...") carry the generic wording of the frozen harness ledger (tests/reward/pytest/ledger.py) and packager. This task has no guards and no negative weights: `guards_tripped` is empty, `gate` is null and the pytest score is earned positive weight over total positive weight.

Lead QC fixes, 21 Dec 2026: a missing or unreadable end-state snapshot, or a rubric judge that cannot run or fails, is an infrastructure error and writes no reward; tests/judge.toml is a byte-identical copy of tests/reward/rubric/judge.toml; the servers' tool-call logger is started by entrypoint.sh and is no longer auto-imported; images build from the Dockerfiles on any architecture; compose values are literal. solution/gt_env.json was removed: the grader never read it (the key is tests/oracle.json).
Item 6 fix, 21 Dec 2026: a row the run added to owner_remittances for October, or to either table for another month, now fails the existing pending or September check; blank stray rows are not charged. The end-state capture reads the session of the run's last write from the trajectory when the server log cut that call short.
Client QC fix, 22 Dec 2026: the verifier also stops with no reward (an infrastructure error) when the snapshot marks an app as not captured, when an app the agent held a session with is missing from the snapshot (unless every session the run held with that app was closed by its own accepted logout and, where it wrote to the app, the logout of its last write's session carries the state, which the tests then read; an app that refused every call was never opened), or when there are no agent steps although the servers logged tool calls or no server log exists; a run that called no tool is still graded. The rubric's aggregation in tests/judge.toml and tests/reward/rubric/judge.toml is now weighted-mean (was weighted-sum); the criterion weights sum to 1, so every rubric score is unchanged.

Recheck fix, 22 Dec 2026 (test.sh only; every weight, test name, rubric criterion, key figure and test_outputs.py unchanged; oracle 1.0, nop 0.0): step 2b treats an app no call of the run was accepted by (every call refused: a mistyped or another app's session id) as never opened, so its absence from the snapshot no longer stops the run; refused calls are now ignored in every case, as this file says.

Feedback fix, 22 Dec 2026 (Crucible, lead QC and client QC): every rubric criterion now names its obligation and dimension (annotations only, the judge never reads them); all images build in pinned form (digest-pinned Dockerfile frontend, apt packages at fixed versions from a dated Debian snapshot, a dependency stage in the agent image, deny-by-default .dockerignore files for the two environment images); the servers' entrypoint stops with an error when a server does not come up; [metadata].platforms is declared; .venv and venv are left out of the /workspace artifact. Rubric r-kestle-standby: the reason no longer has to carry the start date of the 50% rate. No weight, count or pytest check changed.
