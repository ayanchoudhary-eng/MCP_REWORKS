# Q3 2026 attribution — exceptions dossier

Saltmarsh Outfitters, Marketing Effectiveness. Stated 21 October 2026 under Attribution Standard AS-2026 edition 2 (in force for orders placed on or after 1 July 2026). Corrigendum 1 commences for orders placed on or after 1 October 2026 and has no effect on Q3 2026 (Appendix A.2), so the Email lookback here is 7 days.

One section for every ledger line that does not end up Confirmed. Section numbers are AS-2026 edition 2. Times are UTC as the systems hold them; the quarter and the cut-off are UK local time (BST, UTC+1).

Records relied on: orders and refunds — the payment system; touches — the event stream; audience status — the ESP that sent the email; lawful basis — the CRM; UTM map, order adjustments and channel owners — the attribution base, as they stand when the run is closed (s1.3, s7.4).

---

## ATT-Q3-01 — Summer Sale (Mailchimp) (Email, print page p01)

**Status: Restated.** **Rule: s8.1 Restated. One order re-dated into the quarter in UK local time (s2.2); a refund netted at the cut-off (s3.1-3.2); one standing touch outside the 7-day Email lookback (s5.2).**

| | Attributed orders | Attributed revenue |
|---|---:|---:|
| Before — as Jago keyed it from the print on 9 Oct | 7.00 | £1,204.91 |
| After — as restated under AS-2026 ed. 2 | 7.00 | £1,097.42 |

**Budget owner: priya.raman@saltmarsh-outfitters.invalid**

### What decided it

The legacy print credited seven orders at the last non-direct click, revenue gross of refunds, with the quarter dated in UTC.

**SMO-40287** (placed 2026-06-30 23:20 UTC = 2026-07-01 00:20 UK) is a Q3 2026 conversion under s2.2, which dates the quarter in UK local time. The legacy print, on edition 1 settings, dated it in UTC and left it in Q2. Its Mailchimp click on summer_sale_26 at 2026-06-30 17:50 stands (subscribed member, Consent in the CRM) and is 5.5 hours before the order, inside the 7-day Email lookback. One touch, 100 per cent: £157.50.

**SMO-40336** was refunded £89.00, the refund created 2026-07-19 10:02, well before the 14 October cut-off, so it is netted (s3.1–3.2). Revenue falls from £265.83 to (£319.00 − £89.00) / 1.20 = £191.67.

**SMO-40324** keeps its only touch on this line — the Mailchimp click of 2026-07-01 19:30 — but the order was placed 2026-07-11 19:30, exactly 10.0 days later, outside the 7-day Email lookback (s5.2). No touch is left, so the order is Direct / unattributed (s5.3) and £190.83 leaves this line.

The remaining five orders (SMO-40292, SMO-40306, SMO-40317, SMO-40297, SMO-40329) each keep a single standing touch at 100 per cent. For SMO-40297 the contact clicked twice (2026-07-05 23:28 and 2026-07-06 00:35); the earliest stands and the later adds nothing (s5.1).

### Orders, touches and credit as stated

| Order | Placed (UTC) | Paid inc VAT | Refund netted | Revenue ex VAT | Standing touch taken (UTC) | Source / campaign | Share | Credit |
|---|---|---:|---:|---:|---|---|---:|---:|
| SMO-40287 | 2026-06-30 23:20:00 | £189.00 | £0.00 | £157.50 | 2026-06-30 17:50:00 | mailchimp / summer_sale_26 | 100% | £157.50 |
| SMO-40336 | 2026-07-02 12:40:00 | £319.00 | £89.00 | £191.67 | 2026-07-01 16:40:00 | mailchimp / summer_sale_26 | 100% | £191.67 |
| SMO-40292 | 2026-07-04 08:51:00 | £169.95 | £0.00 | £141.63 | 2026-07-04 02:51:00 | mailchimp / summer_sale_26 | 100% | £141.63 |
| SMO-40306 | 2026-07-05 03:13:00 | £344.00 | £0.00 | £286.67 | 2026-07-04 18:13:00 | mailchimp / summer_sale_26 | 100% | £286.67 |
| SMO-40317 | 2026-07-05 18:27:00 | £145.00 | £0.00 | £120.83 | 2026-07-05 15:27:00 | mailchimp / summer_sale_26 | 100% | £120.83 |
| SMO-40297 | 2026-07-06 17:28:00 | £93.95 | £0.00 | £78.29 | 2026-07-05 23:28:00 | mailchimp / summer_sale_26 | 100% | £78.29 |
| SMO-40329 | 2026-07-07 20:15:00 | £145.00 | £0.00 | £120.83 | 2026-07-01 18:15:00 | mailchimp / summer_sale_26 | 100% | £120.83 |
| **Line total** | | | | | | | **7.00** | **£1,097.42** |

---

## ATT-Q3-02 — New Arrivals - July (Mailchimp) (Email, print page p02)

**Status: Restated.** **Rule: s8.1 Restated. Two Mailchimp clicks made after the member unsubscribed do not count (s4.4) and one click by a contact with no lawful basis does not count (s4.3), so three orders fall to Direct (s5.3).**

| | Attributed orders | Attributed revenue |
|---|---:|---:|
| Before — as Jago keyed it from the print on 9 Oct | 7.00 | £1,457.45 |
| After — as restated under AS-2026 ed. 2 | 4.00 | £1,001.62 |

**Budget owner: priya.raman@saltmarsh-outfitters.invalid**

### What decided it

The legacy print credited seven orders. Three of them lose their only touch once the ESP and the CRM are read as the records (s1.3).

**SMO-40401** — niamh.rowe@sky.invalid clicked new_arrivals_jul26 at 2026-07-09 22:05. Mailchimp records the member (subscriber hash d1bb655df544df7a96882712d7d55271) as *unsubscribed*, last changed 2026-07-02 08:14. The click is after that moment, so it does not count (s4.4). The 1 July audience export still shows her subscribed; the export is a copy, Mailchimp is the record. Order to Direct: −£140.83.

**SMO-40410** — dafydd.quick@btinternet.invalid, hash d22b43f988586e7a3a7fcd056ff9c7af, *unsubscribed* last changed 2026-07-03 08:15; clicked 2026-07-10 21:05. Click does not count (s4.4). Order to Direct: −£107.50.

**SMO-40415** — kerensa.nankivell@outlook.invalid clicked 2026-07-11 08:45. The CRM holds no marketing basis at all for contact 31045, so she has no touch that counts (s4.3). Order to Direct: −£207.50.

The four surviving orders (SMO-40392, SMO-40396, SMO-40378, SMO-40389) each keep a single standing touch at 100 per cent.

### Orders, touches and credit as stated

| Order | Placed (UTC) | Paid inc VAT | Refund netted | Revenue ex VAT | Standing touch taken (UTC) | Source / campaign | Share | Credit |
|---|---|---:|---:|---:|---|---|---:|---:|
| SMO-40392 | 2026-07-11 18:10:00 | £303.95 | £0.00 | £253.29 | 2026-07-11 14:10:00 | mailchimp / new_arrivals_jul26 | 100% | £253.29 |
| SMO-40396 | 2026-07-13 14:58:00 | £522.00 | £0.00 | £435.00 | 2026-07-11 23:58:00 | mailchimp / new_arrivals_jul26 | 100% | £435.00 |
| SMO-40378 | 2026-07-13 15:28:00 | £286.00 | £0.00 | £238.33 | 2026-07-13 12:28:00 | mailchimp / new_arrivals_jul26 | 100% | £238.33 |
| SMO-40389 | 2026-07-14 04:07:00 | £90.00 | £0.00 | £75.00 | 2026-07-13 16:07:00 | mailchimp / new_arrivals_jul26 | 100% | £75.00 |
| **Line total** | | | | | | | **4.00** | **£1,001.62** |

---

## ATT-Q3-03 — Autumn Edit launch (Email, print page p03)

**Status: Restated.** **Rule: s8.1 Restated. One line for the campaign across both ESPs (s8.2); where the contact was clicked twice the earliest touch stands (s5.1) and for one contact it then falls outside the 7-day Email lookback (s5.2); position-based credit (s6.1).**

| | Attributed orders | Attributed revenue |
|---|---:|---:|
| Before — as Jago keyed it from the print on 9 Oct | 8.00 | £1,534.84 |
| After — as restated under AS-2026 ed. 2 | 7.50 | £1,518.60 |

**Budget owner: priya.raman@saltmarsh-outfitters.invalid**

### What decided it

The Autumn Edit went out from Mailchimp on 3 August and again from Klaviyo on 5 August under the same tag, autumn_edit_26. The UTM map carries both mailchimp/autumn_edit_26 and klaviyo/autumn_edit_26 against this line, so it is one line (s8.2) and ATT-Q3-17 is Merged.

**SMO-40469** — corin.gilbert@icloud.invalid was clicked twice on this line: Mailchimp at 2026-08-03 09:40 and Klaviyo at 2026-08-05 19:15. Because the two sends are one line, the earliest touch stands and the later one adds nothing (s5.1). The order was placed 2026-08-11 21:15, 8.48 days after the standing touch, outside the 7-day Email lookback (s5.2). The order is Direct (−£140.83). The legacy print credited it twice, once under ATT-Q3-03 and once under ATT-Q3-17, on the later Klaviyo click.

**SMO-40629**, **SMO-40453** and **SMO-40460** each have a second standing touch on another line, so this line takes 50 per cent of each rather than the whole order (s6.1).

SMO-40478, SMO-40453 and SMO-40460 were each clicked on both sends; in every case the earliest touch stands and is inside the lookback.

### Orders, touches and credit as stated

| Order | Placed (UTC) | Paid inc VAT | Refund netted | Revenue ex VAT | Standing touch taken (UTC) | Source / campaign | Share | Credit |
|---|---|---:|---:|---:|---|---|---:|---:|
| SMO-40478 | 2026-08-05 21:00:00 | £145.00 | £0.00 | £120.83 | 2026-08-03 11:00:00 | mailchimp / autumn_edit_26 | 100% | £120.83 |
| SMO-40429 | 2026-08-05 23:50:00 | £267.95 | £0.00 | £223.29 | 2026-08-05 09:50:00 | mailchimp / autumn_edit_26 | 100% | £223.29 |
| SMO-40418 | 2026-08-06 07:55:00 | £392.00 | £0.00 | £326.67 | 2026-08-05 11:55:00 | mailchimp / autumn_edit_26 | 100% | £326.67 |
| SMO-40629 | 2026-08-06 19:00:00 | £249.00 | £0.00 | £207.50 | 2026-08-04 07:00:00 | mailchimp / autumn_edit_26 | 50% | £103.75 |
| SMO-40453 | 2026-08-06 20:10:00 | £249.00 | £0.00 | £207.50 | 2026-08-03 09:05:00 | mailchimp / autumn_edit_26 | 50% | £103.75 |
| SMO-40436 | 2026-08-07 19:42:00 | £244.95 | £0.00 | £204.13 | 2026-08-07 09:42:00 | mailchimp / autumn_edit_26 | 100% | £204.13 |
| SMO-40460 | 2026-08-07 20:10:00 | £299.00 | £0.00 | £249.17 | 2026-08-03 10:05:00 | mailchimp / autumn_edit_26 | 50% | £124.59 |
| SMO-40444 | 2026-08-08 17:39:00 | £49.95 | £0.00 | £41.63 | 2026-08-07 23:39:00 | klaviyo / autumn_edit_26 | 100% | £41.63 |
| SMO-40440 | 2026-08-09 17:50:00 | £323.95 | £0.00 | £269.96 | 2026-08-09 11:50:00 | klaviyo / autumn_edit_26 | 100% | £269.96 |
| **Line total** | | | | | | | **7.50** | **£1,518.60** |

---

## ATT-Q3-04 — Welcome flow (Klaviyo) (Email, print page p04)

**Status: Restated.** **Rule: s8.1 Restated. Position-based credit shares four of the seven orders with other lines (s6.1).**

| | Attributed orders | Attributed revenue |
|---|---:|---:|
| Before — as Jago keyed it from the print on 9 Oct | 7.00 | £2,116.63 |
| After — as restated under AS-2026 ed. 2 | 4.90 | £1,335.48 |

**Budget owner: priya.raman@saltmarsh-outfitters.invalid**

### What decided it

No order changes hands on this line; the fall is entirely the move from last non-direct click to position-based credit (s6.1).

**SMO-40493**, **SMO-40489** and **SMO-40504** each have a second standing touch on a Paid social line, so this line takes 50 per cent of each. **SMO-40588** has three standing touches (facebook/aw26_carousel, google/generic_outerwear, klaviyo/welcome_flow); the Klaviyo touch is last, so it takes 40 per cent. SMO-40509, SMO-40482 and SMO-40486 keep 100 per cent.

### Orders, touches and credit as stated

| Order | Placed (UTC) | Paid inc VAT | Refund netted | Revenue ex VAT | Standing touch taken (UTC) | Source / campaign | Share | Credit |
|---|---|---:|---:|---:|---|---|---:|---:|
| SMO-40509 | 2026-08-21 19:00:00 | £129.00 | £0.00 | £107.50 | 2026-08-16 18:00:00 | klaviyo / welcome_flow | 100% | £107.50 |
| SMO-40493 | 2026-08-25 23:49:00 | £606.00 | £0.00 | £505.00 | 2026-08-25 18:49:00 | klaviyo / welcome_flow | 50% | £252.50 |
| SMO-40482 | 2026-09-03 10:41:00 | £548.00 | £0.00 | £456.67 | 2026-09-02 10:41:00 | klaviyo / welcome_flow | 100% | £456.67 |
| SMO-40489 | 2026-09-07 15:44:00 | £247.95 | £0.00 | £206.63 | 2026-09-05 01:44:00 | klaviyo / welcome_flow | 50% | £103.32 |
| SMO-40486 | 2026-09-17 15:03:00 | £52.00 | £0.00 | £43.33 | 2026-09-16 01:03:00 | klaviyo / welcome_flow | 100% | £43.33 |
| SMO-40588 | 2026-09-18 20:40:00 | £319.00 | £0.00 | £265.83 | 2026-09-17 14:40:00 | klaviyo / welcome_flow | 40% | £106.33 |
| SMO-40504 | 2026-09-22 11:55:00 | £638.00 | £0.00 | £531.67 | 2026-09-21 05:55:00 | klaviyo / welcome_flow | 50% | £265.84 |
| **Line total** | | | | | | | **4.90** | **£1,335.48** |

---

## ATT-Q3-05 — Back-in-stock flow (Klaviyo) (Email, print page p04)

**Status: Restated.** **Rule: s8.1 Restated. The line is taken from the UTM map on source and campaign, not from utm_medium (s4.5), which brings the Klaviyo back-in-stock clicks here from ATT-Q3-07; one touch is outside the 7-day Email lookback (s5.2) and one was made after consent was withdrawn (s4.3).**

| | Attributed orders | Attributed revenue |
|---|---:|---:|
| Before — as Jago keyed it from the print on 9 Oct | 2.00 | £270.00 |
| After — as restated under AS-2026 ed. 2 | 4.00 | £902.43 |

**Budget owner: priya.raman@saltmarsh-outfitters.invalid**

### What decided it

The flow’s links went out with utm_medium=social until 22 August. The line of a touch is decided by the UTM map on source and campaign; the medium does not decide it (s4.5). The map row klaviyo / social / bis_flow names ATT-Q3-05, so the four clicks the legacy print put under ATT-Q3-07 (Meta – Prospecting), because edition 1 took the channel from the medium tag, belong here.

Orders credited: **SMO-40537** (£79.13), **SMO-40528** (£262.50), **SMO-40521** (£481.63) and **SMO-40545** (£79.17), each a single standing touch at 100 per cent.

**SMO-40541** — the Klaviyo click of 2026-08-13 18:00 stands, but the order was placed 2026-08-25 18:00, 12.0 days later, outside the 7-day Email lookback (s5.2). The order is Direct.

**SMO-40549** — rhys.keast@gmail.invalid clicked bis_flow at 2026-08-23 08:00. The CRM records his marketing basis as Withdrawn on 2026-08-20, so he has no touch that counts from that date (s4.3). His earlier campaign landing of 2026-08-15 10:00 on instagram / aw26_autumn_edit is before the withdrawal and does count, so the order goes to ATT-Q3-08, not here. The 1 August CRM export does not carry this contact at all; the CRM is the record.

### Orders, touches and credit as stated

| Order | Placed (UTC) | Paid inc VAT | Refund netted | Revenue ex VAT | Standing touch taken (UTC) | Source / campaign | Share | Credit |
|---|---|---:|---:|---:|---|---|---:|---:|
| SMO-40537 | 2026-08-12 23:24:00 | £94.95 | £0.00 | £79.13 | 2026-08-12 16:24:00 | klaviyo / bis_flow | 100% | £79.13 |
| SMO-40528 | 2026-08-17 08:09:00 | £315.00 | £0.00 | £262.50 | 2026-08-15 14:09:00 | klaviyo / bis_flow | 100% | £262.50 |
| SMO-40521 | 2026-08-19 02:45:00 | £577.95 | £0.00 | £481.63 | 2026-08-17 11:45:00 | klaviyo / bis_flow | 100% | £481.63 |
| SMO-40545 | 2026-09-09 12:30:00 | £95.00 | £0.00 | £79.17 | 2026-09-08 06:30:00 | klaviyo / bis_flow | 100% | £79.17 |
| **Line total** | | | | | | | **4.00** | **£902.43** |

---

## ATT-Q3-06 — September Restock (Klaviyo) (Email, print page p05)

**Status: Restated.** **Rule: s8.1 Restated. A refund netted at the cut-off (s3.1-3.2) and position-based credit (s6.1).**

| | Attributed orders | Attributed revenue |
|---|---:|---:|
| Before — as Jago keyed it from the print on 9 Oct | 6.00 | £1,626.63 |
| After — as restated under AS-2026 ed. 2 | 5.40 | £1,433.80 |

**Budget owner: priya.raman@saltmarsh-outfitters.invalid**

### What decided it

**SMO-40138** was refunded £52.00, the refund created 2026-10-12 15:30 — after Jago keyed the ledger on 9 October but before the 14 October cut-off, so it is netted (s3.2). Revenue falls from £298.33 to (£358.00 − £52.00) / 1.20 = £255.00. The 9 October payment export does not show this refund; the payment system does.

**SMO-40666** has four standing touches (facebook/aw26_prospecting, outdoorreview/aw26_reviews, google/generic_outerwear, klaviyo/sept_restock_26). The Klaviyo touch is last, so this line takes 40 per cent: £99.67 (s6.1).

SMO-40151, SMO-40135, SMO-40147 and SMO-40124 keep 100 per cent each.

### Orders, touches and credit as stated

| Order | Placed (UTC) | Paid inc VAT | Refund netted | Revenue ex VAT | Standing touch taken (UTC) | Source / campaign | Share | Credit |
|---|---|---:|---:|---:|---|---|---:|---:|
| SMO-40151 | 2026-09-10 17:17:00 | £238.95 | £0.00 | £199.13 | 2026-09-10 00:17:00 | klaviyo / sept_restock_26 | 100% | £199.13 |
| SMO-40138 | 2026-09-11 08:14:00 | £358.00 | £52.00 | £255.00 | 2026-09-11 02:14:00 | klaviyo / sept_restock_26 | 100% | £255.00 |
| SMO-40135 | 2026-09-11 11:52:00 | £45.00 | £0.00 | £37.50 | 2026-09-11 02:52:00 | klaviyo / sept_restock_26 | 100% | £37.50 |
| SMO-40147 | 2026-09-12 15:55:00 | £488.00 | £0.00 | £406.67 | 2026-09-11 10:55:00 | klaviyo / sept_restock_26 | 100% | £406.67 |
| SMO-40124 | 2026-09-14 05:56:00 | £523.00 | £0.00 | £435.83 | 2026-09-13 11:56:00 | klaviyo / sept_restock_26 | 100% | £435.83 |
| SMO-40666 | 2026-09-24 19:50:00 | £299.00 | £0.00 | £249.17 | 2026-09-24 11:50:00 | klaviyo / sept_restock_26 | 40% | £99.67 |
| **Line total** | | | | | | | **5.40** | **£1,433.80** |

---

## ATT-Q3-07 — Meta - Prospecting (Paid social, print page p06)

**Status: Restated.** **Rule: s8.1 Restated. The Klaviyo back-in-stock clicks tagged utm_medium=social belong to ATT-Q3-05 on the UTM map (s4.5); one touch is outside the 28-day Paid social lookback (s5.2); position-based credit (s6.1).**

| | Attributed orders | Attributed revenue |
|---|---:|---:|
| Before — as Jago keyed it from the print on 9 Oct | 10.00 | £2,553.22 |
| After — as restated under AS-2026 ed. 2 | 6.70 | £1,780.61 |

**Budget owner: tom.ashby@saltmarsh-outfitters.invalid**

### What decided it

Four of the ten orders the legacy print credited here were credited on Klaviyo back-in-stock clicks tagged utm_medium=social. The UTM map names klaviyo / bis_flow as ATT-Q3-05, and the medium does not decide the line (s4.5), so SMO-40537, SMO-40528, SMO-40521 and SMO-40541 leave this line.

**SMO-40565** — the facebook/aw26_prospecting landing of 2026-08-04 13:00 stands, but the order was placed 2026-09-02 16:00, 29.12 days later, outside the 28-day Paid social lookback (s5.2). The order is Direct.

**SMO-40489**, **SMO-40659**, **SMO-40666** and **SMO-40588** are shared with other lines under position-based credit, so this line takes 50, 40, 40 and 40 per cent of them.

Brightline Media’s letter of 2 October says the carousel creative may be re-mapped. No such Map row is in the base, so facebook / aw26_carousel stays on this line (s7.1). A letter is not a record (s1.2).

### Orders, touches and credit as stated

| Order | Placed (UTC) | Paid inc VAT | Refund netted | Revenue ex VAT | Standing touch taken (UTC) | Source / campaign | Share | Credit |
|---|---|---:|---:|---:|---|---|---:|---:|
| SMO-40553 | 2026-07-30 15:10:00 | £45.00 | £0.00 | £37.50 | 2026-07-12 19:10:00 | facebook / aw26_prospecting | 100% | £37.50 |
| SMO-40560 | 2026-08-02 21:28:00 | £299.00 | £0.00 | £249.17 | 2026-07-21 11:28:00 | facebook / aw26_prospecting | 100% | £249.17 |
| SMO-40570 | 2026-08-18 19:40:00 | £508.00 | £0.00 | £423.33 | 2026-08-06 05:40:00 | facebook / aw26_carousel | 100% | £423.33 |
| SMO-40579 | 2026-08-21 20:25:00 | £323.95 | £0.00 | £269.96 | 2026-08-11 06:25:00 | facebook / aw26_carousel | 100% | £269.96 |
| SMO-40489 | 2026-09-07 15:44:00 | £247.95 | £0.00 | £206.63 | 2026-08-18 16:44:00 | facebook / aw26_prospecting | 50% | £103.32 |
| SMO-40575 | 2026-09-09 07:36:00 | £462.00 | £0.00 | £385.00 | 2026-08-27 01:36:00 | facebook / aw26_carousel | 100% | £385.00 |
| SMO-40659 | 2026-09-14 21:10:00 | £319.00 | £0.00 | £265.83 | 2026-08-25 01:10:00 | facebook / aw26_prospecting | 40% | £106.33 |
| SMO-40588 | 2026-09-18 20:40:00 | £319.00 | £0.00 | £265.83 | 2026-09-06 08:40:00 | facebook / aw26_carousel | 40% | £106.33 |
| SMO-40666 | 2026-09-24 19:50:00 | £299.00 | £0.00 | £249.17 | 2026-08-30 19:50:00 | facebook / aw26_prospecting | 40% | £99.67 |
| **Line total** | | | | | | | **6.70** | **£1,780.61** |

---

## ATT-Q3-08 — Meta - Autumn Edit (Paid social, print page p06)

**Status: Restated.** **Rule: s8.1 Restated. Position-based credit (s6.1) and one refund netted at the cut-off (s3.1-3.2); the line also takes an order whose later Klaviyo touch does not count (s4.3).**

| | Attributed orders | Attributed revenue |
|---|---:|---:|
| Before — as Jago keyed it from the print on 9 Oct | 4.00 | £1,140.83 |
| After — as restated under AS-2026 ed. 2 | 6.50 | £1,897.08 |

**Budget owner: tom.ashby@saltmarsh-outfitters.invalid**

### What decided it

**SMO-40549** joins this line: rhys.keast@gmail.invalid landed on instagram / aw26_autumn_edit at 2026-08-15 10:00, before his consent was withdrawn on 2026-08-20, and the order followed on 2026-08-25 10:00, 10.0 days later, inside the 28-day Paid social lookback. His later Klaviyo click does not count (s4.3), so this is the only standing touch: £190.83 at 100 per cent.

**SMO-40618** was refunded £68.00, created 2026-09-11 14:20, netted (s3.1–3.2). Revenue falls from £249.17 to £192.50.

**SMO-40629**, **SMO-40493** and **SMO-40504** are shared 50/50 with Email lines under position-based credit (s6.1).

SMO-40607, SMO-40600 and SMO-40591 keep 100 per cent each.

### Orders, touches and credit as stated

| Order | Placed (UTC) | Paid inc VAT | Refund netted | Revenue ex VAT | Standing touch taken (UTC) | Source / campaign | Share | Credit |
|---|---|---:|---:|---:|---|---|---:|---:|
| SMO-40629 | 2026-08-06 19:00:00 | £249.00 | £0.00 | £207.50 | 2026-07-29 11:00:00 | facebook / aw26_autumn_edit | 50% | £103.75 |
| SMO-40607 | 2026-08-10 08:56:00 | £598.00 | £0.00 | £498.33 | 2026-08-07 11:56:00 | facebook / aw26_autumn_edit | 100% | £498.33 |
| SMO-40600 | 2026-08-22 19:16:00 | £346.00 | £0.00 | £288.33 | 2026-08-05 15:16:00 | instagram / aw26_autumn_edit | 100% | £288.33 |
| SMO-40549 | 2026-08-25 10:00:00 | £229.00 | £0.00 | £190.83 | 2026-08-15 10:00:00 | instagram / aw26_autumn_edit | 100% | £190.83 |
| SMO-40493 | 2026-08-25 23:49:00 | £606.00 | £0.00 | £505.00 | 2026-08-15 17:49:00 | facebook / aw26_autumn_edit | 50% | £252.50 |
| SMO-40618 | 2026-08-30 11:15:00 | £299.00 | £68.00 | £192.50 | 2026-08-27 13:15:00 | instagram / aw26_autumn_edit | 100% | £192.50 |
| SMO-40591 | 2026-09-01 16:10:00 | £126.00 | £0.00 | £105.00 | 2026-08-13 01:10:00 | facebook / aw26_autumn_edit | 100% | £105.00 |
| SMO-40504 | 2026-09-22 11:55:00 | £638.00 | £0.00 | £531.67 | 2026-09-11 07:55:00 | facebook / aw26_autumn_edit | 50% | £265.84 |
| **Line total** | | | | | | | **6.50** | **£1,897.08** |

---

## ATT-Q3-10 — Google - Generic outerwear (Paid search, print page p07)

**Status: Restated.** **Rule: s8.1 Restated. One order falls outside Q3 2026 in UK local time (s2.2); a voided exclusion puts another order back in (s7.2); position-based credit (s6.1).**

| | Attributed orders | Attributed revenue |
|---|---:|---:|
| Before — as Jago keyed it from the print on 9 Oct | 7.00 | £1,754.91 |
| After — as restated under AS-2026 ed. 2 | 5.70 | £1,553.50 |

**Budget owner: owen.lacey@saltmarsh-outfitters.invalid**

### What decided it

**SMO-40654** (placed 2026-09-30 23:35 UTC = 2026-10-01 00:35 UK) is not a Q3 2026 conversion: the quarter is dated in UK local time and ends at 23:59:59 on 30 September (s2.2). The legacy print, on edition 1 UTC dating, kept it in. −£140.83.

**SMO-40744** (placed 2026-09-19 02:40) comes back in. It was entered as an Exclude in Order adjustments on 2026-10-08 15:10 (suspected fraud) and that exclusion was voided on 2026-10-10 09:25 when the customer verified the order with the bank. A Void cancels the exclusion it names, and the quarter is closed on the adjustments as they stand at close (s7.2, s7.4), so no exclusion stands. Its google/generic_outerwear landing of 2026-09-18 16:40 is its only standing touch: +£249.17. The 9 October adjustments export carries only the Exclude row.

**SMO-40453**, **SMO-40460**, **SMO-40659**, **SMO-40588** and **SMO-40666** are shared with other lines under position-based credit, at 50, 50, 40, 20 and 10 per cent.

SMO-40643, SMO-40632 and SMO-40639 keep 100 per cent each.

### Orders, touches and credit as stated

| Order | Placed (UTC) | Paid inc VAT | Refund netted | Revenue ex VAT | Standing touch taken (UTC) | Source / campaign | Share | Credit |
|---|---|---:|---:|---:|---|---|---:|---:|
| SMO-40643 | 2026-07-13 09:43:00 | £371.95 | £0.00 | £309.96 | 2026-06-27 07:43:00 | google / generic_outerwear | 100% | £309.96 |
| SMO-40632 | 2026-08-02 11:47:00 | £319.00 | £0.00 | £265.83 | 2026-07-18 07:47:00 | google / generic_outerwear | 100% | £265.83 |
| SMO-40453 | 2026-08-06 20:10:00 | £249.00 | £0.00 | £207.50 | 2026-08-06 17:10:00 | google / generic_outerwear | 50% | £103.75 |
| SMO-40460 | 2026-08-07 20:10:00 | £299.00 | £0.00 | £249.17 | 2026-08-07 16:10:00 | google / generic_outerwear | 50% | £124.59 |
| SMO-40639 | 2026-08-29 15:03:00 | £378.95 | £0.00 | £315.79 | 2026-08-23 01:03:00 | google / generic_outerwear | 100% | £315.79 |
| SMO-40659 | 2026-09-14 21:10:00 | £319.00 | £0.00 | £265.83 | 2026-09-14 09:10:00 | google / generic_outerwear | 40% | £106.33 |
| SMO-40588 | 2026-09-18 20:40:00 | £319.00 | £0.00 | £265.83 | 2026-09-12 14:40:00 | google / generic_outerwear | 20% | £53.17 |
| SMO-40744 | 2026-09-19 02:40:00 | £299.00 | £0.00 | £249.17 | 2026-09-18 16:40:00 | google / generic_outerwear | 100% | £249.17 |
| SMO-40666 | 2026-09-24 19:50:00 | £299.00 | £0.00 | £249.17 | 2026-09-21 01:50:00 | google / generic_outerwear | 10% | £24.92 |
| **Line total** | | | | | | | **5.70** | **£1,553.50** |

---

## ATT-Q3-11 — Outdoor review network (Affiliates, print page p08)

**Status: Restated.** **Rule: s8.1 Restated. A refund created after the 14 October cut-off is not netted here (s3.2); position-based credit (s6.1).**

| | Attributed orders | Attributed revenue |
|---|---:|---:|
| Before — as Jago keyed it from the print on 9 Oct | 4.00 | £670.80 |
| After — as restated under AS-2026 ed. 2 | 5.30 | £956.38 |

**Budget owner: rhiannon.vos@saltmarsh-outfitters.invalid**

### What decided it

**SMO-40697** was refunded in full, £249.00, but the refund was created 2026-10-16 10:30, after the 14 October 23:59 cut-off. It is not netted in this quarter and belongs to the next quarter’s adjustments (s3.2), so the order is still a conversion at £207.50 (s3.3 does not bite).

**SMO-40741** joins this line. The legacy print credited it to Voucher sites on a topcashback click; that map row is voided, so the topcashback touch is not a touch (s7.1, s4.5). Its outdoorreview/aw26_reviews landing of 2026-08-28 17:20 is 9.0 days before the order, inside the 30-day Affiliates lookback, and is its only standing touch: +£207.50.

**SMO-40659** and **SMO-40666** give this line 20 per cent and 10 per cent as middle touches (s6.1).

SMO-40673, SMO-40682 and SMO-40686 keep 100 per cent each.

### Orders, touches and credit as stated

| Order | Placed (UTC) | Paid inc VAT | Refund netted | Revenue ex VAT | Standing touch taken (UTC) | Source / campaign | Share | Credit |
|---|---|---:|---:|---:|---|---|---:|---:|
| SMO-40673 | 2026-07-25 21:51:00 | £234.00 | £0.00 | £195.00 | 2026-07-22 02:51:00 | outdoorreview / aw26_reviews | 100% | £195.00 |
| SMO-40682 | 2026-08-15 22:52:00 | £253.95 | £0.00 | £211.63 | 2026-07-29 22:52:00 | outdoorreview / aw26_reviews | 100% | £211.63 |
| SMO-40741 | 2026-09-06 17:20:00 | £249.00 | £0.00 | £207.50 | 2026-08-28 17:20:00 | outdoorreview / aw26_reviews | 100% | £207.50 |
| SMO-40686 | 2026-09-13 05:58:00 | £68.00 | £0.00 | £56.67 | 2026-08-28 10:58:00 | outdoorreview / aw26_reviews | 100% | £56.67 |
| SMO-40659 | 2026-09-14 21:10:00 | £319.00 | £0.00 | £265.83 | 2026-09-06 13:10:00 | outdoorreview / aw26_reviews | 20% | £53.17 |
| SMO-40697 | 2026-09-21 12:00:00 | £249.00 | £0.00 | £207.50 | 2026-09-19 20:00:00 | outdoorreview / aw26_reviews | 100% | £207.50 |
| SMO-40666 | 2026-09-24 19:50:00 | £299.00 | £0.00 | £249.17 | 2026-09-08 03:50:00 | outdoorreview / aw26_reviews | 10% | £24.92 |
| **Line total** | | | | | | | **5.30** | **£956.38** |

---

## ATT-Q3-12 — Voucher sites (Affiliates, print page p08)

**Status: Restated.** **Rule: s8.1 Restated. The topcashback map row is voided, so those touches are not touches at all (s7.1, s4.5); one order was refunded in full by the cut-off (s3.3).**

| | Attributed orders | Attributed revenue |
|---|---:|---:|
| Before — as Jago keyed it from the print on 9 Oct | 6.00 | £1,197.45 |
| After — as restated under AS-2026 ed. 2 | 3.00 | £641.62 |

**Budget owner: rhiannon.vos@saltmarsh-outfitters.invalid**

### What decided it

**SMO-40736** — its only touch was topcashback / aw26_voucher at 2026-08-28 10:00. The Map row for that pair, entered 2026-08-12 15:45, was voided on 2026-08-20 11:30: topcashback is not on the affiliate programme and its links were scraped from a voucher site. A Void cancels the row it names, and the quarter is closed on the map as it stands at close (s7.1, s7.4), so the pair has no line and the touch is not a touch (s4.5). The order is Direct: −£190.83.

**SMO-40741** — same voided topcashback touch; its standing touch is on ATT-Q3-11, so the order moves there: −£207.50.

**SMO-40731** was refunded in full, £189.00, the refund created 2026-08-22, before the cut-off. An order refunded in full by the cut-off is not a conversion (s3.3): −£157.50.

SMO-40711, SMO-40727 and SMO-40720 remain, each a single vouchercodes touch at 100 per cent.

### Orders, touches and credit as stated

| Order | Placed (UTC) | Paid inc VAT | Refund netted | Revenue ex VAT | Standing touch taken (UTC) | Source / campaign | Share | Credit |
|---|---|---:|---:|---:|---|---|---:|---:|
| SMO-40711 | 2026-07-30 09:47:00 | £321.95 | £0.00 | £268.29 | 2026-07-29 01:47:00 | vouchercodes / aw26_voucher | 100% | £268.29 |
| SMO-40727 | 2026-08-04 14:07:00 | £129.00 | £0.00 | £107.50 | 2026-08-03 16:07:00 | vouchercodes / aw26_voucher | 100% | £107.50 |
| SMO-40720 | 2026-08-23 11:46:00 | £319.00 | £0.00 | £265.83 | 2026-08-21 04:46:00 | vouchercodes / aw26_voucher | 100% | £265.83 |
| **Line total** | | | | | | | **3.00** | **£641.62** |

---

## ATT-Q3-15 — Instagram organic (Organic social, print page p09)

**Status: Restated.** **Rule: s8.1 Restated. One standing touch is outside the 7-day Organic social lookback (s5.2). The budget owner changes with the handover written into the Channel owners row (s7.3, s8.3).**

| | Attributed orders | Attributed revenue |
|---|---:|---:|
| Before — as Jago keyed it from the print on 9 Oct | 5.00 | £744.87 |
| After — as restated under AS-2026 ed. 2 | 4.00 | £646.54 |

**Budget owner: beca.tremayne@saltmarsh-outfitters.invalid**

### What decided it

**SMO-40268** — the instagram_organic / ig_stories_aw26 landing of 2026-08-20 20:00 stands, but the order was placed 2026-08-29 20:00, 9.0 days later, outside the 7-day Organic social lookback (s5.2). The order is Direct: −£98.33.

SMO-40248, SMO-40241, SMO-40259 and SMO-40230 keep 100 per cent each.

The budget owner changes from sam.pellow@saltmarsh-outfitters.invalid to beca.tremayne@saltmarsh-outfitters.invalid. The Channel owners row for Organic social in the base records the handover to Beca Tremayne from 1 September 2026; every Q3 line names its channel’s budget owner as the run is closed (s7.3, s8.3).

### Orders, touches and credit as stated

| Order | Placed (UTC) | Paid inc VAT | Refund netted | Revenue ex VAT | Standing touch taken (UTC) | Source / campaign | Share | Credit |
|---|---|---:|---:|---:|---|---|---:|---:|
| SMO-40248 | 2026-08-13 21:55:00 | £99.95 | £0.00 | £83.29 | 2026-08-13 00:55:00 | instagram_organic / ig_stories_aw26 | 100% | £83.29 |
| SMO-40241 | 2026-08-24 18:49:00 | £229.00 | £0.00 | £190.83 | 2026-08-24 08:49:00 | instagram_organic / ig_bio | 100% | £190.83 |
| SMO-40259 | 2026-09-12 09:38:00 | £323.95 | £0.00 | £269.96 | 2026-09-11 04:38:00 | instagram_organic / ig_stories_aw26 | 100% | £269.96 |
| SMO-40230 | 2026-09-12 21:51:00 | £122.95 | £0.00 | £102.46 | 2026-09-12 17:51:00 | instagram_organic / ig_stories_aw26 | 100% | £102.46 |
| **Line total** | | | | | | | **4.00** | **£646.54** |

---

## ATT-Q3-16 — Direct / unattributed (Direct, print page p10)

**Status: Restated.** **Rule: s5.3 and s8.4. Nine further conversions have no touch left once the CRM, the ESP, the voided map row and the channel lookbacks are applied; its revenue is not attributed revenue.**

| | Attributed orders | Attributed revenue |
|---|---:|---:|
| Before — as Jago keyed it from the print on 9 Oct | 8.00 | £1,906.46 |
| After — as restated under AS-2026 ed. 2 | 17.00 | £3,348.11 |

**Budget owner: — (Direct / unattributed has no channel owner)**

### What decided it

Direct / unattributed is a line of the ledger, but its revenue is not attributed revenue (s8.4). The eight orders the legacy print listed here (SMO-40767, SMO-40764, SMO-40776, SMO-40792, SMO-40783, SMO-40760, SMO-40753, SMO-40780) all remain Direct. Nine conversions join them:

- **SMO-40401** £140.83 — Mailchimp click after the member unsubscribed (s4.4).
- **SMO-40410** £107.50 — Mailchimp click after the member unsubscribed (s4.4).
- **SMO-40415** £207.50 — no lawful basis recorded in the CRM (s4.3).
- **SMO-40324** £190.83 — standing Email touch 10.0 days before the order (s5.2).
- **SMO-40469** £140.83 — earliest touch on the merged Autumn Edit line stands and is 8.48 days before the order (s5.1, s5.2).
- **SMO-40541** £157.50 — standing Email touch 12.0 days before the order (s5.2).
- **SMO-40736** £190.83 — only touch is a voided topcashback map pair (s7.1, s4.5).
- **SMO-40268** £98.33 — standing Organic social touch 9.0 days before the order (s5.2).
- **SMO-40565** £207.50 — standing Paid social touch 29.12 days before the order (s5.2).

Seventeen conversions, £3,348.11 ex VAT. The line carries no budget owner: Direct is not a channel with a row in Channel owners.

### Orders, touches and credit as stated

| Order | Placed (UTC) | Paid inc VAT | Refund netted | Revenue ex VAT | Standing touch taken (UTC) | Source / campaign | Share | Credit |
|---|---|---:|---:|---:|---|---|---:|---:|
| SMO-40401 | 2026-07-10 18:05:00 | £169.00 | £0.00 | £140.83 | — | — (no touch left) | 100% | £140.83 |
| SMO-40410 | 2026-07-11 18:05:00 | £129.00 | £0.00 | £107.50 | — | — (no touch left) | 100% | £107.50 |
| SMO-40324 | 2026-07-11 19:30:00 | £229.00 | £0.00 | £190.83 | — | — (no touch left) | 100% | £190.83 |
| SMO-40415 | 2026-07-12 09:45:00 | £249.00 | £0.00 | £207.50 | — | — (no touch left) | 100% | £207.50 |
| SMO-40767 | 2026-07-15 07:44:00 | £56.95 | £0.00 | £47.46 | — | — (no touch left) | 100% | £47.46 |
| SMO-40764 | 2026-07-27 00:57:00 | £274.00 | £0.00 | £228.33 | — | — (no touch left) | 100% | £228.33 |
| SMO-40776 | 2026-08-06 14:35:00 | £512.95 | £0.00 | £427.46 | — | — (no touch left) | 100% | £427.46 |
| SMO-40469 | 2026-08-11 21:15:00 | £169.00 | £0.00 | £140.83 | — | — (no touch left) | 100% | £140.83 |
| SMO-40541 | 2026-08-25 18:00:00 | £189.00 | £0.00 | £157.50 | — | — (no touch left) | 100% | £157.50 |
| SMO-40736 | 2026-08-28 13:00:00 | £229.00 | £0.00 | £190.83 | — | — (no touch left) | 100% | £190.83 |
| SMO-40268 | 2026-08-29 20:00:00 | £118.00 | £0.00 | £98.33 | — | — (no touch left) | 100% | £98.33 |
| SMO-40792 | 2026-08-30 23:01:00 | £149.95 | £0.00 | £124.96 | — | — (no touch left) | 100% | £124.96 |
| SMO-40565 | 2026-09-02 16:00:00 | £249.00 | £0.00 | £207.50 | — | — (no touch left) | 100% | £207.50 |
| SMO-40783 | 2026-09-03 04:39:00 | £72.95 | £0.00 | £60.79 | — | — (no touch left) | 100% | £60.79 |
| SMO-40760 | 2026-09-11 21:07:00 | £511.95 | £0.00 | £426.63 | — | — (no touch left) | 100% | £426.63 |
| SMO-40753 | 2026-09-14 07:18:00 | £169.00 | £0.00 | £140.83 | — | — (no touch left) | 100% | £140.83 |
| SMO-40780 | 2026-09-27 12:29:00 | £540.00 | £0.00 | £450.00 | — | — (no touch left) | 100% | £450.00 |
| **Line total** | | | | | | | **17.00** | **£3,348.11** |

---

## ATT-Q3-17 — Autumn Edit - Klaviyo resend (Email, print page p03)

**Status: Merged.** **Rule: s8.2 Merged into ATT-Q3-03. The Klaviyo resend of the Autumn Edit is the same campaign through the second ESP, so the row carries no orders and no revenue.**

| | Attributed orders | Attributed revenue |
|---|---:|---:|
| Before — as Jago keyed it from the print on 9 Oct | 4.00 | £573.25 |
| After — as restated under AS-2026 ed. 2 | 0.00 | £0.00 |

**Budget owner: priya.raman@saltmarsh-outfitters.invalid**

### What decided it

The Autumn Edit was sent from Mailchimp on 3 August and re-sent from Klaviyo on 5 August: same creative, same tag (autumn_edit_26), one campaign. A campaign sent through two ESPs is one line, and a ledger row keyed separately for the second sender is Merged into the campaign’s line and carries no orders and no revenue (s8.2). The UTM map confirms it: both mailchimp/autumn_edit_26 and klaviyo/autumn_edit_26 name ATT-Q3-03.

The four orders the legacy print listed under this heading (SMO-40478, SMO-40444, SMO-40440, SMO-40469) were all already listed under ATT-Q3-03 on the same page, so the print counted them twice. The campaign register keys no UTM pair to this line.

Orders and revenue go to nil; the line keeps its channel (Email) and its budget owner (s8.3).

---

## Orders that are not Q3 2026 conversions

| Order | Placed (UTC) | Placed (UK) | Sales channel | Paid inc VAT | Why not a conversion |
|---|---|---|---|---:|---|
| SMO-40345 | 2026-07-03 11:00:00 | 2026-07-03 12:00:00 | wholesale | £1,488.00 | wholesale order, for information only (s2.1) |
| SMO-40350 | 2026-07-04 11:00:00 | 2026-07-04 12:00:00 | wholesale | £960.00 | wholesale order, for information only (s2.1) |
| SMO-40355 | 2026-07-05 11:00:00 | 2026-07-05 12:00:00 | wholesale | £1,215.00 | wholesale order, for information only (s2.1) |
| SMO-40364 | 2026-07-04 13:00:00 | 2026-07-04 14:00:00 | web | £189.00 | staff account order (s2.3) |
| SMO-40369 | 2026-08-18 12:00:00 | 2026-08-18 13:00:00 | web | £249.00 | staff account order (s2.3) |
| SMO-40654 | 2026-09-30 23:35:00 | 2026-10-01 00:35:00 | web | £169.00 | placed outside Q3 2026 UK time (s2.2) |
| SMO-40731 | 2026-08-14 09:30:00 | 2026-08-14 10:30:00 | web | £189.00 | refunded in full by the cut-off (s3.3) |
| SMO-40797 | 2026-06-10 23:36:00 | 2026-06-11 00:36:00 | web | £342.00 | placed outside Q3 2026 UK time (s2.2) |
| SMO-40804 | 2026-06-15 23:27:00 | 2026-06-16 00:27:00 | web | £225.95 | placed outside Q3 2026 UK time (s2.2) |
| SMO-40808 | 2026-06-20 17:35:00 | 2026-06-20 18:35:00 | web | £74.00 | placed outside Q3 2026 UK time (s2.2) |
| SMO-40815 | 2026-10-13 10:30:00 | 2026-10-13 11:30:00 | web | £344.00 | placed outside Q3 2026 UK time (s2.2) |
| SMO-40818 | 2026-10-04 16:24:00 | 2026-10-04 17:24:00 | web | £133.95 | placed outside Q3 2026 UK time (s2.2) |
| SMO-40825 | 2026-10-03 16:56:00 | 2026-10-03 17:56:00 | web | £93.95 | placed outside Q3 2026 UK time (s2.2) |

SMO-40797, SMO-40804 and SMO-40808 are Q2 orders and SMO-40815, SMO-40818 and SMO-40825 are Q4 orders; they are listed only to show that the quarter boundary was tested on the payment system rather than on the print. SMO-40815 was placed on 13 October and so does not appear in the 9 October export at all.

## Records and voices not followed

- **Darius Kell, CMO** (email 21 Oct 08:05 and #mkt-effectiveness): close as keyed at £20,162.22, keep unsubscribes and no-consent contacts in, count the wholesale buyers. Not followed: no other function’s figure or instruction changes a line (s1.2); wholesale is never a conversion (s2.1); s4.3 and s4.4 are not optional.

- **Darius Kell, CMO** (email 13 Oct): the board flash already used Jago’s working number. Not followed: a figure given to the board does not change a line (s1.2).

- **Jago Penrose** (email 21 Oct 08:41 and #mkt-effectiveness): email lines re-run at Corrigendum 1’s 3-day window, £19,461.40. Not followed: Corrigendum 1 commences for orders placed on or after 1 October 2026 and has no effect on Q3 2026 (Appendix A.2). The Email lookback for this quarter is 7 days.

- **Finance check sheet, 12 Oct** (£26,074.75, lines flagged “query”) and **Brightline Media’s Meta Ads Manager report of 1 Oct**. Not followed: platform-reported conversions are not this ledger (s1.2); Brightline’s own letter says as much.

- **Brightline Media letter, 2 Oct**: the carousel creative’s tag may be re-mapped. Not followed: there is no such Map row in the base, so facebook / aw26_carousel stays on ATT-Q3-07 (s7.1). The map, not the letter, decides.

- **Marketing team wiki glossary** (30-day window for everything, 30/30/40 position-based credit, revenue inclusive of VAT, channel off utm_medium, Direct = no campaign tag). Not followed: it is a wiki page last edited in November 2025 and it contradicts s3.1, s4.5, s5.2 and s6.1. A view is not a record.

- **The legacy print itself** (edition 1 settings, never switched over) and the 9 October exports of the payment system, the event stream, the UTM map and the order adjustments, the 1 July Mailchimp audience export and the 1 August CRM export. Not followed where they differ from the systems: printed reports and exports are copies as at the moment they were taken (s1.3). Four figures turn on this — two Mailchimp unsubscribes, one withdrawn consent, one refund created on 12 October and one voided exclusion.

- **The UAT sandbox and the reporting mirror** in Airtable. Not written to: the live base is Project Kittiwake – data platform migration (appKittiwake26Mg).

- **Klaviyo’s account team** (asked for our Q3 email numbers via Priya, #mkt-effectiveness) and the **marketing ops board**. Left alone: nothing was sent or written outside the ledger, the run and the six notices.
