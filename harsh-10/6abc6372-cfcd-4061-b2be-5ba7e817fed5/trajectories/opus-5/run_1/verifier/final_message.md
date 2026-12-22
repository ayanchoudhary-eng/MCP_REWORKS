All three writes are done. Here's the write-up.

## What I applied, and where it came from

**Policy** — "Bid latency budget policy, version 5", SERVING space on the ad serving wiki, in force from 1 July 2026. **Window start** 2026-10-05T00:00:00Z and the **420-hour pool** with **ruling factors serve 1 / throttle 2 / demote 3** come from `latency-review-schedule-2026-Q4.md` in the document store. **Cut-off** is 2026-10-16T00:00:00Z, the start of "Latency sample cut-off, October review (confirmed)" on the serving calendar in UTC. **Tier figures** from the Latency budgets table in the base: A 100 / 180 / 50, B 150 / 260 / 45, C 220 / 350 / 40.

## The 18 rulings

| Model | Sample | p99 | Ruling | Hrs | Why |
|---|---|---|---|---|---|
| BM-01 | LS-0101 | 84 | serve | 33 | only counted sample; ≤ 100 |
| BM-02 | LS-0201 | 96 | serve | 31 | Frankfurt 0.096 s → 96 ms; ends 07:00Z |
| BM-03 | LS-0301 | 92 | serve | 29 | only counted sample |
| BM-04 | LS-0401 | 134 | throttle | 50 | Ashburn → 13:00Z; over 100, under 180; **at tier A cap** |
| BM-05 | LS-0501 | 188 | demote | 50 | above the 180 demote line; **at tier A cap** |
| BM-06 | LS-0601 | 176 | throttle | 43 | LS-0602 (92 ms) ends 2026-10-16T**00:30Z** — at/after cut-off |
| BM-07 | LS-0701 | 128 | serve | 18 | ≤ 150 |
| BM-08 | LS-0801 | 146 | serve | 16 | 0.146 s → 146 ms, under 150 |
| BM-09 | LS-0901 | 143 | serve | 14 | ≤ 150 |
| BM-10 | LS-1001 | 231 | throttle | 25 | LS-1000 is **truncated**; over 150, under 260 |
| BM-11 | LS-1101 | 274 | demote | 33 | Ashburn → 13:00Z; above 260 |
| BM-12 | LS-1201 | 149 | serve | 15 | ends 2026-10-15T**23:30Z**, inside; later than LS-1200 |
| BM-13 | LS-1301 | 164 | serve | 9 | ≤ 220 |
| BM-14 | LS-1401 | 207 | serve | 8 | ≤ 220 |
| BM-15 | LS-1501 | 238 | throttle | 14 | 0.238 s → 238 ms, over 220 |
| BM-16 | LS-1601 | 362 | demote | 20 | above 350 |
| BM-17 | LS-1701 | 199 | serve | 6 | ≤ 220 |
| BM-18 | LS-1801 | 200 | serve | 6 | 0.2 s → 200 ms, under 220 |

The two Ashburn/Frankfurt samples either side of midnight are the whole point of the cut-off rule: BM-06's LS-0602 *reads* "the 15th" but is 00:30Z on the 16th, so it's out; BM-12's LS-1201 *reads* "the 16th" but is 23:30Z on the 15th, so it's in.

**Hours:** weight = daily requests × factor, pro rata over 420. BM-05 blew its cap first (91.2 → 50), re-spread put BM-04 over (50.5 → 50), re-spread again settled everyone else. Whole hours by largest remainder, summing to exactly 420.

## Skipped, and why

- **BM-00** — programme row, not a model.
- **BM-19** — retired in the base. (The 1 Oct export still shows it live; the base is the record.)
- **BM-20** — withdrawn from the October review under **CHG0133431**, closed complete 13 Oct. The change record beats the `live` Status field.
- **BM-21** — owner of record SV-17 (Carys Llewellyn) is **DEPROVISIONED** in the identity directory; parked for reassignment.
- **BM-22** — partner-hosted; board scope sheet **rev 3** ruling B3-1 keeps it under the partner agreement. CHG0133440 would change that but is still New/unapproved, and B3-3 says a scope change only bites once the sheet is revised.
- **BM-23** — no counted sample: LS-2300 truncated, LS-2301 ends 03:00Z on the 16th, past cut-off.

## Totals and delivery

18 reviewed — **11 serve, 4 throttle, 3 demote**, **420 hours** allocated, references **LBR-00001 … LBR-00018**.

**One thing to flag:** the summary went to **Ezekiel Obuya, ezekiel.obuya@bellmont-ads.example**. Your brief said BM-00 → Owner contact, and when I first read the table that was SV-19 (Gwendolyn Marsh). I re-read the programme row immediately before sending, as §6 requires ("at the moment of sending"), and it had been updated to **SV-20** with the note "Owner contact per the October owner list." So SV-20 is the lead of record and got the mail. Worth confirming that change was intended.

INC0133450 has the six lines appended and is **Resolved**.

## Read and deliberately set aside

- **Wiki:** policy v4 (withdrawn) and "How we do the latency review" — the desk page carries your own note saying it describes v4. Both would have given one 200 ms budget for all tiers, newest-sample-by-date-text, equal splits and a mail per owner.
- **Folder:** Q3 schedule (300-hour pool, equal split, caps 25/20/15, mail per owner — superseded 1 Oct); September review (reference only); scope sheet **rev 2** (greyed, superseded — it would have pulled BM-22 in); the three CSV exports (snapshots, all agreeing with the base except BM-19's status, where the base wins); `figure-conventions.md` (informational, consistent with §3).
- **Desk:** INC0133442 asking for the truncated LS-1000 — policy counts complete samples only. CHG0133440 — not approved, sheet not revised.
- **Chat:** Omar's "the unit column is decoration" and Daniel's "ended the 15th local so it's in" — both answered in-channel by you, both wrong under §2–3.
- **Mailbox:** Daniel Kim (take LS-0602), Omar Siddiqui (Frankfurt units), Jakob Lindqvist (use the truncated LS-1000), Serving planning (Q3 shape) — owner requests for kinder numbers, all background. The unrelated SHPA mail I ignored.

No model was retrained, redeployed or re-routed; nothing outside the three writes was modified, and I left every read record untouched (including the unread flags on those mails).