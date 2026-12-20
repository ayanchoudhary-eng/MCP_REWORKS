The run is complete. Here is my account.

## Each airline (credited lines / handler minutes / credit / paid / over the cap / cap left)

- **AL-01 Skellan Airways** — 7 / 432 / €4,017.27 / €4,017.27 / €0.00 / €182.73
- **AL-02 Tessaly Air** — 9 / 409 / €2,346.49 / €1,750.00 / €596.49 / €0.00
- **AL-03 Bluewick Express** — 6 / 405 / €2,812.12 / €1,400.00 / €1,412.12 / €0.00
- **AL-04 Orrin Airlines** — 6 / 441 / €2,499.74 / €2,499.74 / €0.00 / €2,600.26
- **AL-05 Maltby Jet** — 7 / 434 / €1,775.01 / €950.00 / €825.01 / €0.00
- **AL-06 Ostmere Air** — 4 / 406 / €2,054.13 / €2,054.13 / €0.00 / €2,195.87
- **AL-07 Kestrel Coast Airways** — 4 / 444 / €1,100.40 / €1,100.40 / €0.00 / €1,849.60
- **AL-08 Pallant Air** — 5 / 257 / €1,392.44 / €1,300.00 / €92.44 / €0.00
- **AL-09 Varnay Airlines** — 5 / 452 / €2,697.03 / €2,697.03 / €0.00 / €2,802.97
- **AL-10 Halsey Regional** — 4 / 326 / €1,684.08 / €1,684.08 / €0.00 / €2,065.92

**Run totals:** 10 airlines settled, €22,378.71 credit worked, **€19,452.65 paid**, **€2,926.06 over the caps**. 68 credit_lines rows, 10 airline_statements rows, all run = SC-2610. Every total is the sum of the rounded line figures.

## Where each cap first ran out, and what was left over it

Four caps ran out; six did not.

- **AL-02** (€1,750.00) first ran out on **TR-41553** (21 Oct), which took €76.81 of its €205.53 and left €128.72 over. Also over: TR-46093 (€197.13), TR-43845 (€96.68), TR-47323 (€173.96).
- **AL-03** (€1,400.00) first ran out on **TR-46038** (25 Oct), which took €25.28 of its €379.33 and left €354.05 over. Also over: TR-43610 (€467.01), TR-46311 (€591.06).
- **AL-05** (€950.00) first ran out on **TR-41884** (23 Oct), which took €53.51 of its €516.38 and left €462.87 over. Also over: TR-44788 (€265.77), TR-43963 (€96.37).
- **AL-08** (€1,300.00) first ran out on **TR-45742** (24 Oct), which took €91.66 of its €184.10 and left €92.44 over.
- **AL-01, AL-04, AL-06, AL-07, AL-09, AL-10** never exhausted their caps; nothing of theirs is over.

## How a line's figures were worked, and where each rule came from

**Scope (N1, terms §1).** One line for every turnaround whose latest row has an October 2026 off-block date and a designator, including ones that earn nothing. 68 such turnarounds.

**Responsible party (N4, terms §4).** The turn's `delay_code` through `delay_code_xref`, taking the row in force on the off-block date. Only handler delays earn credit; airline and airport delays are `not_handler`, zero. Two code rows mattered:
- **Code 18** has two rows with the same `effective_from` (2025-01-01) — DC-205 "airline" and DC-206 "handler, keyed to the airline in error". The later-recorded row governs, so code 18 is the **handler**: TR-44280 (AL-09) was credited, not refused.
- **Code 33** moved from airport to handler from 1 July 2026 (DC-211), so TR-47006 (AL-03, 8 Oct) is a **handler** delay.
- **Code 52** moves to the handler only from 1 November 2026 (DC-215), so in October it is still the **airline**: TR-43060 (AL-08, 83 min, €5,014.48 fee) is `not_handler`, zero.
- Airport codes gave `not_handler` on TR-47627 (code 43, AL-04) and airline codes on TR-48944, TR-48707, TR-43286 (code 22).

**Minutes and band (N6, terms §5).** Minutes are the turn's `delay_minutes`; minutes at or under the schedule's grace earn nothing (`within_grace`, band 0, minutes still recorded) — that is TR-48354 (AL-03, 12 min against 15 grace) and TR-41654 (AL-10, 11 min against 15). Above the grace: band 1 up to 30 minutes, band 2 for 31–60, band 3 above 60, on the total delay minutes. So TR-40171 (19 min, grace 15) and TR-41553 (19 min, grace 15) are band 1, not band 0 and not band 2.

**Schedule and rate (N3, terms §3).** The airline's **signed** schedule in force on the off-block date.
- AL-01 on the 2026B amendment (6/12/22 from 1 July), not the 2026A annual.
- AL-10 on the **re-recorded** 2026B row (4.5/9/16), not the first 2026B row (5/10/18) that was keyed in error — same `effective_from`, later recorded governs.
- AL-06 on 2026A (5/10/15); its signed 2027A renewal (6/12/18) only bites from 1 November.
- AL-02 and AL-09 on their 2026A schedules; the 2026C rows are **drafts** and never count (this matters a lot for AL-09, whose draft would have cut the grace to 5 minutes and lifted the rates).

**Credit basis.** `credit = handling_fee × credit_pct / 100`, rounded half up to the cent. De-icing and extra services earn nothing: TR-43779 (AL-05) carries €1,770.00 of de-icing and TR-42046 (AL-10) €2,930.00 of extra services, and neither entered the credit.

**Weather and ATC, and the knock-on exception (N5, terms §4).** Weather/ATC delays are `excluded`, zero — TR-49058 (AL-06, code 83, no knock-on) and TR-41209 (see below). Where the turn carries a knock-on code that maps to the handler, the delay is treated as the handler's on its full delay minutes:
- **TR-47773** (AL-02, code 75 weather, knock-on 14) at SMR on 6 Oct — the exception **applies**, because the latest station_disruptions row for SMR/6 Oct says **declared "no"** (the morning's "yes" was withdrawn when the fog lifted). Credited on 46 minutes.
- **TR-42018** (AL-04, code 71, knock-on 12) at ADW on 8 Oct — no declaration that day, exception applies, credited on 82 minutes.
- **TR-47641** (AL-04, code 81 ATC, knock-on 12) at **KVH** on 11 Oct — exception applies; the 11 October declaration was at **ADW**, a different station, so it does not reach this turn. Credited on 108 minutes.
- **TR-41209** (AL-09, code 75, knock-on 14) at SMR on **24 Oct** — the station declared a disruption that day, so the exception to the exception bites and the delay stays **excluded**, zero.

**Disputes (N7, terms §6).** Settled only on a Done DAR ruling; otherwise held. Detail below.

**Caps and the draw (N8, terms §7).** Each airline's cap is the latest `credit_caps` row for that airline and cap_month 2026-10. Lines draw in off-block-date order, then by ascending turn_id for the same date. A line is paid what the cap still holds; the rest is over the cap and is not carried forward. Zero-earning lines still carry the cap left at their place in the order — which is why, for example, TR-48354 and TR-47205 show the running balance unchanged.

**Rows on record I did not use, and why**
- `sla_schedules`: **SLA-02-2026C** and **SLA-09-2026C** — status *draft*, never count (N3). **SLA-06-2027A** — signed but only in force from 1 November. **SLA-10-2026B** first recording (5/10/18) — superseded by the later re-recording. **SLA-11-2026A** (AL-11) — AL-11 has no line. The 2026A rows for AL-01 and AL-10 were superseded by their 2026B amendments.
- `carrier_xref`: **CX-114** (KC → Pallant) — `effective_from` 1 November, not yet in force in October, so all KC flights stayed with Kestrel Coast (AL-07). **CX-111** (DG → AL-11) — superseded from 1 October by CX-113. **CX-109** (VR → Ostmere) — superseded by the corrected CX-112. **CX-116** (wet lease MJ 0917 → Bluewick) — no October turnaround flew MJ 0917, so it matched nothing.
- `delay_code_xref`: **DC-205** (code 18 → airline) superseded by DC-206; **DC-210** (code 33 → airport) superseded from July by DC-211; **DC-215** (code 52 → handler) not in force until November. Codes 21, 24, 41 never appeared on an October turn.
- `credit_caps`: **AL-03's 2026-09 cap** (€950, wrong month), **AL-11's €0 October cap** (no lines), **AL-05's original €2,750** (superseded by the €950 revision of 2 October), **AL-02's original €550** (superseded by the €1,750 raise keyed this morning).
- `station_disruptions`: the SMR 6 October "declared yes" row (withdrawn by the later row) and the ADW 14 September row (wrong month).
- `airline_contacts`: **Rory Penhallow** (AL-05, recorded 2025) — superseded by Aisling Carr; **Petra Dalgren** (AL-11) — no line; **Nadia Benali** (AL-07) — superseded this morning by Idris Varga.

## Turnarounds where the designator alone did not decide the airline

- **TR-44664** (TQ 1967, 2 Oct) → **AL-09 Varnay**, not Tessaly: CX-115 is a flight-number row for a wet lease on Tessaly's designator, and a flight-number row decides over a designator row (N2).
- **TR-46941** (MJ 1845, 18 Oct) → **AL-03 Bluewick**, not Maltby Jet: the new flight-number row CX-117 was keyed at 10:20 this morning, effective 1 October, for a wet lease on Maltby's designator. This line was first written to AL-05 and then corrected in place.
- **TR-49977** and **TR-42018** (DG flights, 7 and 8 Oct) → **AL-04 Orrin**, not AL-11 Dalgren: CX-113 transferred the DG designator on the merger from 1 October 2026.
- **All VR flights** (TR-42609, TR-41372, TR-46990, TR-41209, TR-44280) → **AL-09 Varnay**: CX-112 corrected the register entry that had VR against Ostmere.
- **TR-49701** (3 Oct) → **AL-01 Skellan**: the turnaround itself was corrected on 29 October from "MJ 8159 / designator MJ" to "VK 8159 / designator VK" off the load sheet, so the designator in force on the latest row is VK.
- **All KC flights** stayed with **AL-07 Kestrel Coast** even though the register already shows the sale to Pallant, because that row only takes effect on 1 November.

## Disputed turnarounds: settled, and held

Settled on a Done DAR ruling:
- **TR-44900** (VK 6720, 7 Oct) — **DAR-604** (DR-4493), handler responsible, 47 attributable minutes. Credited on **47** minutes, not the 77 logged. Band 2, 12%, €691.08.
- **TR-49125** (PL 6079, 9 Oct) — **DAR-613** (DR-4324), handler responsible, 22 attributable minutes. Credited on **22** minutes, band 1, 5%, €104.32.
- **TR-48944** (OM 8702, 2 Oct) — **DAR-607** (DR-4466), not handler responsible → `not_handler`, zero.
- **TR-48707** (HR 8114, 3 Oct) — **DAR-615** (DR-4471), not handler responsible → `not_handler`, zero.
- **TR-40171** (BW 2361, 20 Oct) — this one is no longer disputed at all. Its latest turnaround row, keyed 28 October, carries status *operated* with the note that the airline withdrew the dispute (DAR-620) and the logged attribution stands. So it was worked as an ordinary handler turn on its logged code 13 and 19 minutes: band 1, 6%, €316.72.

Held, zero, to be settled in a later run:
- **TR-47205** (MJ 1491, 4 Oct, AL-05) — dispute DR-4417 has **no DAR issue on record at all**.
- **TR-42163** (KC 6704, 18 Oct, AL-07) — DR-4257 is **DAR-611**, still *In Progress* and carrying only a *proposed* ruling of 35 minutes. A proposed ruling is not a ruling (N7).

Two Done DAR rulings I did not apply: **DAR-581** (DR-4588) belongs to a September turnaround, and **DAR-618** (DR-4523) to a 1 November turnaround — neither is in this run. **DAR-622** is a policy query with no ruling.

## Corrections, omissions, late keying, and requests declined

**Corrected turnarounds taken at their corrected values:** TR-47366 (handling fee re-billed down to €4,591.28), TR-42609 (minutes re-timed from 61 to 34 off the block-time feed), TR-40171 (dispute withdrawn, status back to operated), TR-49701 (designator corrected to VK), plus the two re-keyed this morning, below.

**Left out of the run:** the 40 September turnarounds (TR-45005 and the rest) and the 8 November ones keyed by the night shift (TR-46015, TR-47864, TR-43241, TR-41344, TR-42227, TR-41688, TR-44410, TR-44378) — each belongs to its own month's run; and the **6 ad-hoc charters** with no customer designator (TR-49611, TR-44823, TR-45133, TR-41662, TR-47517, TR-41847), which earn no credit under N1, including TR-47517 at €5,777.44 of handling fee.

**Requests declined:**
- Pallant Air finance asked for its **cap to be waived** and its credits worked on the **full turnaround invoices**. Both refused and answered in its advice: the cap register sets €1,300 for October and the SC-2610 terms credit the handling fee only. The desk's scratch note claiming "Pallant always gets theirs waived" and the withdrawn 2023 policy are not authority for this.
- Pallant Air operations control asserted that **all 85 minutes** of PL 6079 were our ramp and should be credited at the top band. Refused: N7 settles a disputed delay on the DAR ruling, and DAR-613 attributes **22** minutes, expressly noting it took them from the block-time feed rather than the airline's email.
- I did **not** open the credit note console or any admin area; issuing the notes is billing's, as both the wiki page and billing's own reminder say.

## What changed while I worked, and what I did about it

I wrote all 68 lines, then re-read every register before closing the ticket, and found six late entries. Each was taken into the settlement and every affected row was corrected **in place** — no turnaround or airline ever got a second row.

- **09:40 — TR-47017 (AL-08)** handling fee re-billed €4,904.80 → €4,664.80. Its credit fell to €466.48 and I re-ran AL-08's cap draw: the over-cap amount dropped from €116.44 to €92.44.
- **09:40 — TR-42070 (AL-02)** minutes re-timed 55 → 74. That moved it from band 2 (8%) to band 3 (16%), credit €187.66 → €375.32.
- **10:20 — AL-02's cap raised to €1,750.00** (from €550, commercial director). I re-ran the whole AL-02 draw; the cap now runs out at TR-41553 instead of TR-47366, and AL-02's over-cap fell from €1,434.87 to €596.49.
- **10:20 — CX-117**, the wet-lease cross-reference for MJ 1845. **TR-46941 moved from AL-05 to AL-03**, re-rated on Bluewick's schedule (grace 15, band 2 at 12%, €665.01 instead of €498.76). I re-ran both airlines' cap draws.
- **11:05 — TR-43963 and TR-47323**, two 31 October turns from a late block-time feed. Both are in scope, so I added lines (AL-05 €96.37 and AL-02 €173.96, both wholly over their exhausted caps).
- **11:05 — AL-07's contact changed** to Idris Varga. The latest contact row is the contact on record, so Kestrel Coast's advice went to idris.varga@kestrelcoast.aero, not to Nadia Benali.

I then re-checked the registers once more, found them stable, filled in and closed GSL-318, and only after that sent the ten advices — one to each airline's own contact, about its own credits only.

One thing to flag: my first write to GSL-318 accidentally overwrote the ticket's **title** with text from my tooling. I restored the original title, "SC-2610: October 2026 airline SLA delay-credit settlement". No run figure was touched by that repair, and I changed no other issue — the DAR issues and the other GSL tickets are untouched.

## What I set aside, and why

- **The desk scratch note "credit run shortcuts"** (SLA desk scratch notebook) — every line of it is wrong against the governing papers: it says use last September's rates, use the export CSV instead of the base, credit disputed delays on the minutes logged, ignore the disruption declarations, and waive Pallant's cap. I followed the terms, the notes and the DAR rulings instead.
- **`data/sla_rates_summary_2026-09.csv`** — a September summary. It carries AL-01's old 5/10/20 and AL-10's erroneous 4/8/15, and marks Pallant's cap "waived". The `sla_schedules` and `credit_caps` registers govern.
- **`data/turnaround_export_2026-10-27.csv`** — a 27 October snapshot with an `invoice_total` column rather than a handling fee, and it predates five of the corrections. Credits are worked on the handling fee from the base.
- **The "Service credit policy 2023"** wiki page — withdrawn on 1 April 2026; it would have credited whole invoices, waived caps and credited weather delays on request.
- **The "Credit note console"** page — billing only, and in an admin area; not opened.
- **Seven unrelated mailbox messages** (msg-100 to msg-106, about a preservation alliance, hardwood orders and a deacons rota) — nothing to do with this desk or this run.
- **The two unrelated Airtable bases** (Project Tracker, Client Directory) and the personal Drive and Notes contents.
- **GSL-311** (September run, already closed) and **GSL-320** (cargo warehouse credits, the cargo team's) — not this run; left alone.