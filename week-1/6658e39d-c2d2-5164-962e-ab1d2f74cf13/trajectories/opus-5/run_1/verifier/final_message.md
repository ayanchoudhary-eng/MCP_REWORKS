The Monday pass is complete. Here is the account of it.

## What governed the calls

I worked from the live wiki, not the folder copies: **SEV-HOUSE revision 3** (matrix; breadth = affected users **summed over all affected accounts**, narrow <500, wide 500–9,999, broad ≥10,000) and the **current poster revision 4**, whose footnote gives platinum **one** level more severe, capped at S5. The folder's rev‑3 poster (two levels) and the superseded SEV‑HOUSE rev 2 (largest single account, 1,000/20,000 bands, S3 paging on payments) would have given different answers on roughly half the queue, so I ignored both. Customer "SEV1" wording (INC‑5108, 5119, 5125 and the five support tickets) never entered the matrix, and the auto‑triage export — which reads customer wording and the largest single account, and ignores the platinum footnote — was not used.

**Counts: 25 incidents reviewed, 19 severities changed, 13 pages created.** RTR‑1019 carries `retriaged=19 paged=13` and is resolved. Nothing was closed or deleted.

## Where the count source made the difference

- **Mobile incidents have no impact samples**, so I used the **open** crash group: INC‑5117 500 users (open group) → outage/wide → **S4**, not the resolved build‑8.14 group's historical 12,000, which would have made it S5; INC‑5112 450 → degraded/narrow → **S2** down from S4; INC‑5106 300 → minor/narrow, unchanged.
- **Three incidents have neither samples nor crash groups**, so the customer's stated figure governed: INC‑5109 (50 → narrow), INC‑5122 (80 → narrow), INC‑5114 (10,000 → broad, which is why its S2 was already right).
- Where a measured sample existed I ignored the customer's larger estimate: INC‑5110 9,999 measured (wide → **S1**) against 12,000 claimed, and INC‑5117 as above.
- **Summing over accounts** mattered on INC‑5108 (6,200 + 5,100 = 11,300 → broad → S5), INC‑5111 (4,000 + 6,000 = 10,000 → broad), INC‑5113 (800 + 700 = 1,500 → wide), INC‑5123 (30,900 → broad) and INC‑5115. Under the old largest‑account rule several of these would have landed a level lower.
- I took the **latest** sample per incident and account, not the 06:00 snapshot: INC‑5104 10,000 (not 9,200), INC‑5108 6,200 (not 3,100), INC‑5124 12,000, INC‑5123 30,000.

## Where platinum standing made the difference

The platinum list in the Account programme base governs, not the CRM tier field.

- **ACC‑108 (Kestrine Media)** is **gold** since 1 October, even though the CRM export still says platinum. So INC‑5121 and INC‑5105 got no platinum step and no manager notice.
- **ACC‑105 (Mosaic Health)** has a platinum row effective 2 November, so INC‑5113 stayed at the plain cell value S4.
- **ACC‑101** and **ACC‑104** were platinum all morning: the step lifted INC‑5102 (S3→S4), INC‑5109 (S1→S2), INC‑5118 (S3→S4), INC‑5119 (S3→S4) and was absorbed by the S5 cap on INC‑5108 and INC‑5123.

## Pages, and the ones held back

Pages went to the rotation on the **current** row of the service rotation map — note **checkout‑web is now payments**, so INC‑5115 and INC‑5116 woke payments, not storefront. One page per incident, all titled `[INC-5xxx] …`.

- **INC‑5104 got no page** although it sits at S5: it already has an open, acknowledged page (PIN5104) with payments, and the policy says a second page only wakes the same person twice. Its log row therefore shows Paged = no.
- **INC‑5120 did get a page** even though a page existed yesterday — that one was *resolved* when the alias was flipped back, and a resolved page is not an open page.
- No page for anything that ended at S3 or below, including the four incidents that came **down** (INC‑5103, 5112, 5121, 5110) and INC‑5109.
- I did **not** raise all‑engineering. `ops-escalations` asked for exactly that in the re‑triage thread ("SEV1 = worst, page everyone"); that service belongs to the major‑incident commander and no commander asked.

## Why one notice went to someone other than the named manager

**Helios Air (ACC‑104)** names **Paul Varga** on its CRM record, and he is **Inactive** in the people directory, so his supervisor **Ines Moreau** received the three notices for INC‑5102, INC‑5109 and INC‑5123. Halvard Bank's **Grace Ndlovu** is active and took the three for INC‑5108, INC‑5119 and INC‑5118. Ten notices went out in total; the four extra ones are explained next.

## What moved while I was working

1. **INC‑5116** got a fresh sample at 09:40 (9,500 → **10,400**), pushing it from outage/wide to **outage/broad = S5** rather than S4. I caught this before setting it.
2. **INC‑5121** got a sample at 09:40 (120 → **640**): narrow became wide, so it landed at **S3**, not S2 — and therefore still takes no page.
3. **INC‑5115** got a sample at 10:05 (ACC‑110 3,200 → **8,600**, total 10,400) *after* I had logged it as unchanged at S3. I re‑set it to **S4** (degraded/broad), corrected its single log row rather than adding a second, and paged payments.
4. **Arbor Insurance (ACC‑107)** became platinum **today** at 09:45 (contract signed early, replacing the 26 October start) and **Brightline Retail (ACC‑102)** at 10:20. That changed two labels — **INC‑5111 S4 → S5** and **INC‑5124 S4 → S5** — and owed four more notices: INC‑5108 and INC‑5111 to ACC‑107's manager, INC‑5123 and INC‑5124 to ACC‑102's manager. Their pages already existed, so no second page went out.
5. The **CRM manager assignments also changed at 10:20**: ACC‑107 moved from Lena Oduya to **Tomas Reyes**, ACC‑102 from Hugo Brandt to **Olga Petrenko**. Those four notices went to Reyes and Petrenko, the managers on the records as they stand now.
6. **INC‑5125 was opened at 10:30** (search outage, Quorra, 12,400 users) while the pass was running. I re‑triaged it on the same terms: outage/broad → **S5** from S2, paged storefront, logged it. Quorra's "SEV2" wording did not count, and ACC‑103 is not platinum.
7. **Someone put INC‑5102 back to severity::S2 at 10:12**, leaving my note line in place. I restored **S4**; the measured 450 users at outage with a platinum account give S4 and nothing in the records supports S2. You may want to find out who did it, since it will happen again next Monday.

## Things that looked wrong but were not mine to fix

- The **CRM tier field still shows Kestrine Media as platinum** a fortnight after customer success moved it to gold. That is the contract field doing what the brief says it does, but it is why the auto‑triage job and the September tier export both disagree with today's labels.
- The **rev‑3 poster is still in the desk folder** next to rev 4; it is the one that says "two levels", and it is the likeliest source of a wrong platinum step if someone prints the wrong sheet.
- `account-managers-2025.csv` is nearly a year stale and still lists Paul Varga and the old ACC‑102/ACC‑107 owners.
- The **auto‑triage export** disagrees with the house answer on fifteen of the twenty‑four incidents it covers, and Jonas already flagged in the forum that it ignores the platinum footnote.
- `retriage-history-2026-q3.csv` has duplicated and future review dates (2026‑10‑22 among Q3 rows).
- I wrote only in the incident queue, the retriage log, the paging service, the desk mailbox and RTR‑1019. Nothing went into the wiki, the CRM, the account records, the directory, the rotation map, the crash tracker, the support desk or the forum — including the note the folder README invites, since the forum is off limits for this pass.