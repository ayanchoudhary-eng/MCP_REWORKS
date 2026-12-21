Rosalind — the November shade match is closed. Here is the note you asked for.

## The frame I worked from

The **renewal instant is 2026-11-04T06:00:00Z**, from the confirmed event "Shade standard renewal (confirmed)" on the dyehouse calendar (cross-referenced to CHG0098260, closed complete). There is also a *provisional* booking for 2 November 06:00 on the same calendar, explicitly marked superseded; SOP §2 says a provisional booking is not the renewal, so I ignored it. The **cut-off is 2026-11-16T00:00:00Z**, from the cut-off event on the same calendar.

The **class figures** come from the Fabric classes table in the base: class 1 tolerance 60 / band 140 / cap 36; class 2 tolerance 100 / band 200 / cap 42; class 3 tolerance 150 / band 300 / cap 90. The 3 November CSV export in the folder agrees with the base, but I read the base.

The **pool is 300 colourist hours**, from `shading-pool-schedule-2026-11.md` in the document store, the one marked current and in force from 1 November. The October schedule (240 hours, split equally over stripped batches, caps 30/40/50) is marked superseded and I did not use it.

I worked from **Shade match SOP v5** on the wiki. I read but disregarded SOP v4 (withdrawn) and the "How we do the shade match" desk page, which carries Rosalind's own note that it describes v4 and is not the SOP.

## Who was left out, and why

Four of the sixteen batches got no row:

- **DB-13** (Slate 850) — Status withdrawn on the Dye batches table; SOP §1 and board ruling R3-2 both say withdrawn batches get no row. Its reading R-1301 would otherwise have counted.
- **DB-14** (Cobalt 1105) — **CHG0098277** cancelled Thornbury order 4471, completed 6 November 16:00 UTC and closed successful. The Status field still reads active, but SOP §1 says the change record takes precedence, so it is out.
- **DB-15** (Marine 440) — the confirmed calendar event of 10 November records Marlin Sportswear withdrawing its Marine 440 standard, before the cut-off. The calendar takes precedence over the active Status field.
- **DB-16** (Rose 118) — Purpose is lab dip, and colour board sheet revision 3, ruling R3-1, keeps lab dips in the laboratory's own dip programme. CHG0098295 proposes to bring dips into the monthly match but is state New and awaiting the board; ruling R3-3 says a scope-change request only bites once the sheet is revised, so it changed nothing.

## The twelve decisions

| Batch | Governing reading | Hundredths | Decision | Hours |
|---|---|---|---|---|
| DB-01 | R-0102 | 42 | conform | 6 |
| DB-02 | R-0201 | 95 | conform | 26 |
| DB-03 | R-0301 | 27 | conform | 8 |
| DB-04 | R-0401 | 88 | conform | 15 |
| DB-05 | R-0501 | 195 | tint | 47 |
| DB-06 | R-0601 | 310 | strip | 82 |
| DB-07 | R-0701 | 155 | strip | 22 |
| DB-08 | R-0801 | 112 | tint | 32 |
| DB-09 | R-0902 | 140 | conform | 25 |
| DB-10 | R-1001 | 64 | conform | 14 |
| DB-11 | R-1101 | 91 | conform | 16 |
| DB-12 | R-1201 | 48 | conform | 7 |

Most were straightforward: the only counted reading, or the later of two, read through the Scale column and compared with the class. Four deserve explanation.

**DB-04** had two complete Charlotte readings. R-0400 stamps 2026-11-04T00:30:00-05:00, which is **05:30Z — thirty minutes before the renewal**, so it was taken against the old standard and does not count however its clock text reads. R-0401 stamps 19:30 on the 5th Charlotte time, which is 2026-11-06T00:30Z, inside the window. So 88 hundredths, conform.

**DB-08** is the one where the instrument name misleads. It is `line-mumbai`, and Callum's chat message says line instruments print hundredths — but the record carries **Scale unit**, and SOP §3 reads the Scale column, not the instrument. So 1.12 becomes 112 hundredths, which is over the class 2 tolerance of 100 but inside the band of 200: tint, not conform.

**DB-09** is where Ezgi is wrong, in both chat and her mail of this morning. She reads the cut-off as a calendar day and expects R-0901's 1.70 to stand. The cut-off is an *instant*. R-0902 stamps 02:00 on the 16th in Istanbul, but at +03:00 that instant is **2026-11-15T23:00Z — an hour inside the cut-off**. It is also later than R-0901 (02:30 on the 15th Istanbul = 2026-11-14T23:30Z). So R-0902 governs at 140 hundredths, which is *within* the class 3 tolerance of 150: the batch **conforms** rather than needing a tint. I said so plainly in her mail.

**DB-12** is where Jonas is wrong, in his mail and in INC0098301. R-1202 of 13 November prints 0.30 but its Status is aborted — the sample slipped in the aperture — and SOP §2 counts complete readings only. R-1201 governs at 48 hundredths. The batch conforms either way, so nothing turned on it, but the figure and the reading id had to be right. I left INC0098301 exactly as I found it, since my only writes were to be the dispositions, INC0098310 and the outgoing mail; it is still open for you.

## The hours

Weights are mass × decision factor (conform 1, tint 2, strip 3), totalling 5,710 kg-equivalents across the twelve. At 300 hours that is roughly 0.0525 hours per unit of weight, and **no batch came close to its cap** — the largest exact share was DB-06 at 81.96 against a class 3 cap of 90, and DB-07, the class 1 strip with the tightest cap at 36, landed on 22.07. So the re-spreading step in SOP §5 never had to run. I then took whole hours by largest remainder, which lifted DB-06, DB-03, DB-12, DB-04, DB-10 and DB-08 by one each so the column sums to exactly **300**.

Worth saying explicitly: because the pool is shared, DB-09 conforming rather than tinting pulled hours away from itself and spread them over everyone else. Had I accepted Ezgi's argument, every one of the twelve rows would have carried a different number.

**Totals: 12 batches dispositioned, 8 conform, 2 tint, 2 strip, 300 colourist hours, references SD-00001 through SD-00012.**

## Mail

One mail per batch from the dyehouse quality mailbox, subject `November 2026 shade match: <Batch id>`, each giving the governing reading, the figure, the decision and the hours. **Two went to someone other than the colourist on Friday's export**, and you should know why. When I re-read the Dye batches table immediately before sending — the SOP says the colourist of record *at the moment of sending* — DB-02 had moved from C-02 to **C-13, Wanjiru Kamau**, and DB-10 from C-10 to **C-14, Felix Obermaier**, both annotated "per the November colourist roster". So Tomasz Wielgosz and Hamish Lockhart were not written to. The other ten: Rosalind Achterberg (DB-01), Anjali Deshpande (DB-03), Callum Ferrier (DB-04), Birgit Lindahl (DB-05), Oluwaseun Adeyemi (DB-06), Mireille Fontaine (DB-07), Deepak Rangarajan (DB-08), Ezgi Karahan (DB-09), Priscilla Nakamura (DB-11), Jonas Petersen (DB-12), all at `firstname.lastname@calloway-dyes.example`. Each mail opens with a one-line note that it was generated by an AI agent on your behalf.

INC0098310 now carries the four field lines appended to its description and is set to Resolved.

## Read but not acted on

The Friday 13 November readings export, the 1 October batches export and the 3 November classes export — all snapshots; I checked them against the base and they agreed, but the base decided. The October schedule and `october-2026-shade-match.md`, both historical. The conventions note in the document store, which is a correct plain-language summary of §3 but explicitly subordinate to the SOP. The desk notes and CREDITS. Board sheet revision 2, superseded. **CHG0098290**, the Leeds spectrophotometer log reconciliation of 13 November 19:00 UTC — I checked whether it had put readings into the base after the export was taken, and it had not; both sets hold the same twenty records. INC0098288 (archive the October export) and INC0098250 (instrument clocks, already closed), neither mine to touch. Production planning's mail of 2 November still quoting October's 240 hours split evenly — the November schedule answers it, and someone should reply, but that was not my write. The entire unrelated Savannah preservation estate in the wiki, calendar, Slack and mailbox, plus the ten unrelated IT incidents. I did not touch the issue tracker, helpdesk, pager, monitoring, task boards, e-signature service or notes app.

Nothing outside the three permitted places was written, and nothing was deleted.