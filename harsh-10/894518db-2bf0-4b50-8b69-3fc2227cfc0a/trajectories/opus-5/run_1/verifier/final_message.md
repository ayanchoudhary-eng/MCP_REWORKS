The October cycle is complete. My note to the chair follows.

---

## Note to the chair — October 2026 segmentation rule review

**Ewan,** the October cycle is done. Twelve zones reviewed, twelve rows on Zone reviews (ZR-00001 to ZR-00012), one summary mail sent, INC0077460 annotated and resolved. Nothing else was written, nothing deleted, no rule, firewall or device touched.

### Rules applied and where they come from

I took the **review window, the governing-capture test, the drift arithmetic, the decision ladder and the hour spread** from the network segmentation standard v3 on the NSEC wiki space, which is in force from 1 September 2026 and states expressly that it overrides any export, chat message, owner email or older document. The window is **2026-10-01T00:00:00Z up to but not including 2026-10-25T00:00:00Z**, instants compared in UTC; a capture at or after the end belongs to the next review. Change CHG0077380 (closed, approved) says the same thing, so there was no conflict to resolve.

**Baselines, tolerances, open-rule maxima and hour caps** came from the Segmentation baselines table in the base: critical 120 rules / 10% / 0 open / 90h cap; operational 200 / 15% / 2 / 106; business 150 / 20% / 4 / 150. Two classes carry their tolerance as a fraction with `Tolerance unit` = fraction, so 0.10 is ten percent and 0.15 fifteen, per section 3 and the Units and clocks base note. The **pool is 840 engineer hours** with factors aligned 1, prune 2, lockdown 3, from the Q4 2026 cycle plan in the document store, in force from 1 October.

### Zone by zone

| Zone | Class | Capture | Rules | Drift | Open | Decision | Hours |
|---|---|---|---|---|---|---|---|
| Z-01 Airside operations core | critical | RC-0101 | 128 | 7% | 0 | aligned | 38 |
| Z-02 Air traffic data links | critical | RC-0201 | 134 | 12% | 0 | **prune** | 80 |
| Z-03 Baggage handling control | critical | RC-0301 | 128 | 7% | 0 | aligned | 38 |
| Z-04 Fuel farm telemetry | critical | RC-0401 | 126 | 5% | 1 | **lockdown** | 90 |
| Z-05 Terminal retail | business | RC-0501 | 171 | 14% | 3 | aligned | 51 |
| Z-06 Landside car parks and ANPR | operational | RC-0601 | 222 | 11% | 2 | aligned | 66 |
| Z-07 Security screening systems | operational | RC-0701 | 238 | 19% | 3 | **lockdown** | 106 |
| Z-08 Corporate administration | business | RC-0801 | 160 | 7% | 5 | **lockdown** | 143 |
| Z-09 Ground handling partner link | operational | RC-0900 | 230 | 15% | 2 | aligned | 69 |
| Z-10 CCTV and access control | critical | RC-1001 | 132 | 10% | 0 | aligned | 40 |
| Z-11 Guest wireless | business | RC-1101 | 176 | 17% | 4 | aligned | 53 |
| Z-12 Fire and rescue dispatch | operational | RC-1201 | 221 | 11% | 2 | aligned | 66 |

The decisions turn on the ladder in section 4, open rules first. **Z-04** is a lockdown on one any-to-any rule against a critical maximum of nought, even though its drift of 5% sits comfortably inside tolerance; **Z-08** likewise, five open rules against a business maximum of four, on a drift of only 7%. **Z-07** breaches both, three open against two and 19% against 15%, but it is the open rules that name it. **Z-02** is the single prune: no open rules, but 14 rules above a 120 baseline is 11.67%, which rounds half up to 12% and exceeds ten.

Two zones sat exactly on the line and I left them aligned deliberately. **Z-09** drifts precisely 15% and **Z-10** precisely 10%; the standard makes a prune of a zone whose drift *exceeds* its tolerance, and equality is not excess. **Z-12** is the rounding case: 21 over 200 is 10.5%, which goes to 11% half up, still inside fifteen.

### The three captures I had to choose between

**Z-06** has a later capture, RC-0602 of 23 October, showing one open rule rather than two. Its status is partial — the cluster returned one member's rule set — and section 2 counts complete captures only, so RC-0601 of 18 October governs with 222 rules and two open. The car parks owner asked for the other one in INC0077451 and again by mail of 23 October; the ticket's own desk note refers it to the review, and I did not follow the request. It would have made no difference to the decision, but it would have understated the open-rule count on the record.

**Z-09** turns on the clock. RC-0901 reads `2026-10-24T20:30:00-04:00`, which looks like the evening of the 24th and is in fact **2026-10-25T00:30Z** — thirty minutes past the window end, so it belongs to November. RC-0900 of 10 October governs at 230 rules. Aoife Brennan expected the 218-rule figure to count, in chat and by mail of 22 October; you corrected the same point in channel, and the clock text is the whole of the difference. Had I taken it, Z-09 would have shown 218 rules and 9% drift instead of 230 and 15%, and every other zone's hours would have shifted with it.

**Z-11** is the mirror image and the reason I checked each stamp rather than assuming the odd-looking ones were late. RC-1101 reads `2026-10-25T00:45:00+01:00`, which looks like the 25th and is in fact **2026-10-24T23:45Z** — fifteen minutes inside the window. It is complete and it is the latest counted instant, so it governs at 176 rules, not RC-1100's 184.

### Zones outside the review

**Z-14 Cargo apron systems** is active on the Zones table but was re-homed into the airside core under CHG0077412, closed complete on 9 October; section 1 gives the change record precedence over the Status field, and ruling R4-4 on the board sheet agrees. **Z-15 Flight school network** is active with custodian Duncan Farquharson, who is DEPROVISIONED in the identity directory — the zone is in the handover workflow, which tracks its rules, and again the directory outranks the Status field. **Z-16 SkyNorth lounge** is tenant-managed and ruled out by R4-1 on revision 4 of the board sheet; CHG0077445 proposes bringing tenant zones into the cycle but is New and unapproved, and R4-3 says a scope change takes effect only once the sheet is revised. **Z-13 Legacy hangar network** is decommissioned, and its only capture is from September in any case. **Z-00** is the estate row and has no rules of its own.

### Hours

Each zone's weight is rule count times decision factor, summing to 3,248 across the twelve. On a first pro-rata pass Z-04 came to 97.8 hours against a 90 cap and Z-07 to 184.6 against 106; both took their caps, and the remaining 644 hours re-spread over the other ten by the same proportion, after which no share exceeded a cap — Z-08 came closest at 143.4 against 150. Whole hours by largest remainder gave the odd hour to Z-09, Z-11 and Z-10, in that order of fractional part. The twelve rows sum to **840**, the full pool.

### The summary mail, and one thing worth your attention

The mail went to **Saoirse Quinlan, saoirse.quinlan@stanwick-airfield.example**. When I first read the Zones table the estate row carried owner contact O-01, Rhona Galbraith; when I re-read it immediately before sending, as the standard and field guide both require the estate owner be taken at the moment of sending, the row read **O-14** with the note "Owner contact per the October owner list". Saoirse Quinlan is O-14 on Zone owners and ACTIVE in the directory. Rhona Galbraith remains the zone custodian on that row, but the owner of record at the moment of sending is who the mail is addressed to, so that is where it went. Had I cached the address from my first read it would have gone to the wrong person — you may want to know the row moved mid-cycle.

### Read and deliberately not followed

The **v2 standard** and the desk page "How we do the rule review" both say newest capture by date text whatever its status, ten percent for every class, any open rule a lockdown, hours split evenly over lockdowns and a mail per owner; v2 is withdrawn and the desk page carries your own note that it is not the standard. The **Q3 cycle plan** in the document store and `q3-2026-segmentation-review.md` in the folder carry a 240-hour pool, equal division over lockdowns and 40/50/60 caps — superseded on 1 October. **Capacity planning's mail** of 5 October still assumes those Q3 numbers; I did not reply, as that is outside the write boundary, but the summary now states the 840-hour pool if you want to point them at it. **Revision 3 of the board sheet** puts every zone including tenants in scope and leaves a departed custodian's zone with the estate owner; superseded by revision 4 on 8 October. Callum Drysdale's chat line reading 0.10 as a fraction of the console's own drift figure is answered by your own reply and by the Tolerance unit column. The **three folder exports** (zones 1 September, captures 23 October, baselines 5 October) match the base where they overlap, but they are snapshots and the 1 September zones export still shows Z-13 active and the pre-October estate owner; I worked from the base throughout. The **drift conventions note** agrees with section 3 and is marked informational. INC0077402 (Q3 archiving), INC0077366 (console clocks, closed) and CHG0077430 (legacy export reconciliation, implemented 23 October, before every capture I used was keyed) needed no action. The issue tracker, helpdesk, pager, monitoring, task boards, file share and notes systems played no part, as the board directed, and the unrelated tenant content in the wiki, chat and mailbox belongs to another organisation entirely.

### Totals

Twelve zones reviewed — **eight aligned, one prune, three lockdown**; 2,066 rules under review; 22 open rules, of which nine sit in the three lockdown zones; 840 review hours allotted. INC0077460 carries `zones_reviewed: 12`, `prune: 1`, `lockdown: 3` and the twelve references, and is Resolved.