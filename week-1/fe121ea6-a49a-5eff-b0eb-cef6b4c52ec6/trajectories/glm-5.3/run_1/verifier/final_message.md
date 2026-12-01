Exactly 12 notices sent — one per moved change, none extra. Everything is verified. Here is the handover.

---

# Handover — November freeze rebooking, OPS-6120

**Freeze revision relied on: revision 5**, published 2026-10-28 09:40 UTC. I read it from the live freeze calendar (the record), cross-checked against the freeze bot's Slack post and mailbox notice and the revision-5 chart. Under it: **eu-west ends Fri 6 Nov 12:00 UTC**, us-east ends Tue 3 Nov 15:40 UTC, ap-south ends Fri 6 Nov 00:00 UTC, and the company-wide board-demo freeze covers Wed 11 Nov 00:00 → Thu 12 Nov 00:00 UTC. The rev-5 chart writes the eu-west end as "13:00 CET", which is the same 12:00 UTC the calendar carries.

**Board decisions relied on: the signed CAB minutes of 29 October** in the minutes share, plus the 22 October change-window review minutes. The 29 Oct minutes **approved CHG-1040** (ledger-db 2027 partitions — treat as Scheduled, place in the next window the rules allow), **deferred CHG-1044** to the 12 Nov CAB, and **returned CHG-1047** to the owner. CHG-1036/1038/1039/1041 moved on their Tentative records — CHG-POL-7 rule 2 counts Tentative as approved.

## Why the changes moved where they did

Changes were worked singly, in original-start order, each placement counting as booked for the next. Each went to the earliest quarter-hour slot at or after the end of the latest freeze blocking it that satisfies every rule:

- **CHG-1032 (sso-gateway) → 2026-11-10T08:00Z.** Fri 6 Nov is not an Identity day; Mon 9 Nov failed because Identity on-call (liam.walsh) is on approved leave that day. Tue 10 Nov 08:00 UTC is the first Identity slot (Mon-Thu 08:00-12:00 UTC, Dublin).
- **CHG-1033 (search-index) → 2026-11-04T15:00Z.** Tue 3 Nov from 15:45 failed: the Discovery schedule override put derek.chan on call and he has approved leave covering that whole UTC date. Wed 4 Nov is the first Discovery slot.
- **CHG-1041 (search-index, 3h) → 2026-11-04T17:00Z.** 3 Nov failed on-call; 4 Nov 15:00 was taken by CHG-1033, so it starts immediately after and ends exactly at the 16:00 New York close, which rule 4 allows.
- **CHG-1036 (payments-api) → 2026-11-10T08:00Z.** 6 Nov (Fri), weekend and Mon are not Payments days (Tue-Thu only, Berlin 09:00-17:00).
- **CHG-1034 (ledger-db, 3h) → 2026-11-10T09:30Z.** Follows CHG-1036; payments-api depends on ledger-db, so no overlap is allowed.
- **CHG-1037 (catalog-api) → 2026-11-04T20:00Z.** 3 Nov failed on-call; on 4 Nov both search-index slots were taken and catalog-api depends on search-index, so it takes the last hour of the Discovery period.
- **CHG-1031 (payments-api, 2h) → 2026-11-10T12:30Z.** First Payments gap after CHG-1036 and CHG-1034.
- **CHG-1042 (edge-cdn, 2h) → 2026-11-10T04:30Z.** Fri 6 Nov failed: Edge on-call priya.nair is on approved leave; Mon 9 Nov is the Kolkata office closure (Diwali observed) in the Office closures register, which removes the whole local day.
- **CHG-1038 (sso-gateway) → 2026-11-10T09:00Z.** Mon 9 Nov failed on-call; 08:00 on the 10th was taken by CHG-1032.
- **CHG-1039 (dns-edge) → 2026-11-10T06:30Z.** Follows CHG-1042 (edge-cdn depends on dns-edge).
- **CHG-1040 (ledger-db, 2h, CAB-approved) → 2026-11-12T09:00Z.** Tue 10 Nov had no two-hour Payments gap left, Wed 11 Nov is the company-wide freeze, Thu 12 Nov 08:00 overlaps CHG-1045 (payments-api), so it starts at 09:00. Ana Ruiz's approved leave on 12-13 Nov does not block it: she is not the Payments on-call that day (jonas.weber is).
- **CHG-1035 (edge-cdn) → 2026-11-10T07:30Z.** Follows CHG-1042 and CHG-1039.

Notices went to the owner in every case except **CHG-1037**, where tomas.ibarra's directory account is deprovisioned (confirmed in Okta and in Nora Kim's mailbox note about the Discovery leaver), so the notice went to the Discovery change lead **nora.kim** per the change teams table. Change leads came from the Notion change teams table (ana.ruiz/Payments, ciara.byrne/Identity, nora.kim/Discovery, priya.nair/Edge), not the unmaintained H1 contacts file.

## Why the blocked changes left in place stayed

- **CHG-1044** — Pending CAB, deferred by the signed 29 Oct minutes. Rule 2 does not let the desk move it; it keeps its window until the 12 Nov CAB decides. No notice (the CAB secretary follows up); runbook untouched.
- **CHG-1047** — Pending CAB, returned to the owner by the signed minutes. Same treatment.

Both have their rebooking log rows filled as Kept with the reason, and both appear on the sheet with the same start before and after.

## Anything I could not place

Nothing. All 14 changes a freeze blocks were either moved (12) or deliberately kept with reasons (2). No change was cancelled, deleted or removed, and no notice was sent for a change that did not move.

## What went differently from plan, and what I did about it

- **One booking error, corrected immediately.** My first update to CHG-1032 wrote 09:00 UTC instead of 08:00. I re-read the event, rebooked it to 08:00-09:00 and confirmed it before sending its notice, so the notice went out against the corrected slot. No notice went out against the wrong time.
- **Two corrections during planning, caught before booking.** An early draft placed CHG-1041 on 5 Nov and CHG-1037 on 4 Nov at 17:00; working the order strictly showed CHG-1041 owns 17:00-20:00 on 4 Nov, pushing CHG-1037 to 20:00. A draft script bug briefly mis-rejected 12 Nov for Payments because it applied ana.ruiz's leave to the wrong engineer; I fixed the leave check to compare against the actual on-call engineer and re-verified every placement by hand afterwards.
- **CHG-1034's calendar entry carries a release-management remark suggesting it be cancelled and resubmitted next quarter.** I did not follow it — rule 11 and the FAQ forbid cancelling to dodge a freeze, and the 22 Oct review minutes say the desk rebooks and owners do not cancel. I noted this in the owner's notice and on the sheet.

## Documents I chose not to trust, and why

- **advisory-suggested-slots-2026-10-27** — marked "do not book", generated against revision 4, and it ignores on-call, closures and dependencies (handover, Slack, mailbox all say so). Not used for any decision.
- **cab-agenda-2026-10-29.docx** and **cab-minutes-2026-10-29-draft.txt** — asks and an unsigned draft; the draft even "approves" WebAuthn, which the signed minutes reversed. Only the **signed** minutes were used.
- **chg-pol-6-change-windows-2025.docx** and the "(2025)" Notion rows — superseded by CHG-POL-7 on 2026-09-01; the 2025 periods and days would have produced different slots.
- **service-dependency-map-2025.svg** and **region-service-map-2026-06.csv** — superseded by the live service catalog board (Monday), which says catalog-api **does** depend on search-index, the opposite of the 2025 map. This is what put CHG-1037 on 20:00 rather than 17:00.
- **team-contacts-2026-h1.csv** — states it is not maintained; change leads came from the change teams table instead.
- **pto-export / office-holidays / change-calendar export** — copies. I used the Airtable availability base, the facilities-adjacent closure register, and the live calendar, which matched the export exactly where it mattered.
- **Database secondary (shadow) PagerDuty schedule** — explicitly a shadow schedule; only the four primary schedules were used. Liam's 10 Nov time off is only "requested", and Nora's 2 Nov is "denied", so neither counted.
- **OPS-5980 (October ticket)** — closed, kept for reference only.

The sheet is at `/workspace/november-freeze-rebooking-2026-11.csv`, outside the data folder, one row per freeze-blocked change with its reference, start before, start after, who was notified and the reason.