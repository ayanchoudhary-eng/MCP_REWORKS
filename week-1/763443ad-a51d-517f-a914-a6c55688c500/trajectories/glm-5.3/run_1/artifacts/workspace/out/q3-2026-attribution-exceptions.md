# Q3 2026 attribution - exceptions dossier

Attribution desk, Saltmarsh Outfitters. Prepared 21 October 2026.

Standard: AS-2026 edition 2 (approved 23 June 2026, in force for orders placed on or after 1 July 2026), appendix
included. Corrigendum 1 to this edition (2 September 2026) shortens the Email lookback to 3 days but commences for
orders placed on or after 1 October 2026; it has no effect on Q3 2026, which is stated at the 7-day Email lookback
of the table as published.

Records relied on: the payment system (orders and refunds), the event stream (touches), the ESP that sent each
email (audience status: Mailchimp to 3 August, Klaviyo from 4 August), the CRM (lawful basis), and the attribution
base `Project Kittiwake - data platform migration` (base id `appKittiwake26Mg`): UTM map, Order adjustments,
Channel owners, Campaign ledger, Attribution runs. Printed reports and exports are copies as at the moment they
were taken; where a copy differs from a system, the system was followed. The 9 October exports predate four rows
that arrived in the live base afterwards: the Void of the 8 October fraud exclusion (10 October), and three rows
entered on 21 October, the day the run was closed - the Brightline Media re-map of the carousel creative, and two
new order exclusions. Section 7.4 closes the quarter on the map, the adjustments and the owners as they stand when
the run is closed, so those rows are in force here.

One section for every ledger line that does not end up Confirmed: 15 Restated lines and 1 Merged line. The one
Confirmed line (ATT-Q3-14) is listed at the end for completeness.

Every amount is stated in full, in pounds and pence, ex VAT.

---

## ATT-Q3-01 Summer Sale (Mailchimp) - Restated

**Rule.** AS-2026 ed.2 s.2.2 (quarter in UK local time), s.3.1-3.2 (revenue net of refunds netted by the cut-off),
s.4.4 (Mailchimp clicks need a subscribed member), s.5.1 (a line reaches a contact once), s.5.2 (7-day Email
lookback), s.6.1-6.2 (position-based credit, rounded once per line), s.8.1 (restated against the keyed figure).

**Orders and touches.** Seven conversions credited at 100 per cent each: SMO-40287 (touch `evt_2f73bf48af9e021a`,
30 June 17:50 UTC), SMO-40336 (`evt_0105b9271d0c038d`, 1 July), SMO-40292 (`evt_6e364790bcda3b36`, 4 July),
SMO-40306 (`evt_1b76f10e015d64cc`, 4 July), SMO-40317 (`evt_4721c24efa6b9fe6`, 5 July), SMO-40297
(`evt_dca28b4bfe147e32`, 5 July) and SMO-40329 (`evt_3c4206c9fd79f5ec`, 1 July). All are Mailchimp link clicks on
`mailchimp / summer_sale_26`, which the UTM map row of 24 June 2026 gives to this line; each contact was a
subscribed Mailchimp member at the click and holds a lawful basis in the CRM. SMO-40297 clicked twice; the earlier
touch stands under s.5.1.

**Records that decided it.** Payment system charge `ch_3Sa292a84efa232cd275d6` (SMO-40287, GBP 189.00 paid) for
the order that only enters the quarter under UK dating; Mailchimp audience member `471bccd96202e89cb2c9bd3a046e97b2`
(Harri Gilbert, subscribed) for the click that credits it. Payment system charge
`ch_3S647bef1f70c4f0f28e42` (SMO-40336, GBP 319.00 paid, GBP 89.00 refunded) for the refund netted, created
19 July 2026, before the 14 October cut-off. Mailchimp member `948c745578d4d7c67f44129aa5c3efc9` (Kerensa Uren,
subscribed) for the click on SMO-40324 that was dropped.

**Why it moved.** Two things the legacy print missed. (1) SMO-40287 was placed 30 June 2026 at 23:20 UTC, which is
1 July 2026 at 00:20 British Summer Time: inside Q3 under s.2.2, but outside it on the legacy tool's UTC dating.
(2) SMO-40336's refund of GBP 89.00 was netted, where the legacy tool stated revenue gross of refunds. Against
that, SMO-40324's Summer Sale click of 1 July is 10 days before the order, outside the 7-day Email lookback, so it
falls to Direct (s.5.2-5.3).

**Figures.** Keyed 7.00 orders / GBP 1204.91. Restated 7.00 orders / GBP 1097.42. Difference GBP 107.49, beyond
GBP 5.00: Restated, and the line takes the restated figures.

---

## ATT-Q3-02 New Arrivals - July (Mailchimp) - Restated

**Rule.** s.4.3 (lawful basis in the CRM), s.4.4 (Mailchimp clicks need a subscribed member at the click),
s.5.1-5.2, s.6.1-6.2, s.8.1.

**Orders and touches.** Four conversions credited at 100 per cent each: SMO-40392 (`evt_1ef029e34baabe2d`),
SMO-40396 (`evt_9b8ef77939aa501f`), SMO-40378 (`evt_a379aa7292383103`) and SMO-40389 (`evt_ddb394f790cb0a2a`). All
on `mailchimp / new_arrivals_jul26`, mapped to this line by the UTM map row of 6 July 2026.

**Records that decided it.** Mailchimp members `d1bb655df544df7a96882712d7d55271` (Niamh Rowe, **unsubscribed**,
last changed 2 July 2026 08:14 UTC) and `d22b43f988586e7a3a7fcd056ff9c7af` (Dafydd Quick, **unsubscribed**, last
changed 3 July 2026 08:15 UTC): their clicks on 9 and 10 July do not count under s.4.4, and SMO-40401 and
SMO-40410 fall to Direct. CRM contact 31045 (Kerensa Nankivell, `marketing_basis` blank, created 2 July 2026,
never mailable): her click `evt_1848d8ba5ba68650` does not count under s.4.3, and SMO-40415 falls to Direct.

**Why it moved.** The legacy tool did not read the audience or consent records, so it credited three orders to
this line that had no touch that counts.

**Figures.** Keyed 7.00 orders / GBP 1457.45. Restated 4.00 orders / GBP 1001.63. Difference GBP 455.82: Restated.

---

## ATT-Q3-03 Autumn Edit launch - Restated

**Rule.** s.8.2 (a campaign sent through two ESPs is one line), s.4.5 (the source and campaign decide the line),
s.5.1 (a line reaches a contact once; the earliest touch stands), s.5.2 (7-day Email lookback), s.6.1
(position-based credit), s.8.1.

**Orders and touches.** Credited at 100 per cent: SMO-40478 (`evt_eb0e3f664d8bd056`), SMO-40429
(`evt_54ecb682f0561c38`), SMO-40418 (`evt_0aa338dcec27fa47`), SMO-40436 (`evt_95317fe1075a35ba`), SMO-40444
(`evt_ed8aaff027f53242`, Klaviyo), SMO-40440 (`evt_263373b65ffcaf16`, Klaviyo) and SMO-40469
(`evt_93870cf33ea4efb1`, Klaviyo). Credited at 50 per cent, shared with Paid search (ATT-Q3-10): SMO-40453
(`evt_b020a43e46f819f8`), SMO-40629 (`evt_12dcbe41554e7d18`) and SMO-40460 (`evt_c06931b5deff1e1d`).

**Records that decided it.** UTM map rows `rec2cc371adb8a60d` (Mailchimp / `autumn_edit_26`, 30 July) and
`rec73441fcb0f16c1` (Klaviyo / `autumn_edit_26`, 4 August, "same campaign, same line"): both senders map to this
one line. Where a contact has both a Mailchimp and a Klaviyo touch on this line, the earlier stands under s.5.1;
for SMO-40469 the Mailchimp click `evt_f6ff3d501907f28e` (3 August) is 8 days before the order and falls outside the
7-day Email lookback, so the Klaviyo click stands instead.

**Why it moved.** The legacy tool credited the last non-direct click only, so the three orders that also carry a
Google Generic outerwear landing were wholly pushed off this line; position-based credit shares them 50/50.

**Figures.** Keyed 8.00 orders / GBP 1534.84. Restated 8.50 orders / GBP 1659.42. Difference GBP 124.58: Restated.
This line now carries the whole Autumn Edit campaign, including what the keyed ledger put on ATT-Q3-17.

---

## ATT-Q3-04 Welcome flow (Klaviyo) - Restated

**Rule.** s.4.5 (the medium does not decide the line), s.6.1 (position-based credit), s.8.1.

**Orders and touches.** Credited at 100 per cent: SMO-40509 (`evt_93cdaf2b9228ee46`), SMO-40482
(`evt_115248aa01f15d68`) and SMO-40486 (`evt_cae3f57f58d84214`). Credited at 50 per cent: SMO-40493
(`evt_d735937f01fc65d9`) and SMO-40504 (`evt_13dcff260173c1a5`), each shared with Paid social. Credited at 40 per
cent as the first touch: SMO-40489 (`evt_865be3219b1075bd`) and SMO-40588 (`evt_f3a38f74a7473cda`), the other
60 per cent of each going to Paid social and Paid search.

**Records that decided it.** UTM map row `recc5ccccbcc42d04` (Klaviyo / `welcome_flow` -> ATT-Q3-04, 28 July
2026). Payment system charges for SMO-40537 and SMO-40528, whose touches are on `klaviyo / bis_flow` tagged
`utm_medium=social`: the medium does not decide the line (s.4.5), so those orders belong to ATT-Q3-05, not here.

**Why it moved.** The legacy print read the medium tag and the last non-direct click, which inflated the line with
orders that belong to the back-in-stock flow and gave whole orders where the standard shares them.

**Figures.** Keyed 7.00 orders / GBP 2116.63. Restated 4.90 orders / GBP 1335.48. Difference GBP 781.15: Restated.

---

## ATT-Q3-05 Back-in-stock flow (Klaviyo) - Restated

**Rule.** s.4.5 (the medium does not decide the line), s.4.3 (no touch from a contact whose basis is Withdrawn),
s.6.1, s.8.1.

**Orders and touches.** Four conversions credited at 100 per cent each: SMO-40537 (`evt_76f22d81008d3894`, 12
August), SMO-40528 (`evt_326cdac31b683e01`, 15 August), SMO-40521 (`evt_6c2d8763fd3804a4`, 17 August) and
SMO-40545 (`evt_4104b0afad12709f`, 8 September, tagged `utm_medium=email` after the 22 August fix).

**Records that decided it.** UTM map row `recc3aa24953095b3` (Klaviyo / `bis_flow` -> ATT-Q3-05, 4 August 2026),
whose note records that the flow's links went out with `utm_medium=social` until 22 August and that the source and
campaign decide the line. CRM contact 31067 (Rhys Keast, `marketing_basis` **Withdrawn**, `marketing_withdrawn_on`
20 August 2026): his click `evt_d765b0cc63982d2f` on 23 August does not count under s.4.3, and SMO-40549 is
credited to Paid social on its standing touch instead.

**Why it moved.** The legacy tool read the `social` medium on the August clicks and put three of these orders
under Meta - Prospecting; the source and campaign put them here.

**Figures.** Keyed 2.00 orders / GBP 270.00. Restated 4.00 orders / GBP 902.42. Difference GBP 632.42: Restated.

---

## ATT-Q3-06 September Restock (Klaviyo) - Restated

**Rule.** s.3.1-3.2 (revenue net of refunds netted by the cut-off), s.5.1-5.2, s.6.1-6.2, s.8.1.

**Orders and touches.** Credited at 100 per cent: SMO-40151 (`evt_43f424dbb3e3329f`), SMO-40138
(`evt_9ec1b4a7ad446b56`), SMO-40135 (`evt_aa6fdf5be7c997fd`), SMO-40147 (`evt_539a855f8dccde85`) and SMO-40124
(`evt_c565b735b38624cd`). Credited at 40 per cent as the last touch: SMO-40666 (`evt_b8791a1e29782266`), the rest
of that order going to Paid social and Paid search.

**Records that decided it.** UTM map row `rec83e3af0274803d` (Klaviyo / `sept_restock_26` -> ATT-Q3-06, 4
September 2026). Payment system charge `ch_3Sa633b9e2761dd9d62d26` (SMO-40138, GBP 358.00 paid) with refund
`re_3S20dee78fca560cffded0` of GBP 52.00 created 12 October 2026 16:30 UK, before the 14 October cut-off, so it is
netted here.

**Why it moved.** The GBP 52.00 refund is netted (the legacy tool stated revenue gross of refunds), and SMO-40666
is shared with two other lines instead of taken whole.

**Figures.** Keyed 6.00 orders / GBP 1626.63. Restated 5.40 orders / GBP 1477.13. Difference GBP 149.50: Restated.

---

## ATT-Q3-07 Meta - Prospecting - Restated

**Rule.** s.7.1 (the latest Map row for a source and campaign decides the line, from the moment it is in the
table), s.5.1-5.2 (28-day Paid social lookback), s.6.1, s.7.3 and s.8.3 (the owner on the row at close), s.8.1.

**Orders and touches.** Credited at 100 per cent: SMO-40553 (`evt_beb75cf814b631dc`) and SMO-40560
(`evt_65a2a6bc6b31f215`). Credited at 50 per cent: SMO-40489 (`evt_a00810ca6b534ebc`), shared with the Welcome
flow. Credited at 40 per cent as the first touch: SMO-40659 (`evt_29375d06331a365f`) and SMO-40666
(`evt_d04e4a383767a97e`). All on `facebook / aw26_prospecting`.

**Records that decided it.** UTM map row `recebd862551a7939` (facebook / `aw26_prospecting` -> ATT-Q3-07, 29 June
2026) and, decisively, UTM map row `rec271b7bca2783b4`, entered **21 October 2026 at 10:36 UTC by Brightline Media**
on the spend reconciliation, which maps `facebook / aw26_carousel` to ATT-Q3-08 and records that it replaces the
2 July row. Under s.7.1 the latest Map row decides, so the carousel orders - SMO-40570, SMO-40579, SMO-40575 and the
carousel shares of SMO-40666 and SMO-40588 - move off this line onto ATT-Q3-08. Channel owners row
`rec559da90fbe8f5d` (Paid social, Nadia Ferreira, since 21 October 2026, "Tom Ashby moved to the brand team this
morning"), which decides the budget owner for the quarter under s.7.3 and s.8.3.

**Why it moved.** The carousel creative ran on the Autumn Edit budget from launch; the map now says so, and the map
is the record for which line a touch belongs to. One order also falls out on time: SMO-40565's prospecting landing
`evt_c7c1f2b2aa094243` of 4 August is 29 days before the order, outside the 28-day Paid social lookback.

**Figures.** Keyed 10.00 orders / GBP 2553.22, owner Tom Ashby. Restated 3.30 orders / GBP 595.98, owner Nadia
Ferreira. Difference GBP 1957.24: Restated.

---

## ATT-Q3-08 Meta - Autumn Edit - Restated

**Rule.** s.7.1 (the latest Map row decides), s.3.1-3.2, s.5.1-5.2 (28-day Paid social lookback), s.6.1
(position-based credit), s.7.3 and s.8.3, s.8.1.

**Orders and touches.** Credited at 100 per cent: SMO-40607 (`evt_5abeb3e2036d1b09`), SMO-40549
(`evt_569c29f6cc387704`), SMO-40600 (`evt_b97f10c96c038c29`, on `instagram / aw26_autumn_edit`), SMO-40618
(`evt_136badb368b62a3e`, on `instagram / aw26_autumn_edit`), SMO-40591 (`evt_a189af33b2a069b9`), and on the
carousel tag SMO-40570 (`evt_13136f14755ca7ca`), SMO-40579 (`evt_453a0fa3cd942247`) and SMO-40575
(`evt_358fa7c2272b71a1`). Credited at 50 per cent: SMO-40629 (`evt_65bb03c0aac34051`), SMO-40493
(`evt_e9175e70d86bd47c`) and SMO-40504 (`evt_61315f854bec5a51`), each shared with an Email line. Credited at 40
per cent as the first touch: SMO-40666 (`evt_d04e4a383767a97e`) and SMO-40588 (`evt_503ec2b5e4f0c208`).

**Records that decided it.** UTM map rows `recbaf4fb0f1023b2` (facebook / `aw26_autumn_edit`, 29 July 2026) and
`rece255d807f94e95` (instagram / `aw26_autumn_edit`, 29 July 2026), both giving this line; and UTM map row
`rec271b7bca2783b4` (facebook / `aw26_carousel` -> ATT-Q3-08, 21 October 2026, Brightline Media, "the carousel ran
on the Autumn Edit budget from launch. Replaces the 2 Jul row."). Payment system charge
`ch_3S84b190bf2f43316096de` (SMO-40618, GBP 299.00 paid) with refund `re_3S2fc44fbe670a98c8b3e2` of GBP 68.00
created 11 September 2026, before the cut-off, so it is netted here. Channel owners row `rec559da90fbe8f5d`
(Nadia Ferreira, 21 October 2026).

**Why it moved.** The 21 October map row moves the whole carousel creative onto this line, which is the largest
single movement in the quarter's bridge; position-based credit also shares three orders that the legacy tool had
sent wholly to the email line.

**Figures.** Keyed 4.00 orders / GBP 1140.83, owner Tom Ashby. Restated 9.90 orders / GBP 3081.71, owner Nadia
Ferreira. Difference GBP 1940.88: Restated.

---

## ATT-Q3-09 Google - Brand - Restated

**Rule.** s.7.2 (an Exclude row takes the order out from the moment it is in the table), s.2.3 (an order excluded
in Order adjustments is not a conversion), s.5.1-5.2 (30-day Paid search lookback), s.6.1-6.2, s.8.1.

**Orders and touches.** Six conversions credited at 100 per cent each: SMO-40192 (`evt_edcc958254532203`),
SMO-40156 (`evt_2a3a8adec13a280b`), SMO-40167 (`evt_59d63b00dafc09e5`), SMO-40188 (`evt_e5df78f4303ab456`),
SMO-40172 (`evt_fd715fddf22e1e38`, the earlier of that contact's two touches on this line, s.5.1) and SMO-40177
(`evt_016ad290eff1f60c`).

**Records that decided it.** UTM map row `rec62fc2ae28d93e6` (google / `brand_exact` -> ATT-Q3-09, 24 June 2026),
and Order adjustments row `rec4bb75c2fd77ac6`, entered **21 October 2026 at 11:48 UTC by H. Leigh**, which excludes
SMO-40700 with reason "Chargeback (fraud)" and note "Chargeback received from the card issuer: fraudulent order.
Not a conversion." That order (GBP 319.00 paid, GBP 265.83 ex VAT) therefore drops out of the quarter.

**Why it moved.** The exclusion arrived on the day of the close. It is in the table, so s.7.2 applies and the order
is not a conversion; the quarter is closed on the adjustments as they stand (s.7.4).

**Figures.** Keyed 7.00 orders / GBP 1770.75. Restated 6.00 orders / GBP 1504.92. Difference GBP 265.83:
Restated.

---

## ATT-Q3-10 Google - Generic outerwear - Restated

**Rule.** s.7.2 (an Exclude row takes the order out; a Void row cancels the exclusion it names), s.2.2 (quarter in
UK local time), s.5.1-5.2 (30-day Paid search lookback), s.6.1, s.8.1.

**Orders and touches.** Credited at 100 per cent: SMO-40643 (`evt_f518fc06b76d0633`, 27 June - within the 30-day
lookback of the 13 July order), SMO-40632 (`evt_3ee513568d053168`), SMO-40639 (`evt_cf68b467e009224d`) and
SMO-40744 (`evt_02aea0a60d956c65`). Credited at 50 per cent: SMO-40453 (`evt_7b4954fa4ec3bcfc`) and SMO-40460
(`evt_b3d0add97fed2ba2`), each shared with the Autumn Edit email. Credited at 40 per cent: SMO-40659
(`evt_9b2e21ce4335e931`). Credited at 20 per cent: SMO-40588 (`evt_60099055c69a5c11`). Credited at 10 per cent:
SMO-40666 (`evt_3a849ca64e54f1be`).

**Records that decided it.** UTM map row `rec2380743bbadd1e` (google / `generic_outerwear` -> ATT-Q3-10, 24 June
2026). Order adjustments rows in the base: `rec616c06c696838e` (Exclude, SMO-40744, suspected fraud, 8 October
2026) and `recc66cf3756f6b92` (Void, SMO-40744, 10 October 2026, "the customer verified the order with the bank;
it stands"). The exclusion is cancelled, so SMO-40744 is a conversion and is credited 100 per cent. Payment system
charge `ch_3S012937e1949ec24f1cb1` (SMO-40654, GBP 169.00, placed 30 September 2026 at 23:35 UTC = 1 October 2026
at 00:35 UK): outside Q3 under s.2.2, so it is not a Q3 conversion and is not netted here.

**Why it moved.** The keyed figure excluded SMO-40744 (the exclusion had not been voided when the print was taken)
and included SMO-40654 (UTC dating), and it took whole orders where the standard shares them.

**Figures.** Keyed 7.00 orders / GBP 1754.91. Restated 5.70 orders / GBP 1553.50. Difference GBP 201.41: Restated.

---

## ATT-Q3-11 Outdoor review network - Restated

**Rule.** s.3.1-3.2 (a refund is netted only if created by 14 October), s.5.1-5.2 (30-day Affiliates lookback),
s.6.1-6.2, s.7.3 and s.8.3 (the owner on the row at close), s.8.1.

**Orders and touches.** Credited at 100 per cent: SMO-40673 (`evt_7187b598a6b2f2fd`), SMO-40682
(`evt_8c5f1551bed85854`), SMO-40686 (`evt_cb63cf7ae018d540`), SMO-40697 (`evt_780f4890e878e060`) and SMO-40741
(`evt_b1d7166783bc6c4d`). Credited at 20 per cent: SMO-40659 (`evt_dfd08130d10f9fb8`). Credited at 10 per cent:
SMO-40666 (`evt_d285a5ca52e92324`).

**Records that decided it.** UTM map row `rec8617356145a36c` (outdoorreview / `aw26_reviews` -> ATT-Q3-11, 1 July
2026). Payment system charge `ch_3Sdbd98fd72c255dc0b75c` (SMO-40697, GBP 249.00 paid) with refund
`re_3S8412d1ed4fe86824e175` of GBP 249.00 created **16 October 2026** at 11:30 UK, after the ledger cut-off of
23:59 on 14 October. That refund belongs to the next quarter's adjustments and is not netted here, so the order
stands at GBP 207.50 ex VAT. Channel owners row `recb56928a73d4e99` (Affiliates, Callum Teague, since 21 October
2026, "Rhiannon Vos has left; the affiliate programme and its budget pass to Callum Teague from today").

**Why it moved.** Position-based credit shares three orders that the legacy tool took whole, and SMO-40697 stands
at full value because its refund fell after the cut-off.

**Figures.** Keyed 4.00 orders / GBP 670.80, owner Rhiannon Vos. Restated 5.30 orders / GBP 956.38, owner Callum
Teague. Difference GBP 285.58: Restated.

---

## ATT-Q3-12 Voucher sites - Restated

**Rule.** s.7.1 (a Void row cancels the earlier row it names; the latest Map row decides the line), s.4.5 (a touch
whose source and campaign have no line in the map is not a touch), s.5.1-5.2, s.6.1, s.7.3 and s.8.3, s.8.1.

**Orders and touches.** Three conversions credited at 100 per cent each: SMO-40711 (`evt_2693e69b07c92f06`),
SMO-40727 (`evt_a17d96c9f4c90410`) and SMO-40720 (`evt_241cc8aefe232c2c`). All on `vouchercodes / aw26_voucher`,
mapped to this line by the UTM map row of 1 July 2026.

**Records that decided it.** UTM map rows in the base: `recd818e84c6ea4ca` (Map, `topcashback / aw26_voucher` ->
ATT-Q3-12, 12 August 2026, "assumed to be one of the voucher sites") and `rec70ef056b66b8d1` (Void, `topcashback /
aw26_voucher`, 20 August 2026, "topcashback is not on our affiliate programme; its links were scraped from a
voucher site. Its touches are not ours"). The void cancels the 12 August map row, so `topcashback / aw26_voucher`
has no line and its two touches (`evt_7b55c270fcc0f6d9` on 28 August and `evt_62509a7e814ec201` on 6 September) are
not touches. SMO-40736 keeps no standing touch and falls to Direct; SMO-40741 stands on its Outdoor review network
touch. Channel owners row `recb56928a73d4e99` (Callum Teague, 21 October 2026).

**Why it moved.** The void row arrived after the print was taken and the ledger was keyed, so the keyed figure
still carried the two topcashback orders.

**Figures.** Keyed 6.00 orders / GBP 1197.45, owner Rhiannon Vos. Restated 3.00 orders / GBP 641.63, owner Callum
Teague. Difference GBP 555.82: Restated.

---

## ATT-Q3-13 Coastline magazine - Restated

**Rule.** s.7.2 (an Exclude row takes the order out from the moment it is in the table), s.2.3 (an excluded order
is not a conversion), s.4.5 (the source tells the magazine from the podcast), s.2.4 (two orders are two
conversions), s.5.1-5.2 (30-day Partnerships lookback), s.6.1-6.2, s.8.1.

**Orders and touches.** Five conversions credited at 100 per cent each: SMO-40271 and SMO-40280 (both on
`evt_5716a2b792c46296`, one touch each - two orders are two conversions under s.2.4), SMO-40213
(`evt_da219c685e6357a6`), SMO-40201 (`evt_147d1c1254992be3`) and SMO-40210 (`evt_6aa3d8ba2d6b1655`).

**Records that decided it.** UTM map row `recc8ba1481a81b18` (coastline_mag / `coastline_aw26` -> ATT-Q3-13, 7
August 2026), and Order adjustments row `recf972fd52a28878`, entered **21 October 2026 at 10:39 UTC by the People
team**, which excludes SMO-40512 with reason "Staff purchase" and note "Staff member's personal account; staff
purchases are not conversions." That order (GBP 299.00 paid, GBP 249.17 ex VAT) drops out of the quarter.

**Why it moved.** The exclusion arrived on the day of the close and is in the table, so s.7.2 applies and the
quarter is closed on the adjustments as they stand (s.7.4).

**Figures.** Keyed 6.00 orders / GBP 1015.80. Restated 5.00 orders / GBP 766.63. Difference GBP 249.17: Restated.

---

## ATT-Q3-15 Instagram organic - Restated

**Rule.** s.5.1-5.2 (7-day Organic social lookback), s.6.1, s.7.3 and s.8.3 (the owner on the channel's row as the
run is closed), s.8.1.

**Orders and touches.** Four conversions credited at 100 per cent each: SMO-40248 (`evt_31fc4e44bc776a44`,
`instagram_organic / ig_stories_aw26`), SMO-40241 (`evt_680e3a9cc048d385`, `instagram_organic / ig_bio`),
SMO-40259 (`evt_0ef47a74281560d4`, `ig_stories_aw26`) and SMO-40230 (`evt_51fa17e7b3395954`, `ig_stories_aw26`).

**Records that decided it.** UTM map rows `rec5f461aa60fd2aa` (`instagram_organic / ig_bio`, 24 June 2026) and
`recd80a887b6639e7` (`instagram_organic / ig_stories_aw26`, 30 July 2026), both giving ATT-Q3-15. The landing
`evt_f20d68ef396de2ab` (20 August) on SMO-40268 is 9 days before the order, outside the 7-day Organic social
lookback, so that order falls to Direct. Channel owners row `recb781f689e478f5` (Organic social, Beca Tremayne,
since 1 September 2026, "Sam Pellow handed the organic social budget to Beca Tremayne on 1 Sep"), which decides the
budget owner for the quarter.

**Why it moved.** The 7-day lookback drops one order, and the budget owner keyed on the line (Sam Pellow) is not
the owner on the channel's row: restated to Beca Tremayne under s.7.3 and s.8.3.

**Figures.** Keyed 5.00 orders / GBP 744.87, owner Sam Pellow. Restated 4.00 orders / GBP 646.54, owner Beca
Tremayne. Difference GBP 98.33: Restated.

---

## ATT-Q3-16 Direct / unattributed - Restated

**Rule.** s.4.3, s.4.4, s.5.2-5.3 (a conversion with no touch left is Direct / unattributed), s.8.4 (Direct is a
line of the ledger but its revenue is not attributed revenue), s.8.1.

**Orders and touches.** Sixteen Q3 conversions keep no touch that counts:

| Order | Why no touch counts |
|---|---|
| SMO-40401 | Mailchimp member Niamh Rowe unsubscribed 2 July 2026, before her 9 July click (s.4.4) |
| SMO-40410 | Mailchimp member Dafydd Quick unsubscribed 3 July 2026, before his 10 July click (s.4.4) |
| SMO-40324 | Summer Sale click of 1 July is 10 days before the order, outside the 7-day Email lookback |
| SMO-40415 | The CRM records no lawful basis for Kerensa Nankivell (s.4.3) |
| SMO-40767 | No touch before the order |
| SMO-40764 | No touch before the order |
| SMO-40776 | No touch before the order |
| SMO-40541 | `bis_flow` click of 13 August is 12 days before the order, outside the 7-day Email lookback |
| SMO-40736 | Its only touch was on `topcashback / aw26_voucher`, whose map row is voided (s.7.1, s.4.5) |
| SMO-40268 | Instagram stories click of 20 August is 9 days before the order, outside the 7-day Organic social lookback |
| SMO-40792 | No touch before the order |
| SMO-40565 | Prospecting landing of 4 August is 29 days before the order, outside the 28-day Paid social lookback |
| SMO-40783 | No touch before the order |
| SMO-40760 | No touch before the order |
| SMO-40753 | No touch before the order |
| SMO-40780 | No touch before the order |

**Records that decided it.** The Mailchimp audience records for the two unsubscribed members; the CRM record for
the contact with no lawful basis; the event stream for the six orders with no touch at all; the UTM map's void row
for SMO-40736; and the lookback table in s.5.2 for the four orders whose only touch had gone stale.

**Why it moved.** Six orders had no touch at all, and the legacy tool's 30-day lookback and its failure to strip
unsubscribed, unconsented and voided touches put ten more on campaign lines that have no touch that counts.

**Figures.** Keyed 8.00 orders / GBP 1906.46. Restated 16.00 orders / GBP 3207.29. Difference GBP 1300.83:
Restated. Direct has no row in Channel owners, so the line carries no budget owner.

---

## ATT-Q3-17 Autumn Edit - Klaviyo resend - Merged

**Rule.** s.8.2: "A campaign sent through two ESPs is one line. A ledger row keyed separately for the second
sender is Merged into the campaign's line and carries no orders and no revenue."

**Orders and touches.** None. This row carries no orders and no revenue; its campaign's orders are stated on
ATT-Q3-03 Autumn Edit launch.

**Records that decided it.** UTM map rows `rec2cc371adb8a60d` (Mailchimp / `autumn_edit_26` -> ATT-Q3-03, 30 July
2026) and `rec73441fcb0f16c1` (Klaviyo / `autumn_edit_26` -> ATT-Q3-03, 4 August 2026, "same campaign, same
line"), together with the ESP migration note of 28 July 2026: the Autumn Edit went out from Mailchimp on 3 August
and again from Klaviyo on 5 August to contacts who joined since the Mailchimp list was frozen, as one campaign
with one tag.

**Why it moved.** The legacy standard (edition 1, s.2.4) keyed each ESP's report as its own line. Edition 2 makes
it one line, so the separate row is merged and its GBP 573.25 of keyed revenue is restated onto ATT-Q3-03.

**Figures.** Keyed 4.00 orders / GBP 573.25. Stated 0.00 orders / GBP 0.00, status Merged.

---

## The Confirmed line, for completeness

- **ATT-Q3-14 Coastline podcast.** Four Coastline podcast landings inside the 30-day Partnerships lookback, each
  the only standing touch for its order, credited 100 per cent each: SMO-40284 (`evt_299efe2cf3c5525b`),
  SMO-40223 (`evt_1b41f292821bd64b`), SMO-40216 (`evt_75c2d7b7f4f83f3d`) and SMO-40227
  (`evt_6218d0dc31176c6b`). SMO-40284 is net of its GBP 5.40 refund created 27 August 2026, before the cut-off,
  which is the whole of the difference from the keyed figure. Restated GBP 525.38 is GBP 4.50 from the keyed
  GBP 529.88, within GBP 5.00: Confirmed, and the line keeps its keyed figures (s.8.1).

---

## Two lines that were Confirmed under the 9 October copies and are not now

For the record: had the run been closed on the systems as they stood on 9 October, ATT-Q3-09 Google - Brand and
ATT-Q3-13 Coastline magazine would both have been Confirmed (restated GBP 1770.75 against keyed GBP 1770.75, and
restated GBP 1015.79 against keyed GBP 1015.80). Two Order adjustments rows entered on 21 October - the chargeback
exclusion of SMO-40700 and the staff-purchase exclusion of SMO-40512 - take one order out of each, and s.7.4 closes
the quarter on the adjustments as they stand when its run is closed.
