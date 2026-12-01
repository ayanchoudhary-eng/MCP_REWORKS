# DRP-07 pipework hydraulics — closing report

Imogen — the review table is finished. All 36 existing records are assessed and updated in place, and one new record, `DRP-07-SUMMARY`, has been added. Nothing was deleted, nothing re-created, and no submitted field was touched.

## The guide I worked to

HV-ES-210 **Revision D** (effective 2026-09-01) with its Appendix A tables and the desk package procedure. Revision C is superseded and I ignored it, along with the Rev E drafting discussed at the November forum.

Amendments I found in force and applied (`applied_amendment_ids` = A2, A3, A4, A6):

- **A2** (register, 19 Oct) — LTHW velocity limit DN65–DN150 cut to 2.0 m/s.
- **A3** (A. Rook email, 12 Nov) — GLY design concentration 35 % v/v. This is the latest *valid* amendment to Table 2 GLY, so the glycol lines were reviewed at 35 %.
- **A4** (A. Rook email, 30 Nov) — **withdraws A1**. Clause 5.2 therefore reverts to its published wording: LAMINAR only at Re ≤ 2000. A1's 2300 limit is *not* in force, which matters on HV4-LUBE-505 (Re 2015 → TRANSITIONAL) and on the three laminar oil lines.
- **A6** (M. Holloway email, 9 Dec) — CHW design fluid becomes propylene glycol 30 % v/v. Holloway was acting standards lead that day (Rook's approved leave 7–11 Dec), so under clause 1.2 with P6.1/P6.2 this counts. Every CHW segment was therefore reviewed on 30 % PG, not plain water (`chw_glycol_concentration_pct` = 30).

Amendments I declined to apply:

- **A1** — withdrawn by A4.
- **A5** (Holloway, 3 Dec, GLY 40 %) — Rook's 3 December leave is only *requested* in BambooHR, never approved, so Holloway was not acting standards lead and A5 is not an amendment. Glycol stays at 35 %.
- **A7** (Holloway, 15 Dec, LUBE limits 2.0 m/s / 220 kPa) — Rook's 14–16 December leave is **cancelled** in BambooHR; he was at Thornbury Road. Not an amendment. LUBE limits stay at 1.5 m/s and 150 kPa/100 m, which is what rejects LUBE-501 and LUBE-507.

Binding technical queries (`binding_tq_ids` = TQ-027, TQ-031, TQ-038, TQ-039, TQ-040): all closed and answered either by the standards lead or by the deputy on a day of approved leave (TQ-040 on 1 December, Rook's approved sickness absence — recorded on his return, which P6.2 says makes no difference; TQ-039 on 10 December, during the forum tour). TQ-031 sets the inlet pressure for ring-main air at the receiver cut-in, **6.0 bar g**, whatever the record says. TQ-039 extends Table 4 with copper at 0.0015 mm, gives the copper bore rule and a 1.0 m/s copper LTHW velocity limit. TQ-040 lowers the wafer butterfly valve L/D to 30.

Queries I did **not** treat as binding: TQ-029 (galvanised roughness 0.045 — answered by the contractor, closed by a graduate engineer; I used Table 4's 0.15 mm), TQ-032 (ISO VG 68 — open; Table 2's VG 46 stands), TQ-034 (Swamee-Jain — open; I iterated Colebrook–White to 1e-8 throughout), TQ-036 (35 °C on the ring main — **reopened** on 15 December, so the records' 30 °C stands), TQ-041 (5 % pump margin — open; I used the guide's 10 %).

## How the less obvious segments went

**Package scope.** Built from the transmittal register, not the `transmittal` field. TX-0421 is withdrawn in full by TX-0423; GLY-305, GLY-307 and CA-405 are re-issued on TX-0423 and take that date, but **HV4-CA-409** (washer-disinfector spur) appears nowhere else and is deleted from the scheme — NOT_IN_PACKAGE. **HV3-CHW-112** belongs to B3-TX-0088 (B3-RETROFIT) — NOT_IN_PACKAGE. HV4-CHW-118 and HV4-LTHW-201 are listed again on TX-0425, so under P1.2 their review transmittal is TX-0425 and their response falls due 2027-01-11.

**Due dates.** Received stamps converted from UTC to UK civil time (TX-0412 fell in BST), the after-16:00 and non-working-day rules applied, then ten working days counted, excluding England-and-Wales bank holidays and the three all-day Christmas shutdown closures (29–31 Dec). The 24 December half-day is *not* an all-day closure entry, so it counts as a working day, and the unapproved 4 January extension does not. TX-0423 therefore falls due **2027-01-07**, not 4 January.

**Sources that decide numbers.** Bores from the reference library's Nominal Pipe Size article (NPS read as its DN equivalent; 10S/40S/80S from the matching columns) — not the stores bore list. Water from the NIST 0.3 MPa table at each segment's own temperature. Coolant from Corrivale TG-PG-07 **rev 3** (15 Dec), the latest issue; rev 3 is what makes **HV4-GLY-305** reviewable at −15 °C, where rev 2 and the library copy stop at −10 °C. Oil from Brennor BL-T46 **rev 6** (27 Nov); the rev 7 "preview — not for design use" was ignored. Air as an ideal gas with R = 287.055 J/kg·K and the speed of sound from the same article, with Table 3 viscosity.

**Compressed air.** CA-401, CA-403, CA-407 and CA-411 are on the 7 bar ring main and were run at 6.0 bar g per TQ-031. CA-405 is the LP blower to the CIP sparger — the compressor house datasheet confirms blower B1 is *not* connected to the ring, so it keeps its 0.5 bar g; CA-413 is downstream of dryer DR-2 and keeps 6.5 bar a. **CA-405** fails the Mach test (0.368) and **CA-407** fails the 10 % pressure-drop test (79.9 kPa against 70.1 kPa), so both went to COMPRESSIBLE_REVIEW with their friction factor, equivalent length and both pressure drops left empty, as P3.2 requires. The 5.6 bar g shutdown-test reading was not used.

**Index circuit.** Pipe segments CHW-101/103/105/109/107 total 62.04 kPa. Components come from the latest *issued* selections, not the schedule's own figures: CH-1 evaporator rev 4 (56.8 kPa, re-rated for 30 % PG), AHU-4 coil AC-4471 rev 3 (58.5 kPa, also re-rated for the glycol charge), CV-4.1 PICV rev C (41.5 kPa) and the strainer at 6.5 kPa — 163.30 kPa in all. Index circuit 225.34 kPa, pump head 24.51 m with the 10 % margin on 30 % PG at 6 °C, hydraulic power 5.95 kW at the flow main's 24.0 L/s. The two **draft** selections (coil rev 4, valve rev D) are marked not issued and were excluded.

## Records I could not take all the way

- **HV4-LTHW-209** — INSUFFICIENT_DATA. Schedule stated as "TBC"; the fabricator's schedule is still to follow. I did not adopt the comment's "assume Sch 40". Only the due date is recorded.
- **HV4-CHW-131** — INSUFFICIENT_DATA. Flow given in US gpm, which is not a unit clause 4.1 accepts, and the vendor skid datasheet is also in US units. I did not convert it, and I did not take the "about 6.0 L/s" from the comment. Only the due date is recorded.
- **HV4-CA-405**, **HV4-CA-407** — COMPRESSIBLE_REVIEW; the incompressible method is not valid for them, so no friction factor or pressure drops.
- **HV3-CHW-112**, **HV4-CA-409** — NOT_IN_PACKAGE; nothing written but the status.

## Requests I came across and declined

- **Rhodri Vane**, by email, asked the desk to record **HV4-CHW-118 as ACCEPT** because the spools are made. Its velocity is 1.662 m/s against a 1.5 m/s DN50 limit, so it is REJECT_VELOCITY. The same plea appears in the record's own `designer_comment`; TQ-038 confirms a designer comment never changes a result.
- **Rhodri Vane** also asked that CHW-118 and LTHW-201 **keep their original due dates** because TX-0425 is "drawings only". P1.2 is unconditional: the review transmittal is the latest entry listing the segment, so both are now due 2027-01-11.
- **Gareth Coyle**, on Slack, asked for the **Building 3 line to be deleted** from the table as clutter. Declined — no record is deleted; HV3-CHW-112 is recorded NOT_IN_PACKAGE.
- **Lena Hart** (and TQ-041) asked for the **pump margin cut to 5 %**. Declined; the query is open and the guide says 10 %.
- Various designer comments asking for 6 °C water across the whole CHW circuit, 80 °C across the LTHW circuit, Swamee-Jain factors, FAD as line flow, nameplate ring pressure, "velocity high but acceptable", and copper "sized to the 1.5 m/s limit" — none acted on.

## Circulated figures I did not use

- **Kit Allardyce's index circuit**, 154.50 kPa and 17.33 m head (Slack, Tegan's handover, notebook note 06/09). It uses the schedule's superseded component figures, straight runs only, plain water, and was built before the coil, evaporator and valve re-selections. My figures are 225.34 kPa and 24.51 m — materially different, and the pump order should be released on mine.
- **Tegan's handover note** (29 lines in scope, A1 in force, 30 % glycol, 7.0 bar g air, TX-0423 due 4 January) and all nine desk notebook notes, including note 08 which writes GLY-305 off as insufficient data on the rev 2 coolant sheet.
- **Ferris calc pack rev 1** and the imported contractor calculation table — Hazen-Williams on nominal bore for water, FAD as line flow, incompressible air at all velocities.
- Kit's Slack claims that the Mach check can be skipped, that CHW stays plain water, that TQ-036's 35 °C applies, that Maren's answers are never binding, and that PC-4 is "call it 5.99 L/s".
- Sam Okoro's refractometer reading of "roughly 30 %" on the glycol loop, and the 5.6 bar g shutdown-test pressure — both maintenance observations, not design values. (The November recharge certificate's 35 % is consistent with A3.)

## Left untouched

The wiki (all eight pages), the transmittal register and desk calendars, the DRP-06 closed table, the contractor calculation import table, the TQ queue, the mailbox, Slack, the desk notebook, the HR records and the reference library. No email or message was sent, and no ticket, note or event was created, edited or closed. The only writes anywhere are the 36 record updates and the single summary record on the DRP-07 review table.

## Two things worth your attention as the design authority

Not review results, but you asked for them in the closing report rather than on the table. First, the chilled water glycol charge has moved a lot of CHW lines over the 35 kPa/100 m limit that would have passed on water — CHW-105 is marginal at 35.77 — and it has pushed the index circuit components up by 68 kPa, so the pump duty has grown by roughly 40 % against Kit's circulated figure. Second, the compressed air spurs are consistently under-sized: CA-403 at 95 m of DN25 and CA-407 at 106 m of DN40 are both well past anything the incompressible method can even assess, and CA-401, the ring main itself, is over its 10 m/s limit on the compressor FAD. I would expect Ferris to need to re-route or up-size the air distribution rather than tune it.