# WORK ORDER CL-2026-10-26 — Written report to the issuer

To: Ingrid Solheim, cure laboratory lead
Re: October 2026 cure profile acceptance review

## What governed the review

Cure acceptance SOP v3 (wiki, space CUR, "Cure acceptance SOP v3 (in force)") was the authority throughout. The campaign window came from the current schedule, `cure-review-schedule-2026-Q4.md` in the document store's Cure laboratory records folder: valid scans run from 2026-10-01T00:00:00Z up to but not including 2026-10-26T00:00:00Z, instants compared in UTC. CHG0067390 in the service desk states the same window; the Q4 schedule is the source I applied.

Targets and bands came from the Formulation targets table in the base (PR-2210: 1200/60; PR-1850: 1050/80; PR-1420: 900/100). The house allowance came from the Acceptance allowance table, "Allowance below target" = 30 tenths. The acceptance floor is target less allowance: PR-2210 → 1170, PR-1850 → 1020, PR-1420 → 870. Floor margin is the governing scan's Tg in tenths less that floor.

## Lots reviewed, lot by lot

Nineteen lots sit on the Cure lots table; fifteen were reviewed. For each I read the Cure lots row (formulation, grade, status, formulator contact), every DSC scans row carrying that lot id, the formulation's Formulation targets row and the single Acceptance allowance row. That is the record set behind every line below.

**CL-01**, PR-2210. Governing scan S-0101, the only counted scan (14 October 09:00Z, valid, in window). Tg 123.2 °C = 1232 tenths. Margin 1232 − 1170 = **+62**. **Sound.**

**CL-02**, PR-2210. S-0201, only counted scan (15 October 09:30Z). Tg 117.8 °C = 1178 tenths. Margin **+8**. **Sound** — thin, but a zero-or-positive margin is sound under section 4.

**CL-03**, PR-1850. S-0301, the Rotterdam instrument, stamped 15 October 14:00+02:00 = 12:00Z, inside the window. Tg 104.3 °C = 1043 tenths. Margin **+23**. **Sound.**

**CL-04**, PR-1850. S-0401, only counted scan (16 October 10:00Z). Tg 102.9 °C = 1029 tenths. Margin **+9**. **Sound.**

**CL-05**, PR-1420. S-0501, Houston, stamped 16 October 13:00−05:00 = 18:00Z. Tg 91.2 °C = 912 tenths. Margin **+42**. **Sound.**

**CL-06**, PR-1420. S-0601 (19 October 09:00Z). Tg 88.1 °C = 881 tenths. Margin **+11**. **Sound.**

**CL-07**, PR-2210. S-0701 (19 October 11:00Z). Tg 113.1 °C = 1131 tenths. Margin **−39**: below the floor but inside the 60-tenth post-cure band. **Post-cure.**

**CL-08**, PR-2210. S-0801 (20 October 09:00Z). Tg 111.8 °C = 1118 tenths. Margin **−52**, inside the 60-tenth band. **Post-cure.**

**CL-09**, PR-1850. S-0901, the Pune instrument, stamped 20 October 15:00+05:30 = 09:30Z. The Tg scale column reads K, so 380.45 − 273.15 = 107.30 °C = 1073 tenths. Margin **+53**. **Sound.** I read the scale column, not the bare figure.

**CL-10**, PR-1420. S-1001 (21 October 09:00Z). Tg 94.7 °C = 947 tenths. Margin **+77**. **Sound.**

**CL-11**, PR-1850. S-1101 (21 October 11:00Z). Tg 96.6 °C = 966 tenths. Margin **−54**, inside the 80-tenth band. **Post-cure.**

**CL-12**, PR-2210. Two counted scans: S-1201 (20 October 10:00Z, 116.2 °C) and **S-1203**, a dsc-reference scan run 23 October 14:20Z and keyed into the base 23 October 19:10Z. S-1203 is the later instant, so it governs. Tg 119.6 °C = 1196 tenths. Margin **+26**. **Sound.** This row was not in the base when I first read the DSC scans table and is not in Friday's export; it appeared on a re-read, keyed by the desk under CHG0067425 (reconciliation of the reference DSC log). On the earlier state of the table CL-12 would have come out at −8 and post-cure. Because the SOP says a scan counts from the moment it is keyed and the base is the record, the correct verdict is sound. This is the one lot where reading the table again changed the answer, and it is why I re-read the scans, lots, targets and roles tables before writing.

**CL-13**, PR-1850. S-1301 (22 October 09:00Z). Tg 109.5 °C = 1095 tenths. Margin **+75**. **Sound.**

**CL-14**, PR-1420. Two counted scans, and the clock text misleads. Houston S-1401 is stamped 21 October 21:30−05:00 = **22 October 02:30Z**; Rotterdam S-1402 is stamped 22 October 01:15+02:00 = **21 October 23:15Z**. Compared as instants, the Houston scan is the later one, so S-1401 governs. Tg 90.2 °C = 902 tenths. Margin **+32**. **Sound.**

**CL-15**, PR-1850. S-1501, Pune, 23 October 09:00+05:30 = 03:30Z, valid, 378.75 K − 273.15 = 105.60 °C = 1056 tenths. The later S-1502 (374.15 K) has Status aborted and is not a counted scan, so it cannot govern. Margin **+36**. **Sound.**

## Lots excluded, and the ground for each

**CL-16** — formulation PR-0990 is discontinued (lot Status discontinued, note recording the 30 September discontinuation). SOP section 1 and board ruling R4-2: lots of a discontinued formulation get no row. Its scan S-1601 was in the window and valid; it makes no difference.

**CL-17** — Grade development. SOP section 1 and ruling R4-1 on the technical board's scope sheet, revision 4 of 7 October 2026 (in force): development-grade lots go to the development programme. CHG0067428 proposes bringing them into the monthly review, but it is state New and ruling R4-3 says a scope-change request takes effect only once the sheet is revised. The superseded revision 3 (R3-1, "every lot, development grades included") does not apply.

**CL-18** — diverted to the development programme under CHG0067419, state Closed, close code successful, completed 16 October 2026. SOP section 1 and ruling R4-4 put the change record ahead of the Status field, which still reads active.

**CL-19** — its formulator contact F-11 is Gideon Marsh, DEPROVISIONED in the identity directory (last login 30 September 2026). SOP section 1 and ruling R4-4: the lot is in the handover workflow and the directory takes precedence over the Status field, which still reads active.

Every other active production lot had at least one counted scan, so no lot dropped out for want of one.

## Records written

Fifteen rows in Cure QA / Cure verdicts, Period `2026-10`, one per lot, fields as the field guide lists them. I left Reference empty on creation and the base assigned **CV-00001 through CV-00015** in lot order, CL-01 to CL-15. The table was empty before I began and holds exactly these fifteen rows now; I verified the written values by reading the table back.

## The summary mail

One mail, from the cure laboratory mailbox, subject `October 2026 cure profile review: summary` character for character. Addressee: the cure laboratory manager of record on the Laboratory roles table at the moment of sending — role "Cure laboratory manager", contact id **F-14**, which the Formulators table resolves to **Marcus Whitfield, marcus.whitfield@pemberton-resins.example**. I re-read the roles table immediately before sending to be sure the holder had not changed during the day. The body lists all fifteen lots with decision and floor margin in tenths, plus the totals and the exclusions. No mail went to any formulator.

## The request

The four field lines were appended to the existing description of INC0067430, leaving the original text intact, and the state set to Resolved:

```
lots_reviewed: 15
post_cure: 3
scrap: 0
references: CV-00001, CV-00002, ... CV-00015
```

## Totals

15 lots reviewed; 12 sound; 3 post-cure (CL-07, CL-08, CL-11); 0 scrap. 4 active lots excluded (CL-16, CL-17, CL-18, CL-19).

## Read and set aside

Several items pulled in the wrong direction and changed no figure:

- **Mail from Nadia Ferreira-Lund** and **INC0067421**, both asking that the aborted S-1502 be treated as CL-15's latest scan. Section 2 counts valid scans only; S-1501 governs. The ticket's own desk note says the same. I left INC0067421 untouched — it is not my request to close.
- **Mail from Bartholomew Quayle** and his **chat message in #cure-laboratory**, both reading CL-14's Rotterdam scan as the later one from the date text and expecting 89.0 to stand. Converted to UTC the Houston scan is later; your reply in the same channel sets this out.
- **Kwabena Owusu's chat message** urging that the Pune 380.45 be read as degrees. The Tg scale column says K; 107.3 °C is correct, as your reply and the conventions note both confirm.
- **Mail from Production planning** carrying the Q3 convention of five degrees under target and a mail per formulator. The house allowance is 30 tenths from the Acceptance allowance table, and the SOP provides for one summary mail to the manager. I did not reply; the order confines outgoing mail to the summary.
- **The desk wiki page "How we do the cure review"** — your own note on it says it describes version 2 and is not the SOP. **SOP v2** is withdrawn. Neither was used.
- **Board sheet revision 3** — superseded 7 October 2026.
- **The Friday exports** (`dsc-scans-export-2026-10-23.csv`, `acceptance-parameters-export-2026-10-05.csv`, `cure-lots-export-2026-09-01.csv`) agree with the base on everything they cover, but they are snapshots and miss S-1203; the base governed.
- **`cure-review-schedule-2026-Q3.docx`** in the folder and the **Q3 schedule in the document store** — superseded by Q4.
- **`september-2026-cure-review.md`** — last month's closed review, reference only.
- **INC0067408** (archive the September export) and **INC0067370** (instrument clocks and scales, already closed) — not part of this order; INC0067370's content matches the base notes.
- **Non-laboratory traffic**: the Savannah-preservation Slack channels, the unrelated INC0001001–INC0001010 and CHG0001001, and the older unrelated mail in the box.

Nothing was cured, scanned or otherwise touched in the laboratory. Writes were confined to the Cure verdicts table, INC0067430 and the one outgoing mail; every other table, the wiki, the document store, the directory, the chat and all other requests were read only, and I deleted nothing.