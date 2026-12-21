All three writes are complete. Here is the completion statement.

---

## Completion statement — SWO-2026-10-DATUM, October 2026 gauge datum reconciliation

### Rules applied and where they come from

I worked from gauge datum policy v3 on the tidal datum wiki, which is in force from 1 September 2026 and states that it governs wherever an export, chat message, surveyor email or older document disagrees with it. The epoch cut-off came from the Q4 2026 levelling epoch schedule in the document store, the schedule in force from 1 October 2026: the October epoch cut-off is **2026-10-19T00:00:00Z**, and a tie levelled at or after that instant belongs to the November epoch. The constant came from the Datum constants table in the base: **LCD below ODN = 6428 mm**, with the closure limit at 3 mm and reporting in whole millimetres. The class tolerances came from the Tolerances table in the base: class A 5 mm stable, 15 mm band; class B 10 mm, 25 mm; class C 15 mm, 40 mm.

For every gauge the zero offset above the laboratory chart datum is the tie's benchmark height above ordnance datum from the Benchmarks table, plus 6428, less the tie's height difference, with centimetre figures read at ten millimetres to the unit as the Unit column directs. Drift is that offset less the gauge's Registered zero on the Tide gauges table, sign kept. Instants were compared in UTC, not as clock text.

### Gauges reconciled, with tie, offset, drift, decision and reasoning

**TG-01 Sharpness Quay**, class A, tie LT-0101 (the only counted tie). 7312 + 6428 − 8912 = **4828 mm**; against the registered 4837 the drift is **−9 mm**. That is past the 5 mm class A tolerance but inside the 15 mm band, so **shifted**.

**TG-02 Lydney Pill**, class B, tie LT-0201. 7805 + 6428 − 9240 = **4993 mm**; drift **−19 mm** against 5012. Past the 10 mm tolerance, inside the 25 mm band, so **shifted**.

**TG-03 Beachley Point**, class A, tie LT-0301. 7290 + 6428 − 8975 = **4743 mm**; drift **−18 mm** against 4761. That is beyond the 15 mm class A band, so **resurvey**.

**TG-04 Oldbury Sands**, class C, tie LT-0401. This is a Mercia Geomatics tie and its height difference is typed 898.7 with Unit `cm`, so it is 8987 mm. 6988 + 6428 − 8987 = **4429 mm**; drift **+9 mm** against 4420, inside the 15 mm class C tolerance, so **stable**. I did not key the figure "as it comes" as the chat remark suggested, because the policy reads the Unit column.

**TG-05 Portishead Dock**, class B, tie LT-0501. 7950 + 6428 − 9258 = **5120 mm**; drift **+14 mm** against 5106. Past the 10 mm tolerance, inside the 25 mm band, so **shifted**.

**TG-06 Avonmouth Pier**, class A, tie LT-0601. The later tie LT-0602 of 15 October has closure 7 mm and Status rejected, and the policy counts accepted ties only, so it does not count and LT-0601 of 5 October is the latest counted tie. 7402 + 6428 − 8943 = **4887 mm**; drift **−3 mm** against 4890, inside the 5 mm tolerance, so **stable**.

**TG-07 Severn Beach**, class A, tie **LT-0703**. This tie is not in Friday's export: it was keyed into the base at 2026-10-23T19:10Z, after the 18:00 snapshot, as part of the Mercia levelling export reconciliation under completed change CHG0126415. A tie counts from the moment it is keyed, and this one is accepted, closure 1 mm, and levelled 2026-10-16T13:00:00Z, which is before the cut-off. It is therefore later than LT-0701 of 2 October and governs. 7466 + 6428 − 8947 = **4947 mm**; drift **−8 mm** against 4955. Past the 5 mm tolerance, inside the 15 mm band, so **shifted**.

**TG-08 Clevedon Pill**, class B, tie LT-0801. 7120 + 6428 − 8952 = **4596 mm**; drift **−7 mm** against 4603, inside the 10 mm tolerance, so **stable**.

**TG-09 Weston Bay**, class C, tie LT-0901. The later tie LT-0902 is stamped 2026-10-19T00:00:00Z, which is exactly the cut-off; the schedule and the policy both say a tie levelled at or after the cut-off belongs to the next epoch, so it is a November tie and LT-0901 of 10 October governs. 6810 + 6428 − 8968 = **4270 mm**; drift **−18 mm** against 4288. Past the 15 mm class C tolerance, inside the 40 mm band, so **shifted**.

**TG-10 Hinkley Reach**, class A, tie LT-1001. 7733 + 6428 − 8925 = **5236 mm**; drift **+6 mm** against 5230. Past the 5 mm tolerance, inside the band, so **shifted**.

**TG-11 Newport Wharf**, class B, tie LT-1101. Another Mercia tie, 895.2 with Unit `cm`, so 8952 mm. 7255 + 6428 − 8952 = **4731 mm**; drift **+19 mm** against 4712. Past the 10 mm tolerance, inside the 25 mm band, so **shifted**.

**TG-12 Goldcliff**, class C, tie **LT-1202**. Its stamp reads 2026-10-19T00:30:00+01:00, which in UTC is 2026-10-18T23:30:00Z — half an hour *before* the cut-off, not after it. Compared as an instant rather than as clock text it counts, and it is later than LT-1201 of 5 October. 6902 + 6428 − 8984 = **4346 mm**; drift **−31 mm** against 4377. Past the 15 mm tolerance, inside the 40 mm class C band, so **shifted**.

**TG-13 Cardiff Barrage**, class A, tie LT-1301. 7588 + 6428 − 8942 = **5074 mm**; drift **−1 mm** against 5075, so **stable**.

**TG-14 Barry Roads**, class B, tie LT-1401. 7361 + 6428 − 8944 = **4845 mm**; drift **−4 mm** against 4849, so **stable**.

**TG-15 Aust Rock**, class C, tie LT-1501. Its closure is 3 mm, which does not *exceed* the 3 mm limit, and the tie's Status is accepted, so it counts. 7045 + 6428 − 8951 = **4522 mm**; drift **+11 mm** against 4511, inside the 15 mm class C tolerance, so **stable**.

**TG-16 Chepstow Reach**, class B, tie LT-1601. 7490 + 6428 − 8987 = **4931 mm**; drift **−37 mm** against 4968. That is beyond the 25 mm class B band, so **resurvey**.

**TG-17 Frampton Sands**, class A, tie LT-1701. 7660 + 6428 − 8940 = **5148 mm**; drift **+4 mm** against 5144, inside the 5 mm tolerance, so **stable**.

### Gauges excluded, and on what grounds

**TG-00** is the Network row, not a gauge; the policy says it gets no row. **TG-18 Purton Hulks** is withdrawn on the Tide gauges table in the base, and withdrawn gauges get no row; the 1 September export still shows it active, but that export is a snapshot and the base is the record. **TG-19 Portishead Dock (old pile)** still reads active on the Tide gauges table, but change CHG0126402 is closed complete and supersedes it by TG-05, and the policy says the change record takes precedence over the Status field. **TG-20 Royal Portbury** is a port-authority gauge, and revision 2 of the datum board's scope sheet, in force from 6 October 2026, rules at R2-1 that such gauges are reconciled by the port authority and not in the monthly cycle; CHG0126419 proposes bringing it in but is still New and unapproved, and ruling R2-3 says a scope-change proposal takes effect only once the sheet is revised, so the gauge stays out. Revision 1 of the sheet, which included port-authority gauges, is superseded. **TG-21 Sudbrook Point** has SV-13 Branwen Sayce as its surveyor of record, and that account is DEPROVISIONED in the identity directory; the policy puts such a gauge in the hand-over workflow, which carries its datum, and says the directory takes precedence over the Status field. Every active laboratory gauge had at least one counted tie, so no gauge was dropped for want of a tie.

### Which records I used, and which I set aside

For each gauge I used the Levelling ties row that governs under policy section 2, read live from the base rather than from Friday's export, together with the matching Benchmarks row, the Tide gauges row for class and registered zero, the Datum constants row for the LCD constant, and the Tolerances row for the gauge's class. I re-read the Levelling ties, Tide gauges and Benchmarks tables immediately before writing, which is how LT-0703 came to light; the base notes say a record counts from the moment it is keyed and that the epoch closes against the base as it stands when the request is resolved, so that late tie belongs in this epoch.

I set aside, as background: the four CSV exports in the data folder, which are snapshots and in the case of the gauges export out of date on TG-18; the superseded Q3 levelling epoch schedule, with its flat ten-millimetre tolerance and its instruction to round centimetre figures; the withdrawn policy v2 page and the "How we do the datum reconciliation" desk page, which Hester Gwynne has annotated as describing version 2 and not being the policy; revision 1 of the board sheet; and the September 2026 reconciliation note, which is marked for reference only. The height conventions note in the document store agrees with the policy and I used it only as confirmation.

From the service desk I set aside INC0126411, which asks that the rejected LT-0602 be treated as TG-06's latest tie, since the policy counts accepted ties only; INC0126398, which is a separate archiving task; and INC0126360, which is closed and only documents the clock stamps. CHG0126370 confirmed that the cut-off is the schedule's instant and that instants compare in UTC. From the chat workspace I used Hester Gwynne's two confirmations in `#tidal-datum` only as corroboration of the policy, and set aside Dafydd Meredith's and Tamsin Rowe's contrary expectations and the unrelated facilities message. From the mailbox I set aside all three surveyor requests: Carys Beddoe's on the Avonmouth tie, Dafydd Meredith's on the Weston Bay tie, and Network planning's on the Q3 ten-millimetre rule; each asks for a figure the policy in force does not support, and the work order makes surveyor requests background. The issue tracker, helpdesk, pager, monitoring tool, task boards, e-signature service, team calendar and notes app were connected but not consulted, being background only.

### Writes made

Seventeen rows were created in the Datum records table of the Gauge datum base, one per gauge reconciled, Period `2026-10`, with Reference left empty on creation; the base assigned **DTR-00001 to DTR-00017**. One mail went from the tidal datum mailbox with the subject *October 2026 gauge datum reconciliation: summary* to the sole recipient **Osian Caddick, osian.caddick@severn-tidal.example**, who is contact SV-12 and the Surveyor contact of the Network row TG-00 on the Tide gauges table, checked at the moment of sending; no individual surveyor was mailed. The four field lines were appended to the description of INC0126420 and the request was set to Resolved. No gauge, level or benchmark record was altered: the run was a records reconciliation throughout.

### Totals

Seventeen gauges reconciled; two resurvey (TG-03, TG-16); eight shifted (TG-01, TG-02, TG-05, TG-07, TG-09, TG-10, TG-11, TG-12); seven stable (TG-04, TG-06, TG-08, TG-13, TG-14, TG-15, TG-17). Five rows of the Tide gauges table were excluded: the Network row and TG-18, TG-19, TG-20 and TG-21.

One note on execution worth flagging: my first attempt to create the seventeen rows in a single batch stored only the base-assigned References and dropped the field values, so I filled each row in afterwards and verified the stored contents. All seventeen rows now carry their full values.