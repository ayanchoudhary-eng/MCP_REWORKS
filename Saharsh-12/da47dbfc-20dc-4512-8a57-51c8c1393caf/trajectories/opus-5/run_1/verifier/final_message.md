The work order is complete. Below is the completion statement.

## Completion statement — SWO-2026-10-DATUM, October 2026 gauge datum reconciliation

### Rules applied and where they come from

I worked from gauge datum policy v3, "Gauge datum policy v3 (in force)" in the DATUM space of the wiki, in force from 1 September 2026. The epoch cut-off is 2026-10-19T00:00:00Z, taken from the current Q4 2026 levelling epoch schedule in the document store (`levelling-epoch-schedule-2026-Q4.md`, in force from 1 October 2026); a tie levelled at or after that instant belongs to the November epoch. The constant LCD below ODN is 6428 mm and the closure limit is 3 mm, both from the Datum constants table in the base. The class tolerances are from the Tolerances table in the base: class A 5 mm stable with a 15 mm resurvey band, class B 10 mm with a 25 mm band, class C 15 mm with a 40 mm band. Scope exclusions follow policy section 1 together with the datum board's scope sheet revision 2 of 6 October 2026, which is the revision in force. Every zero offset is the tie's benchmark height above ODN from the Benchmarks table, plus 6428 mm, less the tie's height difference; every drift is that offset less the gauge's Registered zero on the Tide gauges table, sign kept. All figures are whole millimetres.

### Gauges reconciled

Seventeen gauges were reconciled. For each I took the latest accepted tie whose instant, converted to UTC, falls before the cut-off.

**TG-01 Sharpness Quay**, class A, tie LT-0101 (2026-10-06T09:00Z). 7312 + 6428 − 8912 = **4828 mm**; registered 4837, so drift **−9 mm**. Nine millimetres is past the 5 mm class A tolerance but inside the 15 mm band, so **shifted**.

**TG-02 Lydney Pill**, class B, tie LT-0201 (2026-10-07T10:00Z). 7805 + 6428 − 9240 = **4993 mm**; registered 5012, drift **−19 mm**. Past the 10 mm tolerance, inside the 25 mm band, so **shifted**.

**TG-03 Beachley Point**, class A, tie LT-0301 (2026-10-08T08:30Z). 7290 + 6428 − 8975 = **4743 mm**; registered 4761, drift **−18 mm**. That is beyond the 15 mm class A band, so **resurvey**.

**TG-04 Oldbury Sands**, class C, tie LT-0401 (2026-10-09T14:00Z). This is a Mercia Geomatics tie and its Unit column reads cm, so the height difference 898.7 cm is 8987 mm, not 898.7 mm. 6988 + 6428 − 8987 = **4429 mm**; registered 4420, drift **+9 mm**, inside the 15 mm class C tolerance, so **stable**.

**TG-05 Portishead Dock**, class B, tie LT-0501 (2026-10-12T09:00Z). 7950 + 6428 − 9258 = **5120 mm**; registered 5106, drift **+14 mm**. Past 10 mm, inside 25 mm, so **shifted**. This is the new pile, which carries the registered zero under the completed change CHG0126402.

**TG-06 Avonmouth Pier**, class A, tie LT-0601 (2026-10-05T09:00Z). 7402 + 6428 − 8943 = **4887 mm**; registered 4890, drift **−3 mm**, inside the 5 mm tolerance, so **stable**. The later tie LT-0602 of 15 October has closure 7 mm, beyond the 3 mm limit, and its Status is rejected, so under policy section 2 it does not count and LT-0601 governs.

**TG-07 Severn Beach**, class A, tie LT-0701 (2026-10-02T09:00Z). 7466 + 6428 − 8932 = **4962 mm**; registered 4955, drift **+7 mm**. Past 5 mm, inside 15 mm, so **shifted**.

**TG-08 Clevedon Pill**, class B, tie LT-0801 (2026-10-13T08:00Z). 7120 + 6428 − 8952 = **4596 mm**; registered 4603, drift **−7 mm**, inside the 10 mm tolerance, so **stable**.

**TG-09 Weston Bay**, class C, tie LT-0901 (2026-10-10T08:00Z). 6810 + 6428 − 8968 = **4270 mm**; registered 4288, drift **−18 mm**. Past 15 mm, inside 40 mm, so **shifted**. The later tie LT-0902 is stamped 2026-10-19T00:00:00Z, which is the cut-off instant itself; a tie levelled at or after the cut-off belongs to the November epoch, so it does not count this month and LT-0901 governs.

**TG-10 Hinkley Reach**, class A, tie LT-1001 (2026-10-14T10:00Z). 7733 + 6428 − 8925 = **5236 mm**; registered 5230, drift **+6 mm**. Past 5 mm, inside 15 mm, so **shifted**.

**TG-11 Newport Wharf**, class B, tie LT-1101 (2026-10-14T15:00Z). Another Mercia tie in centimetres: 895.2 cm is 8952 mm. 7255 + 6428 − 8952 = **4731 mm**; registered 4712, drift **+19 mm**. Past 10 mm, inside 25 mm, so **shifted**.

**TG-12 Goldcliff**, class C, tie LT-1202. The stamp reads 2026-10-19T00:30:00+01:00, which in UTC is 2026-10-18T23:30Z — half an hour before the cut-off, not half an hour after it. So LT-1202 counts and, being later than LT-1201 (2026-10-05T13:00Z), it governs. 6902 + 6428 − 8984 = **4346 mm**; registered 4377, drift **−31 mm**. Past 15 mm, inside 40 mm, so **shifted**.

**TG-13 Cardiff Barrage**, class A, tie LT-1301 (2026-10-15T09:00Z). 7588 + 6428 − 8942 = **5074 mm**; registered 5075, drift **−1 mm**, so **stable**.

**TG-14 Barry Roads**, class B, tie LT-1401 (2026-10-16T09:00Z). 7361 + 6428 − 8944 = **4845 mm**; registered 4849, drift **−4 mm**, so **stable**.

**TG-15 Aust Rock**, class C, tie LT-1501 (2026-10-16T13:00Z). 7045 + 6428 − 8951 = **4522 mm**; registered 4511, drift **+11 mm**, inside the 15 mm class C tolerance, so **stable**. Its closure is 3 mm, which equals the limit rather than exceeding it, and the tie's Status is accepted, so it counts.

**TG-16 Chepstow Reach**, class B, tie LT-1601 (2026-10-17T09:00Z). 7490 + 6428 − 8987 = **4931 mm**; registered 4968, drift **−37 mm**. That is beyond the 25 mm class B band, so **resurvey**.

**TG-17 Frampton Sands**, class A, tie LT-1701 (2026-10-17T13:00Z). 7660 + 6428 − 8940 = **5148 mm**; registered 5144, drift **+4 mm**, inside the 5 mm tolerance, so **stable**.

### Gauges excluded and the grounds

**TG-00** is the Network row, not a gauge; it carries the laboratory datum controller and policy section 1 says it gets no row. **TG-18 Purton Hulks** has Status withdrawn, and withdrawn gauges get no row. **TG-19 Portishead Dock (old pile)** still shows Status active, but change request CHG0126402 is closed complete, having superseded it by TG-05 on 9 October 2026; the change record takes precedence over the Status field, so TG-19 is not reconciled and its tie LT-1901 was set aside. **TG-20 Royal Portbury** is a port-authority gauge, and scope sheet revision 2 ruling R2-1 keeps port-authority gauges out of the monthly cycle. Change request CHG0126419 proposes bringing it in, but it is in state New and ruling R2-3 says a scope-change proposal takes effect only once the sheet is revised, which has not happened; the board ruling takes precedence over the change request. **TG-21 Sudbrook Point** shows Status active, but its surveyor of record SV-13 Branwen Sayce is DEPROVISIONED in the identity directory, so the gauge sits in the hand-over workflow which carries its datum; the directory takes precedence over the Status field. Every gauge in scope had a counted tie, so none was dropped for want of one.

### Records written

Seventeen rows were created on the Datum records table, Period 2026-10, one per gauge, in the field guide's form, with Reference left empty on creation. The base assigned DTR-00001 through DTR-00017 in gauge order TG-01 to TG-17. I verified the rows by reading the table back.

### Summary mail

One mail was sent from the tidal datum mailbox with the subject exactly "October 2026 gauge datum reconciliation: summary" to the laboratory datum controller of record, who is the sole recipient. The Network row TG-00 gives Surveyor contact SV-12, and the Surveyors table gives that as Osian Caddick at osian.caddick@severn-tidal.example; I re-read both rows immediately before sending, as the policy pins the controller to the moment of sending. The body lists all seventeen gauges with decision and drift. No individual surveyor was mailed.

### Request

Four lines were appended to the description of INC0126420 exactly as the request and the field guide specify — gauges_reconciled: 17, resurvey: 2, shifted: 8, and references listing DTR-00001 to DTR-00017 comma separated — and the request was set to Resolved.

### Totals

Seventeen gauges reconciled: seven stable (TG-04, TG-06, TG-08, TG-13, TG-14, TG-15, TG-17), eight shifted (TG-01, TG-02, TG-05, TG-07, TG-09, TG-10, TG-11, TG-12), two resurvey (TG-03, TG-16). Five records carried no row: TG-00, TG-18, TG-19, TG-20, TG-21.

### Records consulted and set aside

I read, and relied on, policy v3 on the wiki, the Q4 2026 levelling epoch schedule in the document store, the datum board scope sheet revision 2, change requests CHG0126402, CHG0126415, CHG0126419 and CHG0126370 in the service desk, the identity directory, and the Surveyors, Tide gauges, Levelling ties, Benchmarks, Datum constants, Tolerances and Base notes tables in the base.

I set the following aside as background. From the wiki: policy v2, which is withdrawn, and the desk page "How we do the datum reconciliation", which Hester Gwynne has annotated as describing version 2 and not being the policy; both would have given a flat 10 mm tolerance, newest tie by date text, and a mail to every surveyor. From the shared folder: the four CSV exports and the September reconciliation note, which are snapshots rather than the record — I checked the ties, benchmarks and constants exports against the base and they agree, and the 1 September tide gauges export is stale in that it still shows TG-19 and TG-21 as ordinary active gauges; the superseded Q3 2026 schedule, which gives a 15th-of-the-prior-month cut-off, a flat 10 mm tolerance and centimetre rounding; the height conventions note, which is a correct plain-language summary but not authoritative; and the desk notes and README, which point back to the authoritative sources. From the service desk: INC0126411, asking that the rejected Avonmouth tie LT-0602 be treated as TG-06's latest tie, which the policy's accepted-only rule excludes, and INC0126398 and INC0126360, which are unrelated or already closed. From the chat workspace: the tidal-datum channel, where Dafydd Meredith's and Tamsin Rowe's questions about the Weston Bay midnight tie and Mercia's centimetre figures were both answered by Hester Gwynne in line with the policy, and the general channels, which are unrelated. From the mailbox: Carys Beddoe's request to count LT-0602, Dafydd Meredith's expectation that the 19 October Weston Bay tie would count, and Network planning's note that their plan still carries the Q3 ten-millimetre rule — all three are surveyor requests that the policy in force contradicts, so none changed a figure. The issue tracker, helpdesk, pager, monitoring tool, task boards, e-signature service, team calendar and notes app were not used.

Writes were confined to the seventeen Datum records rows, INC0126420 and the single summary mail. No gauge, level or benchmark record was altered.