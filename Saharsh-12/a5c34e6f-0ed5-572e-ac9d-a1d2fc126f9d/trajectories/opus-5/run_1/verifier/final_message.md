The run is complete. Here is my account.

## What governed the work

I worked to the **QC policy v4** on the group wiki, in force since 1 August 2026, which is the top of the authority ranking you set. Below it I took the **current reanalysis schedule** in the document store (`reanalysis-schedule-2025-26.md`) for the pool and the decision factors, and below that the base itself for stakes, surveys, tolerances and observers.

The **close instant is 2026-10-01T00:00:00Z**, the start of the confirmed "Balance year close 2025/26" event on the field programme calendar (CHG0107660). The provisional 15 September booking on the same calendar is marked superseded and I ignored it; that distinction matters, because it is the difference between reviewing eleven stakes and reviewing almost none.

The **tolerances** came from the Band tolerances table in the base: B1 expects 320 cm w.e. with a 30 cm tolerance and a 60 h cap, B2 expects 230 cm with 25 cm and 90 h, B3 expects 150 cm with 20 cm and 70 h. The 5 October export in the data folder happens to agree, but I read the base, not the snapshot. The **pool is 320 hours**, from the current schedule; factors retained 1, provisional 2, struck 3.

## Stake by stake

Every governing survey below is the latest *complete* survey whose instant, converted to UTC, falls before the close. Ablation is the lowering read in its own unit, times density over a thousand, rounded half up; deviation is the absolute gap from the band's expectation.

**MB-01** (B1), survey SV-0101 at 2026-09-28T14:00Z: 3.76 m is 376 cm, times 0.900 gives 338.4, so **338 cm w.e.**, deviation **18**, inside the 30 cm tolerance — **retained**, **9 h**.

**MB-02** (B1), SV-0201 at 2026-09-28T15:10Z: this is the row typed in centimetres, 395 cm, not metres. Times 0.900 gives 355.5, half up to **356 cm w.e.**, deviation **36** — above 30 but not past 60, so **provisional**, **38 h**.

**MB-03** (B2), SV-0301: 205 cm times 0.900 is 184.5, half up to **185**, deviation **45** against a 25 cm tolerance, under the 50 cm double — **provisional**, **48 h**.

**MB-04** (B2), SV-0401: 270 cm times 0.900 is exactly **243**, deviation **13** — **retained**, **7 h**.

**MB-05** (B3), SV-0501: this is the one with its own density, 870 from the September core. 179 cm times 0.870 is 155.73, so **156**, deviation **6** — **retained**, **3 h**.

**MB-06** (B1), SV-0601 stamped 2026-09-26T13:00+02:00, which is 11:00Z: 309 cm times 0.900 is 278.1, so **278**, deviation **42** — **provisional**, **45 h**.

**MB-07** (B2), SV-0701 stamped 2026-09-20T12:00+02:00 = 10:00Z, the mid-September visit and the only complete survey this stake has: 210 cm times 0.900 is **189**, deviation **41** — **provisional**, **44 h**.

**MB-08** (B2), **SV-0802** governs. Its stamp reads 2026-10-01T01:30+02:00, which looks like October but converts to **2026-09-30T23:30Z** — half an hour *inside* the balance year, and later than SV-0801's 2026-09-22T08:00Z. So the October-looking record counts and the September one does not govern. 312 cm times 0.900 is 280.8, so **281**, deviation **51**, just past twice the 25 cm tolerance — **struck**, **81 h**. This single stake carries a quarter of the pool, and had I read the stamp as local wall-clock text I would have dropped it and changed every other stake's hours.

**MB-09** (B3), SV-0901 at 09:00Z: 133 cm times 0.900 is 119.7, so **120**, deviation **30**, above 20 but within 40 — **provisional**, **32 h**.

**MB-10** (B1), **SV-1001** governs, at 2026-09-27T17:00Z. The later SV-1002 is stamped 2026-09-30T22:30−02:00, which converts to **2026-10-01T00:30Z** — at or after the close, so it belongs to balance year 2026/27. 346 cm times 0.900 is 311.4, so **311**, deviation **9** — **retained**, **5 h**. MB-08 and MB-10 are mirror images: the Breivatn stamp looks like next year and is not, the Qassit stamp looks like this year and is not.

**MB-11** (B3), **SV-1101** governs at 2026-09-28T18:00Z. SV-1102 is later but its Status is `partial` — the reading only covers the exposed length to the bend — and only complete surveys count. 150 cm times 0.900 is exactly **135**, deviation **15** — **retained**, **8 h**.

## The hours

The weights (deviation times factor) sum to 602 across the eleven stakes, MB-08 alone contributing 153. Spreading 320 hours pro rata gives a largest raw share of 81.3 hours to MB-08 against its 90 h B2 cap, so **no stake reached its cap and no excess needed re-spreading**. Rounding to whole hours by largest remainder added one hour each to MB-11, MB-04, MB-09, MB-03, MB-10, MB-06 and MB-07, and the eleven rows sum to exactly **320**.

## What I left out, and on whose authority

Four stakes got no row. **MB-12** is Status `lost` — both policy §1 and the committee's ruling R2-2 say a lost stake gets no row, and its only survey is partial with the note "stake not found" in any case. **MB-13** was relocated under **CHG0107702**, closed complete on 14 August; the change record outranks the Status field, and the relocated stake starts a new series in 2026/27. **MB-14**'s observer, contact C-12 Torvald Brekke, is **DEPROVISIONED** in the identity directory, which also outranks Status; the stake sits in the handover workflow. **MB-15** is band ACC, under the snow-pit programme by the committee's scope sheet **revision 2, ruling R2-1**; it also has no row on the Band tolerances table at all. Change request **CHG0107724**, which proposes bringing the accumulation stakes into the QC, is still `New` and unapproved, and ruling R2-3 says a proposed scope change takes effect only once the sheet is revised — so it changed nothing.

## The summary mail — please note this

The field guide and policy §6 both say the summary goes to the Observer contact of the **index stake at the moment of sending**. When I began, MB-01 carried C-01, you. When I re-read the Stakes table immediately before sending, MB-01 had been changed to **C-13, Liv Aasheim**, with the note "Observer of record per the November observer list." Following your own instruction to use whatever the table says at the moment of sending, the mail went to **liv.aasheim@marchbank-glaciology.example**, not to you, under the exact subject *Balance year 2025/26 stake QC: season summary*. Liv's account is active in the directory. I did not copy you, because the guide specifies one mail to one recipient — so you may want to know the summary is sitting in Liv's inbox rather than yours.

## The request

I appended the four lines to INC0107731 exactly as printed — `stakes_reviewed: 11`, `provisional: 5`, `struck: 1`, and the references `SQC-00001` through `SQC-00011` comma separated — leaving the original text intact above them, and moved the request to Resolved (state 6).

## Totals

Eleven stakes reviewed: **5 retained** (MB-01, MB-04, MB-05, MB-10, MB-11), **5 provisional** (MB-02, MB-03, MB-06, MB-07, MB-09), **1 struck** (MB-08). **320 reanalysis hours** allotted, matching the pool exactly. Rows SQC-00001 to SQC-00011, Reference left blank on creation and filled by the base as the base notes describe.

## Read and set aside

In the data folder I read but did not use: the two **exports** (stakes of 1 August, surveys of 6 November) — the 1 August stakes export still shows MB-01 under C-01 and MB-14 under an observer since departed, which is exactly why a snapshot is not the record; the **band tolerances export**, consistent with the base but still a snapshot; **last season's closed QC** (twelve stakes, 120 hours, policy v3) and the **2024/25 schedule .docx**, both superseded; the **desk notes**, which are consistent with the policy; and `CREDITS.txt` and `README.md`. The **field guide** and the **committee scope sheet** I did rely on, for format and for scope respectively.

On the wiki I read and set aside **policy v3 (withdrawn)** and the desk page **"How we do the stake QC"**, which still describes v3 and carries Ingrid's own note that it is not the policy. Had I followed either, I would have taken the newest survey regardless of status, applied a flat 40 cm tolerance with no provisional class, read 395 as metres, and split the hours evenly over struck stakes — essentially every figure above would be wrong.

In the service desk I read **INC0107725** (the request to count SV-1002 for MB-10), **INC0107690** (archiving last year's export, not this job), **INC0107640** (closed, camp logger clocks, which corroborates the offsets) and the change requests noted above. In the chat, the `#stake-network` thread: Aputsiaq's belief that the close was midnight on the 30th at camp time, and Eyvind's claim that the tolerance is forty centimetres for everyone and that 395 must mean 3.95 m — both answered on the record by Ingrid, and both contrary to the policy, so neither moved a figure. The `#general` cold-room message and the whole unrelated SHPA workspace I disregarded.

In the mailbox I read but set aside Aputsiaq's mail asking that SV-1002 be treated as season-end (it converts to 00:30Z, after the close), Ragnar's mail preferring the tilted 30 September reading at MB-11 (partial, so it cannot count), and Programme planning's mail still carrying the 2024/25 pool of 120 hours split evenly (superseded by the current schedule's 320-hour pro-rata pool). The older SHPA mail is unrelated. I left every message unread and unmodified.

The issue tracker, helpdesk, pager, monitoring tool, task boards, e-signature service and notes app held nothing for this job and I did not touch them. Nothing outside the eleven Stake results rows, INC0107731 and the one outgoing mail was written, and nothing anywhere was deleted. No stake was visited, moved or re-read — this was a records review throughout.