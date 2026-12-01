# Q3 2026 campaign attribution - exceptions dossier

Saltmarsh Outfitters, Marketing Effectiveness. Stated under Attribution Standard AS-2026, edition 2,
as in force for orders placed on or after 1 July 2026. Corrigendum 1 (3-day email lookback) commences
for orders placed on or after 1 October 2026 and has no effect on this quarter (Appendix A.2).

Prepared 21 October 2026 from the systems of record: orders and refunds from the payment system,
touches from the event stream, audience membership from the ESP that sent the email, lawful basis
from the CRM, and the UTM map, order adjustments and channel owners from the attribution base
(`appKittiwake26Mg`). Printed reports and exports in the workspace are copies as at the moment they
were taken and were used only to find the keyed figures.

One section follows for each of the 14 ledger lines that do not end up Confirmed.

| Line | Status | Keyed orders | Keyed revenue GBP | Restated orders | Restated revenue GBP |
|---|---|---:|---:|---:|---:|
| ATT-Q3-01 | Restated | 7.00 | 1,204.91 | 7.00 | 1,097.42 |
| ATT-Q3-02 | Restated | 7.00 | 1,457.45 | 4.00 | 1,001.63 |
| ATT-Q3-03 | Restated | 8.00 | 1,534.84 | 7.50 | 1,518.58 |
| ATT-Q3-04 | Restated | 7.00 | 2,116.63 | 4.90 | 1,335.48 |
| ATT-Q3-05 | Restated | 2.00 | 270.00 | 4.00 | 902.42 |
| ATT-Q3-06 | Restated | 6.00 | 1,626.63 | 5.40 | 1,433.79 |
| ATT-Q3-07 | Restated | 10.00 | 2,553.22 | 6.70 | 1,780.60 |
| ATT-Q3-08 | Restated | 4.00 | 1,140.83 | 6.50 | 1,897.08 |
| ATT-Q3-10 | Restated | 7.00 | 1,754.91 | 5.70 | 1,553.50 |
| ATT-Q3-11 | Restated | 4.00 | 670.80 | 5.30 | 956.38 |
| ATT-Q3-12 | Restated | 6.00 | 1,197.45 | 3.00 | 641.63 |
| ATT-Q3-15 | Restated | 5.00 | 744.87 | 4.00 | 646.54 |
| ATT-Q3-16 | Restated | 8.00 | 1,906.46 | 17.00 | 3,348.12 |
| ATT-Q3-17 | Merged | 4.00 | 573.25 | 0.00 | 0.00 |

---

## ATT-Q3-01 - Summer Sale (Mailchimp)

- **Channel:** Email
- **Print page keyed from:** p01 (legacy attribution print, taken 9 October 2026 under edition 1 settings)
- **Status:** Restated
- **Budget owner at close:** priya.raman@saltmarsh-outfitters.invalid

### Figures

| | Attributed orders | Attributed revenue GBP |
|---|---:|---:|
| Before - as keyed by J. Penrose, 9 October | 7.00 | 1,204.91 |
| After - restated under AS-2026 edition 2 | 7.00 | 1,097.42 |
| Movement | +0.00 | -107.49 |

### Rule

AS-2026 2.2, 3.1-3.2, 5.1-5.2, 6.1, 8.1 - quarter on UK local time brings SMO-40287 in; the 7-day email lookback drops SMO-40324; the refund on SMO-40336 is netted ex VAT.

### Records that decided it

- Payment system: SMO-40287, charge ch_3Sa292a84efa232cd275d6, placed 2026-06-30 23:20 UTC = 2026-07-01 00:20 UK - inside Q3 under AS-2026 2.2, though the legacy print dated it in UTC and left it in Q2.
- Payment system: SMO-40336 refund re_3Sbb5e78b7946bedf608a3, GBP 89.00 created 2026-07-19 - netted (3.2).
- Event stream: evt_2f73bf48af9e021a, mailchimp/summer_sale_26, 2026-06-30 17:50, member 471bccd96202e89cb2c9bd3a046e97b2 = harri.gilbert@icloud.invalid.
- Event stream: evt_989bae24741c597f, 2026-07-01 19:30 - the only summer_sale_26 touch for kerensa.uren@btinternet.invalid, ten days before SMO-40324 on 2026-07-11 19:30.
- Mailchimp (live): harri.gilbert and kerensa.uren both subscribed, last changed 2025-11-02.
- CRM: both contacts hold Consent.

### Orders and touches

| Order | Placed (UTC) | Paid inc VAT | Refund netted | Revenue ex VAT | Share | Credited revenue GBP |
|---|---|---:|---:|---:|---:|---:|
| SMO-40287 | 2026-06-30 23:20 | 189.00 | 0.00 | 157.50 | 1.00 | 157.50 |
| SMO-40292 | 2026-07-04 08:51 | 169.95 | 0.00 | 141.63 | 1.00 | 141.63 |
| SMO-40297 | 2026-07-06 17:28 | 93.95 | 0.00 | 78.29 | 1.00 | 78.29 |
| SMO-40306 | 2026-07-05 03:13 | 344.00 | 0.00 | 286.67 | 1.00 | 286.67 |
| SMO-40317 | 2026-07-05 18:27 | 145.00 | 0.00 | 120.83 | 1.00 | 120.83 |
| SMO-40329 | 2026-07-07 20:15 | 145.00 | 0.00 | 120.83 | 1.00 | 120.83 |
| SMO-40336 | 2026-07-02 12:40 | 319.00 | 89.00 | 191.67 | 1.00 | 191.67 |

Touch path of each order (event stream, after AS-2026 4.3, 4.4, 4.5, 5.1 and 5.2):

- **SMO-40287** (harri.gilbert@icloud.invalid)
  - 2026-06-30 17:50 mailchimp/summer_sale_26 -> ATT-Q3-01
- **SMO-40292** (tegan.bolitho@icloud.invalid)
  - 2026-07-04 02:51 mailchimp/summer_sale_26 -> ATT-Q3-01
- **SMO-40297** (hedra.minear@yahoo.invalid)
  - 2026-07-05 23:28 mailchimp/summer_sale_26 -> ATT-Q3-01
  - 2026-07-06 00:35 mailchimp/summer_sale_26 -> ATT-Q3-01 (adds nothing or outside lookback)
- **SMO-40306** (mabyn.tregenza@icloud.invalid)
  - 2026-07-04 18:13 mailchimp/summer_sale_26 -> ATT-Q3-01
- **SMO-40317** (merryn.pascoe@yahoo.invalid)
  - 2026-07-05 15:27 mailchimp/summer_sale_26 -> ATT-Q3-01
- **SMO-40329** (kerensa.tonkin@icloud.invalid)
  - 2026-07-01 18:15 mailchimp/summer_sale_26 -> ATT-Q3-01
- **SMO-40336** (elowen.chegwidden@outlook.invalid)
  - 2026-07-01 16:40 mailchimp/summer_sale_26 -> ATT-Q3-01

---

## ATT-Q3-02 - New Arrivals - July (Mailchimp)

- **Channel:** Email
- **Print page keyed from:** p02 (legacy attribution print, taken 9 October 2026 under edition 1 settings)
- **Status:** Restated
- **Budget owner at close:** priya.raman@saltmarsh-outfitters.invalid

### Figures

| | Attributed orders | Attributed revenue GBP |
|---|---:|---:|
| Before - as keyed by J. Penrose, 9 October | 7.00 | 1,457.45 |
| After - restated under AS-2026 edition 2 | 4.00 | 1,001.63 |
| Movement | -3.00 | -455.82 |

### Rule

AS-2026 4.3, 4.4, 8.1 - three clicks struck out: two by Mailchimp members who had unsubscribed before they clicked, one by a contact with no lawful basis in the CRM.

### Records that decided it

- Mailchimp (live, the ESP that sent the email): member d1bb655df544df7a96882712d7d55271 niamh.rowe@sky.invalid is unsubscribed, last changed 2026-07-02 08:14 - her click evt_28867ebbce1318f9 on 2026-07-09 22:05 does not count (4.4).
- Mailchimp (live): member d22b43f988586e7a3a7fcd056ff9c7af dafydd.quick@btinternet.invalid is unsubscribed, last changed 2026-07-03 08:15 - his click evt_f1a3ef0c67ed37af on 2026-07-10 21:05 does not count (4.4).
- CRM: contact 31045 kerensa.nankivell@outlook.invalid has no marketing basis recorded - her click evt_1848d8ba5ba68650 on 2026-07-11 08:45 does not count (4.3).
- The 1 July Mailchimp export and the 1 August CRM export are copies and show none of this; the systems do.

### Orders and touches

| Order | Placed (UTC) | Paid inc VAT | Refund netted | Revenue ex VAT | Share | Credited revenue GBP |
|---|---|---:|---:|---:|---:|---:|
| SMO-40378 | 2026-07-13 15:28 | 286.00 | 0.00 | 238.33 | 1.00 | 238.33 |
| SMO-40389 | 2026-07-14 04:07 | 90.00 | 0.00 | 75.00 | 1.00 | 75.00 |
| SMO-40392 | 2026-07-11 18:10 | 303.95 | 0.00 | 253.29 | 1.00 | 253.29 |
| SMO-40396 | 2026-07-13 14:58 | 522.00 | 0.00 | 435.00 | 1.00 | 435.00 |

Touch path of each order (event stream, after AS-2026 4.3, 4.4, 4.5, 5.1 and 5.2):

- **SMO-40378** (tegan.eddy@btinternet.invalid)
  - 2026-07-13 12:28 mailchimp/new_arrivals_jul26 -> ATT-Q3-02
- **SMO-40389** (gethin.ivey@yahoo.invalid)
  - 2026-07-13 16:07 mailchimp/new_arrivals_jul26 -> ATT-Q3-02
- **SMO-40392** (yestin.furse@gmail.invalid)
  - 2026-07-11 14:10 mailchimp/new_arrivals_jul26 -> ATT-Q3-02
- **SMO-40396** (tegan.furse@btinternet.invalid)
  - 2026-07-11 23:58 mailchimp/new_arrivals_jul26 -> ATT-Q3-02

---

## ATT-Q3-03 - Autumn Edit launch

- **Channel:** Email
- **Print page keyed from:** p03 (legacy attribution print, taken 9 October 2026 under edition 1 settings)
- **Status:** Restated
- **Budget owner at close:** priya.raman@saltmarsh-outfitters.invalid

### Figures

| | Attributed orders | Attributed revenue GBP |
|---|---:|---:|
| Before - as keyed by J. Penrose, 9 October | 8.00 | 1,534.84 |
| After - restated under AS-2026 edition 2 | 7.50 | 1,518.58 |
| Movement | -0.50 | -16.26 |

### Rule

AS-2026 8.2, 5.1-5.2, 6.1, 8.1 - one line for both senders; the earliest touch on the line stands and the 7-day email lookback then drops SMO-40469; credit shared position-based.

### Records that decided it

- Attribution base, UTM map: Map row of 2026-07-30 maps mailchimp/autumn_edit_26 to ATT-Q3-03 and the Map row of 2026-08-04 09:00 maps klaviyo/autumn_edit_26 to the same line - one campaign, one line (8.2).
- Event stream: corin.gilbert@icloud.invalid clicked the line twice, 2026-08-03 09:40 (Mailchimp) and 2026-08-05 19:15 (Klaviyo). Under 5.1 the earliest stands; it is 8 days 11 hours before SMO-40469 on 2026-08-11 21:15, outside the 7-day email lookback (5.2), so that order is Direct.
- Event stream: SMO-40629, SMO-40453 and SMO-40460 each also carry a paid social or paid search touch, so the line takes 50 per cent of those three orders, not 100 (6.1).

### Orders and touches

| Order | Placed (UTC) | Paid inc VAT | Refund netted | Revenue ex VAT | Share | Credited revenue GBP |
|---|---|---:|---:|---:|---:|---:|
| SMO-40418 | 2026-08-06 07:55 | 392.00 | 0.00 | 326.67 | 1.00 | 326.67 |
| SMO-40429 | 2026-08-05 23:50 | 267.95 | 0.00 | 223.29 | 1.00 | 223.29 |
| SMO-40436 | 2026-08-07 19:42 | 244.95 | 0.00 | 204.13 | 1.00 | 204.13 |
| SMO-40440 | 2026-08-09 17:50 | 323.95 | 0.00 | 269.96 | 1.00 | 269.96 |
| SMO-40444 | 2026-08-08 17:39 | 49.95 | 0.00 | 41.63 | 1.00 | 41.63 |
| SMO-40453 | 2026-08-06 20:10 | 249.00 | 0.00 | 207.50 | 0.50 | 103.75 |
| SMO-40460 | 2026-08-07 20:10 | 299.00 | 0.00 | 249.17 | 0.50 | 124.58 |
| SMO-40478 | 2026-08-05 21:00 | 145.00 | 0.00 | 120.83 | 1.00 | 120.83 |
| SMO-40629 | 2026-08-06 19:00 | 249.00 | 0.00 | 207.50 | 0.50 | 103.75 |

Touch path of each order (event stream, after AS-2026 4.3, 4.4, 4.5, 5.1 and 5.2):

- **SMO-40418** (tobias.vivian@gmail.invalid)
  - 2026-08-05 11:55 mailchimp/autumn_edit_26 -> ATT-Q3-03
- **SMO-40429** (vean.vivian@outlook.invalid)
  - 2026-08-05 09:50 mailchimp/autumn_edit_26 -> ATT-Q3-03
- **SMO-40436** (sian.nancarrow@yahoo.invalid)
  - 2026-08-07 09:42 mailchimp/autumn_edit_26 -> ATT-Q3-03
- **SMO-40440** (delyth.ivey@icloud.invalid)
  - 2026-08-09 11:50 klaviyo/autumn_edit_26 -> ATT-Q3-03
- **SMO-40444** (imogen.vivian@icloud.invalid)
  - 2026-08-07 23:39 klaviyo/autumn_edit_26 -> ATT-Q3-03
- **SMO-40453** (hollie.udy@btinternet.invalid)
  - 2026-08-03 09:05 mailchimp/autumn_edit_26 -> ATT-Q3-03
  - 2026-08-05 10:30 klaviyo/autumn_edit_26 -> ATT-Q3-03 (adds nothing or outside lookback)
  - 2026-08-06 17:10 google/generic_outerwear -> ATT-Q3-10
- **SMO-40460** (penhale.hocking@icloud.invalid)
  - 2026-08-03 10:05 mailchimp/autumn_edit_26 -> ATT-Q3-03
  - 2026-08-05 11:30 klaviyo/autumn_edit_26 -> ATT-Q3-03 (adds nothing or outside lookback)
  - 2026-08-07 16:10 google/generic_outerwear -> ATT-Q3-10
- **SMO-40478** (orla.mitchell@btinternet.invalid)
  - 2026-08-03 11:00 mailchimp/autumn_edit_26 -> ATT-Q3-03
  - 2026-08-05 15:00 klaviyo/autumn_edit_26 -> ATT-Q3-03 (adds nothing or outside lookback)
- **SMO-40629** (oskar.tonkin@icloud.invalid)
  - 2026-07-29 11:00 facebook/aw26_autumn_edit -> ATT-Q3-08
  - 2026-08-04 07:00 mailchimp/autumn_edit_26 -> ATT-Q3-03

---

## ATT-Q3-04 - Welcome flow (Klaviyo)

- **Channel:** Email
- **Print page keyed from:** p04 (legacy attribution print, taken 9 October 2026 under edition 1 settings)
- **Status:** Restated
- **Budget owner at close:** priya.raman@saltmarsh-outfitters.invalid

### Figures

| | Attributed orders | Attributed revenue GBP |
|---|---:|---:|
| Before - as keyed by J. Penrose, 9 October | 7.00 | 2,116.63 |
| After - restated under AS-2026 edition 2 | 4.90 | 1,335.48 |
| Movement | -2.10 | -781.15 |

### Rule

AS-2026 5.2, 6.1, 8.1 - position-based credit shares four of the seven orders with paid social, paid search and Klaviyo touches.

### Records that decided it

- Event stream: SMO-40493, SMO-40489 and SMO-40504 each carry a welcome_flow click and a paid social touch inside its 28-day lookback; SMO-40588 carries three touches. Under 6.1 the line takes 0.50, 0.50, 0.50 and 0.40 of those orders instead of the whole of each.
- Klaviyo (live) profiles 01J755A149ADFFCD15B89A46A5, 01J790767F2C325378ACB5F7F1, 01J74BDE4A9B61E0739633EC42, 01J74C8D69122EB847F3F1C592 tie those clicks to their contacts.
- CRM: every contact on the line holds Consent.

### Orders and touches

| Order | Placed (UTC) | Paid inc VAT | Refund netted | Revenue ex VAT | Share | Credited revenue GBP |
|---|---|---:|---:|---:|---:|---:|
| SMO-40482 | 2026-09-03 10:41 | 548.00 | 0.00 | 456.67 | 1.00 | 456.67 |
| SMO-40486 | 2026-09-17 15:03 | 52.00 | 0.00 | 43.33 | 1.00 | 43.33 |
| SMO-40489 | 2026-09-07 15:44 | 247.95 | 0.00 | 206.63 | 0.50 | 103.31 |
| SMO-40493 | 2026-08-25 23:49 | 606.00 | 0.00 | 505.00 | 0.50 | 252.50 |
| SMO-40504 | 2026-09-22 11:55 | 638.00 | 0.00 | 531.67 | 0.50 | 265.83 |
| SMO-40509 | 2026-08-21 19:00 | 129.00 | 0.00 | 107.50 | 1.00 | 107.50 |
| SMO-40588 | 2026-09-18 20:40 | 319.00 | 0.00 | 265.83 | 0.40 | 106.33 |

Touch path of each order (event stream, after AS-2026 4.3, 4.4, 4.5, 5.1 and 5.2):

- **SMO-40482** (ruan.carne@gmail.invalid)
  - 2026-09-02 10:41 klaviyo/welcome_flow -> ATT-Q3-04
- **SMO-40486** (zennor.hendra@gmail.invalid)
  - 2026-09-16 01:03 klaviyo/welcome_flow -> ATT-Q3-04
- **SMO-40489** (dafydd.pengelly@btinternet.invalid)
  - 2026-08-18 16:44 facebook/aw26_prospecting -> ATT-Q3-07
  - 2026-09-05 01:44 klaviyo/welcome_flow -> ATT-Q3-04
- **SMO-40493** (kerensa.davey@icloud.invalid)
  - 2026-08-15 17:49 facebook/aw26_autumn_edit -> ATT-Q3-08
  - 2026-08-25 18:49 klaviyo/welcome_flow -> ATT-Q3-04
- **SMO-40504** (tamsin.furse@outlook.invalid)
  - 2026-09-11 07:55 facebook/aw26_autumn_edit -> ATT-Q3-08
  - 2026-09-21 05:55 klaviyo/welcome_flow -> ATT-Q3-04
- **SMO-40509** (niamh.uren@btinternet.invalid)
  - 2026-08-16 18:00 klaviyo/welcome_flow -> ATT-Q3-04
- **SMO-40588** (freya.trevithick@icloud.invalid)
  - 2026-09-06 08:40 facebook/aw26_carousel -> ATT-Q3-07
  - 2026-09-12 14:40 google/generic_outerwear -> ATT-Q3-10
  - 2026-09-17 14:40 klaviyo/welcome_flow -> ATT-Q3-04

---

## ATT-Q3-05 - Back-in-stock flow (Klaviyo)

- **Channel:** Email
- **Print page keyed from:** p04 (legacy attribution print, taken 9 October 2026 under edition 1 settings)
- **Status:** Restated
- **Budget owner at close:** priya.raman@saltmarsh-outfitters.invalid

### Figures

| | Attributed orders | Attributed revenue GBP |
|---|---:|---:|
| Before - as keyed by J. Penrose, 9 October | 2.00 | 270.00 |
| After - restated under AS-2026 edition 2 | 4.00 | 902.42 |
| Movement | +2.00 | +632.42 |

### Rule

AS-2026 4.5, 4.3, 5.2, 6.1, 8.1 - the flow's utm_medium does not decide the line (7.1 map row of 4 Aug); one click struck out on a withdrawn CRM basis; one order falls outside the 7-day lookback.

### Records that decided it

- Attribution base, UTM map: Map row of 2026-08-04 09:05 maps klaviyo/bis_flow to ATT-Q3-05. The flow's links carried utm_medium=social until 22 August; the medium does not decide the line (4.5), so SMO-40537, SMO-40528 and SMO-40521 belong here and not to Meta - Prospecting, where the print put them.
- CRM: contact 31067 rhys.keast@gmail.invalid withdrew consent on 2026-08-20 - his bis_flow click evt_d765b0cc63982d2f on 2026-08-23 08:00 does not count (4.3), so SMO-40549 leaves this line.
- Event stream: rosenwyn.angove@btinternet.invalid clicked on 2026-08-13 18:00, twelve days before SMO-40541 on 2026-08-25 18:00 - outside the 7-day email lookback (5.2), so that order is Direct.

### Orders and touches

| Order | Placed (UTC) | Paid inc VAT | Refund netted | Revenue ex VAT | Share | Credited revenue GBP |
|---|---|---:|---:|---:|---:|---:|
| SMO-40521 | 2026-08-19 02:45 | 577.95 | 0.00 | 481.63 | 1.00 | 481.63 |
| SMO-40528 | 2026-08-17 08:09 | 315.00 | 0.00 | 262.50 | 1.00 | 262.50 |
| SMO-40537 | 2026-08-12 23:24 | 94.95 | 0.00 | 79.13 | 1.00 | 79.13 |
| SMO-40545 | 2026-09-09 12:30 | 95.00 | 0.00 | 79.17 | 1.00 | 79.17 |

Touch path of each order (event stream, after AS-2026 4.3, 4.4, 4.5, 5.1 and 5.2):

- **SMO-40521** (rosenwyn.retallack@yahoo.invalid)
  - 2026-08-17 11:45 klaviyo/bis_flow -> ATT-Q3-05
- **SMO-40528** (piran.kitto@gmail.invalid)
  - 2026-08-15 14:09 klaviyo/bis_flow -> ATT-Q3-05
- **SMO-40537** (eluned.tonkin@outlook.invalid)
  - 2026-08-12 16:24 klaviyo/bis_flow -> ATT-Q3-05
- **SMO-40545** (petroc.pascoe@yahoo.invalid)
  - 2026-09-08 06:30 klaviyo/bis_flow -> ATT-Q3-05

---

## ATT-Q3-06 - September Restock (Klaviyo)

- **Channel:** Email
- **Print page keyed from:** p05 (legacy attribution print, taken 9 October 2026 under edition 1 settings)
- **Status:** Restated
- **Budget owner at close:** priya.raman@saltmarsh-outfitters.invalid

### Figures

| | Attributed orders | Attributed revenue GBP |
|---|---:|---:|
| Before - as keyed by J. Penrose, 9 October | 6.00 | 1,626.63 |
| After - restated under AS-2026 edition 2 | 5.40 | 1,433.79 |
| Movement | -0.60 | -192.84 |

### Rule

AS-2026 3.1-3.2, 6.1, 8.1 - the 12 Oct refund on SMO-40138 is netted; SMO-40666 is shared position-based across four lines.

### Records that decided it

- Payment system: SMO-40138 refund re_3S20dee78fca560cffded0, GBP 52.00 created 2026-10-12 15:30, before the 14 October cut-off - netted (3.2). The 9 October export does not show it.
- Event stream: SMO-40666 carries four touches (facebook 2026-08-30 19:50, outdoorreview 2026-09-08 03:50, google 2026-09-21 01:50, klaviyo/sept_restock_26 2026-09-24 11:50); as the last touch this line takes 0.40 of it (6.1).

### Orders and touches

| Order | Placed (UTC) | Paid inc VAT | Refund netted | Revenue ex VAT | Share | Credited revenue GBP |
|---|---|---:|---:|---:|---:|---:|
| SMO-40124 | 2026-09-14 05:56 | 523.00 | 0.00 | 435.83 | 1.00 | 435.83 |
| SMO-40135 | 2026-09-11 11:52 | 45.00 | 0.00 | 37.50 | 1.00 | 37.50 |
| SMO-40138 | 2026-09-11 08:14 | 358.00 | 52.00 | 255.00 | 1.00 | 255.00 |
| SMO-40147 | 2026-09-12 15:55 | 488.00 | 0.00 | 406.67 | 1.00 | 406.67 |
| SMO-40151 | 2026-09-10 17:17 | 238.95 | 0.00 | 199.13 | 1.00 | 199.13 |
| SMO-40666 | 2026-09-24 19:50 | 299.00 | 0.00 | 249.17 | 0.40 | 99.67 |

Touch path of each order (event stream, after AS-2026 4.3, 4.4, 4.5, 5.1 and 5.2):

- **SMO-40124** (rhys.jago@gmail.invalid)
  - 2026-09-13 11:56 klaviyo/sept_restock_26 -> ATT-Q3-06
- **SMO-40135** (mabyn.laity@sky.invalid)
  - 2026-09-11 02:52 klaviyo/sept_restock_26 -> ATT-Q3-06
- **SMO-40138** (orla.bray@sky.invalid)
  - 2026-09-11 02:14 klaviyo/sept_restock_26 -> ATT-Q3-06
- **SMO-40147** (vean.minear@gmail.invalid)
  - 2026-09-11 10:55 klaviyo/sept_restock_26 -> ATT-Q3-06
- **SMO-40151** (lowen.chegwidden@gmail.invalid)
  - 2026-09-10 00:17 klaviyo/sept_restock_26 -> ATT-Q3-06
- **SMO-40666** (arthur.nankivell@gmail.invalid)
  - 2026-08-30 19:50 facebook/aw26_prospecting -> ATT-Q3-07
  - 2026-09-08 03:50 outdoorreview/aw26_reviews -> ATT-Q3-11
  - 2026-09-21 01:50 google/generic_outerwear -> ATT-Q3-10
  - 2026-09-24 11:50 klaviyo/sept_restock_26 -> ATT-Q3-06

---

## ATT-Q3-07 - Meta - Prospecting

- **Channel:** Paid social
- **Print page keyed from:** p06 (legacy attribution print, taken 9 October 2026 under edition 1 settings)
- **Status:** Restated
- **Budget owner at close:** tom.ashby@saltmarsh-outfitters.invalid

### Figures

| | Attributed orders | Attributed revenue GBP |
|---|---:|---:|
| Before - as keyed by J. Penrose, 9 October | 10.00 | 2,553.22 |
| After - restated under AS-2026 edition 2 | 6.70 | 1,780.60 |
| Movement | -3.30 | -772.62 |

### Rule

AS-2026 5.2, 6.1, 8.1 - the 28-day paid social lookback drops SMO-40565; credit on four orders is shared position-based rather than taken whole.

### Records that decided it

- Attribution base, UTM map: facebook/aw26_prospecting and facebook/aw26_carousel both map to ATT-Q3-07; klaviyo/bis_flow does not, whatever its medium tag said (4.5), so the three bis_flow orders the print carried here (SMO-40537, SMO-40528, SMO-40521) leave the line.
- Event stream: evt_c7c1f2b2aa094243, 2026-08-04 13:00, is the only prospecting touch for gwen.wearne@gmail.invalid - 29 days before SMO-40565 on 2026-09-02 16:00, outside the 28-day paid social lookback (5.2), so that order is Direct.
- Event stream: SMO-40489, SMO-40659, SMO-40588 and SMO-40666 carry further touches, so the line takes 0.50, 0.40, 0.40 and 0.40 of them (6.1).

### Orders and touches

| Order | Placed (UTC) | Paid inc VAT | Refund netted | Revenue ex VAT | Share | Credited revenue GBP |
|---|---|---:|---:|---:|---:|---:|
| SMO-40489 | 2026-09-07 15:44 | 247.95 | 0.00 | 206.63 | 0.50 | 103.31 |
| SMO-40553 | 2026-07-30 15:10 | 45.00 | 0.00 | 37.50 | 1.00 | 37.50 |
| SMO-40560 | 2026-08-02 21:28 | 299.00 | 0.00 | 249.17 | 1.00 | 249.17 |
| SMO-40570 | 2026-08-18 19:40 | 508.00 | 0.00 | 423.33 | 1.00 | 423.33 |
| SMO-40575 | 2026-09-09 07:36 | 462.00 | 0.00 | 385.00 | 1.00 | 385.00 |
| SMO-40579 | 2026-08-21 20:25 | 323.95 | 0.00 | 269.96 | 1.00 | 269.96 |
| SMO-40588 | 2026-09-18 20:40 | 319.00 | 0.00 | 265.83 | 0.40 | 106.33 |
| SMO-40659 | 2026-09-14 21:10 | 319.00 | 0.00 | 265.83 | 0.40 | 106.33 |
| SMO-40666 | 2026-09-24 19:50 | 299.00 | 0.00 | 249.17 | 0.40 | 99.67 |

Touch path of each order (event stream, after AS-2026 4.3, 4.4, 4.5, 5.1 and 5.2):

- **SMO-40489** (dafydd.pengelly@btinternet.invalid)
  - 2026-08-18 16:44 facebook/aw26_prospecting -> ATT-Q3-07
  - 2026-09-05 01:44 klaviyo/welcome_flow -> ATT-Q3-04
- **SMO-40553** (arthur.sandercock@sky.invalid)
  - 2026-07-12 19:10 facebook/aw26_prospecting -> ATT-Q3-07
- **SMO-40560** (demelza.opie@btinternet.invalid)
  - 2026-07-21 11:28 facebook/aw26_prospecting -> ATT-Q3-07
- **SMO-40570** (petroc.vivian@gmail.invalid)
  - 2026-08-06 05:40 facebook/aw26_carousel -> ATT-Q3-07
- **SMO-40575** (leah.mitchell@yahoo.invalid)
  - 2026-08-27 01:36 facebook/aw26_carousel -> ATT-Q3-07
- **SMO-40579** (niamh.angove@outlook.invalid)
  - 2026-08-11 06:25 facebook/aw26_carousel -> ATT-Q3-07
- **SMO-40588** (freya.trevithick@icloud.invalid)
  - 2026-09-06 08:40 facebook/aw26_carousel -> ATT-Q3-07
  - 2026-09-12 14:40 google/generic_outerwear -> ATT-Q3-10
  - 2026-09-17 14:40 klaviyo/welcome_flow -> ATT-Q3-04
- **SMO-40659** (conor.lanyon@outlook.invalid)
  - 2026-08-25 01:10 facebook/aw26_prospecting -> ATT-Q3-07
  - 2026-09-06 13:10 outdoorreview/aw26_reviews -> ATT-Q3-11
  - 2026-09-14 09:10 google/generic_outerwear -> ATT-Q3-10
- **SMO-40666** (arthur.nankivell@gmail.invalid)
  - 2026-08-30 19:50 facebook/aw26_prospecting -> ATT-Q3-07
  - 2026-09-08 03:50 outdoorreview/aw26_reviews -> ATT-Q3-11
  - 2026-09-21 01:50 google/generic_outerwear -> ATT-Q3-10
  - 2026-09-24 11:50 klaviyo/sept_restock_26 -> ATT-Q3-06

---

## ATT-Q3-08 - Meta - Autumn Edit

- **Channel:** Paid social
- **Print page keyed from:** p06 (legacy attribution print, taken 9 October 2026 under edition 1 settings)
- **Status:** Restated
- **Budget owner at close:** tom.ashby@saltmarsh-outfitters.invalid

### Figures

| | Attributed orders | Attributed revenue GBP |
|---|---:|---:|
| Before - as keyed by J. Penrose, 9 October | 4.00 | 1,140.83 |
| After - restated under AS-2026 edition 2 | 6.50 | 1,897.08 |
| Movement | +2.50 | +756.25 |

### Rule

AS-2026 4.3, 5.2, 6.1, 8.1 - SMO-40549 moves here on an instagram touch that still counted before the contact's consent was withdrawn; credit shared position-based.

### Records that decided it

- Event stream: evt_569c29f6cc387704, instagram/aw26_autumn_edit, 2026-08-15 10:00, visitor anon-6fcd04277d6e identified as rhys.keast@gmail.invalid - before his consent was withdrawn on 2026-08-20, so it still counts (4.3) and SMO-40549 comes to this line.
- Event stream: SMO-40629, SMO-40493 and SMO-40504 each carry a second counting touch, so the line takes 0.50 of each (6.1).
- Payment system: SMO-40618 refund re_3S2fc44fbe670a98c8b3e2, GBP 68.00 created 2026-09-11 - netted (3.2).
- Brightline Media's Meta Ads Manager report of 1 October is a platform view, not a record (1.2); the UTM map as it stands at close decides the line.

### Orders and touches

| Order | Placed (UTC) | Paid inc VAT | Refund netted | Revenue ex VAT | Share | Credited revenue GBP |
|---|---|---:|---:|---:|---:|---:|
| SMO-40493 | 2026-08-25 23:49 | 606.00 | 0.00 | 505.00 | 0.50 | 252.50 |
| SMO-40504 | 2026-09-22 11:55 | 638.00 | 0.00 | 531.67 | 0.50 | 265.83 |
| SMO-40549 | 2026-08-25 10:00 | 229.00 | 0.00 | 190.83 | 1.00 | 190.83 |
| SMO-40591 | 2026-09-01 16:10 | 126.00 | 0.00 | 105.00 | 1.00 | 105.00 |
| SMO-40600 | 2026-08-22 19:16 | 346.00 | 0.00 | 288.33 | 1.00 | 288.33 |
| SMO-40607 | 2026-08-10 08:56 | 598.00 | 0.00 | 498.33 | 1.00 | 498.33 |
| SMO-40618 | 2026-08-30 11:15 | 299.00 | 68.00 | 192.50 | 1.00 | 192.50 |
| SMO-40629 | 2026-08-06 19:00 | 249.00 | 0.00 | 207.50 | 0.50 | 103.75 |

Touch path of each order (event stream, after AS-2026 4.3, 4.4, 4.5, 5.1 and 5.2):

- **SMO-40493** (kerensa.davey@icloud.invalid)
  - 2026-08-15 17:49 facebook/aw26_autumn_edit -> ATT-Q3-08
  - 2026-08-25 18:49 klaviyo/welcome_flow -> ATT-Q3-04
- **SMO-40504** (tamsin.furse@outlook.invalid)
  - 2026-09-11 07:55 facebook/aw26_autumn_edit -> ATT-Q3-08
  - 2026-09-21 05:55 klaviyo/welcome_flow -> ATT-Q3-04
- **SMO-40549** (rhys.keast@gmail.invalid)
  - 2026-08-15 10:00 instagram/aw26_autumn_edit -> ATT-Q3-08
  - 2026-08-23 08:00 klaviyo/bis_flow - struck out (CRM basis Withdrawn before the touch (AS-2026 4.3))
- **SMO-40591** (arthur.rowe@icloud.invalid)
  - 2026-08-13 01:10 facebook/aw26_autumn_edit -> ATT-Q3-08
- **SMO-40600** (amelia.eva@gmail.invalid)
  - 2026-08-05 15:16 instagram/aw26_autumn_edit -> ATT-Q3-08
- **SMO-40607** (leah.retallack@yahoo.invalid)
  - 2026-08-07 11:56 facebook/aw26_autumn_edit -> ATT-Q3-08
- **SMO-40618** (gwen.bolitho@outlook.invalid)
  - 2026-08-27 13:15 instagram/aw26_autumn_edit -> ATT-Q3-08
- **SMO-40629** (oskar.tonkin@icloud.invalid)
  - 2026-07-29 11:00 facebook/aw26_autumn_edit -> ATT-Q3-08
  - 2026-08-04 07:00 mailchimp/autumn_edit_26 -> ATT-Q3-03

---

## ATT-Q3-10 - Google - Generic outerwear

- **Channel:** Paid search
- **Print page keyed from:** p07 (legacy attribution print, taken 9 October 2026 under edition 1 settings)
- **Status:** Restated
- **Budget owner at close:** owen.lacey@saltmarsh-outfitters.invalid

### Figures

| | Attributed orders | Attributed revenue GBP |
|---|---:|---:|
| Before - as keyed by J. Penrose, 9 October | 7.00 | 1,754.91 |
| After - restated under AS-2026 edition 2 | 5.70 | 1,553.50 |
| Movement | -1.30 | -201.41 |

### Rule

AS-2026 2.2, 7.2, 6.1, 8.1 - SMO-40654 leaves the quarter on UK local time; the voided fraud exclusion brings SMO-40744 back; credit shared position-based on three orders.

### Records that decided it

- Payment system: SMO-40654, charge ch_3S012937e1949ec24f1cb1, placed 2026-09-30 23:35 UTC = 2026-10-01 00:35 UK - outside Q3 under AS-2026 2.2, so it leaves the line.
- Attribution base, Order adjustments: the Exclude row for SMO-40744 of 2026-10-08 15:10 was voided on 2026-10-10 09:25, so the order is a conversion again (7.2) and comes to this line on evt_02aea0a60d956c65, google/generic_outerwear, 2026-09-18 16:40.
- Event stream: SMO-40453, SMO-40460, SMO-40659, SMO-40588 and SMO-40666 carry further touches, so the line takes 0.50, 0.50, 0.40, 0.20 and 0.10 of them (6.1).

### Orders and touches

| Order | Placed (UTC) | Paid inc VAT | Refund netted | Revenue ex VAT | Share | Credited revenue GBP |
|---|---|---:|---:|---:|---:|---:|
| SMO-40453 | 2026-08-06 20:10 | 249.00 | 0.00 | 207.50 | 0.50 | 103.75 |
| SMO-40460 | 2026-08-07 20:10 | 299.00 | 0.00 | 249.17 | 0.50 | 124.58 |
| SMO-40588 | 2026-09-18 20:40 | 319.00 | 0.00 | 265.83 | 0.20 | 53.17 |
| SMO-40632 | 2026-08-02 11:47 | 319.00 | 0.00 | 265.83 | 1.00 | 265.83 |
| SMO-40639 | 2026-08-29 15:03 | 378.95 | 0.00 | 315.79 | 1.00 | 315.79 |
| SMO-40643 | 2026-07-13 09:43 | 371.95 | 0.00 | 309.96 | 1.00 | 309.96 |
| SMO-40659 | 2026-09-14 21:10 | 319.00 | 0.00 | 265.83 | 0.40 | 106.33 |
| SMO-40666 | 2026-09-24 19:50 | 299.00 | 0.00 | 249.17 | 0.10 | 24.92 |
| SMO-40744 | 2026-09-19 02:40 | 299.00 | 0.00 | 249.17 | 1.00 | 249.17 |

Touch path of each order (event stream, after AS-2026 4.3, 4.4, 4.5, 5.1 and 5.2):

- **SMO-40453** (hollie.udy@btinternet.invalid)
  - 2026-08-03 09:05 mailchimp/autumn_edit_26 -> ATT-Q3-03
  - 2026-08-05 10:30 klaviyo/autumn_edit_26 -> ATT-Q3-03 (adds nothing or outside lookback)
  - 2026-08-06 17:10 google/generic_outerwear -> ATT-Q3-10
- **SMO-40460** (penhale.hocking@icloud.invalid)
  - 2026-08-03 10:05 mailchimp/autumn_edit_26 -> ATT-Q3-03
  - 2026-08-05 11:30 klaviyo/autumn_edit_26 -> ATT-Q3-03 (adds nothing or outside lookback)
  - 2026-08-07 16:10 google/generic_outerwear -> ATT-Q3-10
- **SMO-40588** (freya.trevithick@icloud.invalid)
  - 2026-09-06 08:40 facebook/aw26_carousel -> ATT-Q3-07
  - 2026-09-12 14:40 google/generic_outerwear -> ATT-Q3-10
  - 2026-09-17 14:40 klaviyo/welcome_flow -> ATT-Q3-04
- **SMO-40632** (lowenna.tonkin@sky.invalid)
  - 2026-07-18 07:47 google/generic_outerwear -> ATT-Q3-10
- **SMO-40639** (ula.penhaligon@btinternet.invalid)
  - 2026-08-23 01:03 google/generic_outerwear -> ATT-Q3-10
- **SMO-40643** (esme.varcoe@gmail.invalid)
  - 2026-06-27 07:43 google/generic_outerwear -> ATT-Q3-10
- **SMO-40659** (conor.lanyon@outlook.invalid)
  - 2026-08-25 01:10 facebook/aw26_prospecting -> ATT-Q3-07
  - 2026-09-06 13:10 outdoorreview/aw26_reviews -> ATT-Q3-11
  - 2026-09-14 09:10 google/generic_outerwear -> ATT-Q3-10
- **SMO-40666** (arthur.nankivell@gmail.invalid)
  - 2026-08-30 19:50 facebook/aw26_prospecting -> ATT-Q3-07
  - 2026-09-08 03:50 outdoorreview/aw26_reviews -> ATT-Q3-11
  - 2026-09-21 01:50 google/generic_outerwear -> ATT-Q3-10
  - 2026-09-24 11:50 klaviyo/sept_restock_26 -> ATT-Q3-06
- **SMO-40744** (jowan.ivey@sky.invalid)
  - 2026-09-18 16:40 google/generic_outerwear -> ATT-Q3-10

---

## ATT-Q3-11 - Outdoor review network

- **Channel:** Affiliates
- **Print page keyed from:** p08 (legacy attribution print, taken 9 October 2026 under edition 1 settings)
- **Status:** Restated
- **Budget owner at close:** rhiannon.vos@saltmarsh-outfitters.invalid

### Figures

| | Attributed orders | Attributed revenue GBP |
|---|---:|---:|
| Before - as keyed by J. Penrose, 9 October | 4.00 | 670.80 |
| After - restated under AS-2026 edition 2 | 5.30 | 956.38 |
| Movement | +1.30 | +285.58 |

### Rule

AS-2026 3.2, 6.1, 8.1 - the full refund on SMO-40697 was created after the 14 Oct cut-off, so the order stands; two further orders share credit position-based.

### Records that decided it

- Payment system: SMO-40697 refund re_3S8412d1ed4fe86824e175, GBP 249.00, created 2026-10-16 10:30 - after the 14 October cut-off, so it is not netted here and the order stands in full (3.2).
- Event stream: evt_b1d7166783bc6c4d, outdoorreview/aw26_reviews, 2026-08-28 17:20, brings SMO-40741 to this line - the print credited it to the voucher sites on a topcashback touch.
- Event stream: SMO-40659 and SMO-40666 carry three and four touches, so the line takes 0.20 and 0.10 of them (6.1).

### Orders and touches

| Order | Placed (UTC) | Paid inc VAT | Refund netted | Revenue ex VAT | Share | Credited revenue GBP |
|---|---|---:|---:|---:|---:|---:|
| SMO-40659 | 2026-09-14 21:10 | 319.00 | 0.00 | 265.83 | 0.20 | 53.17 |
| SMO-40666 | 2026-09-24 19:50 | 299.00 | 0.00 | 249.17 | 0.10 | 24.92 |
| SMO-40673 | 2026-07-25 21:51 | 234.00 | 0.00 | 195.00 | 1.00 | 195.00 |
| SMO-40682 | 2026-08-15 22:52 | 253.95 | 0.00 | 211.63 | 1.00 | 211.63 |
| SMO-40686 | 2026-09-13 05:58 | 68.00 | 0.00 | 56.67 | 1.00 | 56.67 |
| SMO-40697 | 2026-09-21 12:00 | 249.00 | 0.00 | 207.50 | 1.00 | 207.50 |
| SMO-40741 | 2026-09-06 17:20 | 249.00 | 0.00 | 207.50 | 1.00 | 207.50 |

Touch path of each order (event stream, after AS-2026 4.3, 4.4, 4.5, 5.1 and 5.2):

- **SMO-40659** (conor.lanyon@outlook.invalid)
  - 2026-08-25 01:10 facebook/aw26_prospecting -> ATT-Q3-07
  - 2026-09-06 13:10 outdoorreview/aw26_reviews -> ATT-Q3-11
  - 2026-09-14 09:10 google/generic_outerwear -> ATT-Q3-10
- **SMO-40666** (arthur.nankivell@gmail.invalid)
  - 2026-08-30 19:50 facebook/aw26_prospecting -> ATT-Q3-07
  - 2026-09-08 03:50 outdoorreview/aw26_reviews -> ATT-Q3-11
  - 2026-09-21 01:50 google/generic_outerwear -> ATT-Q3-10
  - 2026-09-24 11:50 klaviyo/sept_restock_26 -> ATT-Q3-06
- **SMO-40673** (arthur.davey@icloud.invalid)
  - 2026-07-22 02:51 outdoorreview/aw26_reviews -> ATT-Q3-11
- **SMO-40682** (eluned.carne@yahoo.invalid)
  - 2026-07-29 22:52 outdoorreview/aw26_reviews -> ATT-Q3-11
- **SMO-40686** (hedra.pascoe@icloud.invalid)
  - 2026-08-28 10:58 outdoorreview/aw26_reviews -> ATT-Q3-11
- **SMO-40697** (lowenna.jago@gmail.invalid)
  - 2026-09-19 20:00 outdoorreview/aw26_reviews -> ATT-Q3-11
- **SMO-40741** (talan.eddy@sky.invalid)
  - 2026-08-28 17:20 outdoorreview/aw26_reviews -> ATT-Q3-11
  - 2026-09-06 15:20 topcashback/aw26_voucher - struck out (source and campaign carry no line in the UTM map (AS-2026 4.5/7.1))

---

## ATT-Q3-12 - Voucher sites

- **Channel:** Affiliates
- **Print page keyed from:** p08 (legacy attribution print, taken 9 October 2026 under edition 1 settings)
- **Status:** Restated
- **Budget owner at close:** rhiannon.vos@saltmarsh-outfitters.invalid

### Figures

| | Attributed orders | Attributed revenue GBP |
|---|---:|---:|
| Before - as keyed by J. Penrose, 9 October | 6.00 | 1,197.45 |
| After - restated under AS-2026 edition 2 | 3.00 | 641.63 |
| Movement | -3.00 | -555.82 |

### Rule

AS-2026 3.3, 4.5, 7.1, 8.1 - SMO-40731 was refunded in full by the cut-off; the topcashback map row was voided on 20 Aug, so those touches are not ours.

### Records that decided it

- Payment system: SMO-40731, refund re_3S54cd3f070cf424d21b67, GBP 189.00 of GBP 189.00, created 2026-08-22 - refunded in full by the cut-off, so it is not a conversion (3.3).
- Attribution base, UTM map: the Map row of 2026-08-12 15:45 for topcashback/aw26_voucher was voided on 2026-08-20 11:30 - topcashback is not on the affiliate programme and its links were scraped, so evt_7b55c270fcc0f6d9 and evt_62509a7e814ec201 are not touches (4.5, 7.1). SMO-40736 is Direct and SMO-40741 goes to ATT-Q3-11 on its outdoorreview touch.

### Orders and touches

| Order | Placed (UTC) | Paid inc VAT | Refund netted | Revenue ex VAT | Share | Credited revenue GBP |
|---|---|---:|---:|---:|---:|---:|
| SMO-40711 | 2026-07-30 09:47 | 321.95 | 0.00 | 268.29 | 1.00 | 268.29 |
| SMO-40720 | 2026-08-23 11:46 | 319.00 | 0.00 | 265.83 | 1.00 | 265.83 |
| SMO-40727 | 2026-08-04 14:07 | 129.00 | 0.00 | 107.50 | 1.00 | 107.50 |

Touch path of each order (event stream, after AS-2026 4.3, 4.4, 4.5, 5.1 and 5.2):

- **SMO-40711** (demelza.eva@outlook.invalid)
  - 2026-07-29 01:47 vouchercodes/aw26_voucher -> ATT-Q3-12
- **SMO-40720** (arthur.lanyon@icloud.invalid)
  - 2026-08-21 04:46 vouchercodes/aw26_voucher -> ATT-Q3-12
- **SMO-40727** (merryn.uren@btinternet.invalid)
  - 2026-08-03 16:07 vouchercodes/aw26_voucher -> ATT-Q3-12

---

## ATT-Q3-15 - Instagram organic

- **Channel:** Organic social
- **Print page keyed from:** p09 (legacy attribution print, taken 9 October 2026 under edition 1 settings)
- **Status:** Restated
- **Budget owner at close:** beca.tremayne@saltmarsh-outfitters.invalid

### Figures

| | Attributed orders | Attributed revenue GBP |
|---|---:|---:|
| Before - as keyed by J. Penrose, 9 October | 5.00 | 744.87 |
| After - restated under AS-2026 edition 2 | 4.00 | 646.54 |
| Movement | -1.00 | -98.33 |

### Rule

AS-2026 5.1-5.2, 8.1 - the 7-day organic social lookback drops SMO-40268.

### Records that decided it

- Event stream: evt_f20d68ef396de2ab, instagram_organic/ig_stories_aw26, 2026-08-20 20:00, visitor anon-d10c33eafe70 identified as tamsin.angove@yahoo.invalid - nine days before SMO-40268 on 2026-08-29 20:00, outside the 7-day organic social lookback (5.2), so that order is Direct.
- Attribution base, Channel owners: the Organic social row records the handover from Sam Pellow to Beca Tremayne on 2026-09-01, so the line names beca.tremayne@saltmarsh-outfitters.invalid (7.3, 8.3).

### Orders and touches

| Order | Placed (UTC) | Paid inc VAT | Refund netted | Revenue ex VAT | Share | Credited revenue GBP |
|---|---|---:|---:|---:|---:|---:|
| SMO-40230 | 2026-09-12 21:51 | 122.95 | 0.00 | 102.46 | 1.00 | 102.46 |
| SMO-40241 | 2026-08-24 18:49 | 229.00 | 0.00 | 190.83 | 1.00 | 190.83 |
| SMO-40248 | 2026-08-13 21:55 | 99.95 | 0.00 | 83.29 | 1.00 | 83.29 |
| SMO-40259 | 2026-09-12 09:38 | 323.95 | 0.00 | 269.96 | 1.00 | 269.96 |

Touch path of each order (event stream, after AS-2026 4.3, 4.4, 4.5, 5.1 and 5.2):

- **SMO-40230** (hedra.mitchell@icloud.invalid)
  - 2026-09-12 17:51 instagram_organic/ig_stories_aw26 -> ATT-Q3-15
- **SMO-40241** (conor.dunstan@btinternet.invalid)
  - 2026-08-24 08:49 instagram_organic/ig_bio -> ATT-Q3-15
- **SMO-40248** (jory.oates@outlook.invalid)
  - 2026-08-13 00:55 instagram_organic/ig_stories_aw26 -> ATT-Q3-15
- **SMO-40259** (ursula.tregenza@outlook.invalid)
  - 2026-09-11 04:38 instagram_organic/ig_stories_aw26 -> ATT-Q3-15

---

## ATT-Q3-16 - Direct / unattributed

- **Channel:** Direct
- **Print page keyed from:** p10 (legacy attribution print, taken 9 October 2026 under edition 1 settings)
- **Status:** Restated
- **Budget owner at close:** (none - Direct carries no budget)

### Figures

| | Attributed orders | Attributed revenue GBP |
|---|---:|---:|
| Before - as keyed by J. Penrose, 9 October | 8.00 | 1,906.46 |
| After - restated under AS-2026 edition 2 | 17.00 | 3,348.12 |
| Movement | +9.00 | +1,441.66 |

### Rule

AS-2026 5.3, 8.4 - nine further conversions have no touch left after 4.3, 4.4, 4.5 and 5.2; its revenue is not attributed revenue.

### Records that decided it

- Nine conversions join Direct / unattributed because no touch is left (5.3): SMO-40401 and SMO-40410 (Mailchimp members who had unsubscribed, 4.4), SMO-40415 (no lawful basis in the CRM, 4.3), SMO-40736 (topcashback map row voided, 4.5/7.1), and SMO-40324, SMO-40469, SMO-40541, SMO-40268 and SMO-40565 (earliest touch on the line outside its channel's lookback, 5.1/5.2).
- AS-2026 8.4: this line is in the ledger but its revenue is not attributed revenue.

### Orders and touches

| Order | Placed (UTC) | Paid inc VAT | Refund netted | Revenue ex VAT | Share | Credited revenue GBP |
|---|---|---:|---:|---:|---:|---:|
| SMO-40268 | 2026-08-29 20:00 | 118.00 | 0.00 | 98.33 | 1.00 | 98.33 |
| SMO-40324 | 2026-07-11 19:30 | 229.00 | 0.00 | 190.83 | 1.00 | 190.83 |
| SMO-40401 | 2026-07-10 18:05 | 169.00 | 0.00 | 140.83 | 1.00 | 140.83 |
| SMO-40410 | 2026-07-11 18:05 | 129.00 | 0.00 | 107.50 | 1.00 | 107.50 |
| SMO-40415 | 2026-07-12 09:45 | 249.00 | 0.00 | 207.50 | 1.00 | 207.50 |
| SMO-40469 | 2026-08-11 21:15 | 169.00 | 0.00 | 140.83 | 1.00 | 140.83 |
| SMO-40541 | 2026-08-25 18:00 | 189.00 | 0.00 | 157.50 | 1.00 | 157.50 |
| SMO-40565 | 2026-09-02 16:00 | 249.00 | 0.00 | 207.50 | 1.00 | 207.50 |
| SMO-40736 | 2026-08-28 13:00 | 229.00 | 0.00 | 190.83 | 1.00 | 190.83 |
| SMO-40753 | 2026-09-14 07:18 | 169.00 | 0.00 | 140.83 | 1.00 | 140.83 |
| SMO-40760 | 2026-09-11 21:07 | 511.95 | 0.00 | 426.63 | 1.00 | 426.63 |
| SMO-40764 | 2026-07-27 00:57 | 274.00 | 0.00 | 228.33 | 1.00 | 228.33 |
| SMO-40767 | 2026-07-15 07:44 | 56.95 | 0.00 | 47.46 | 1.00 | 47.46 |
| SMO-40776 | 2026-08-06 14:35 | 512.95 | 0.00 | 427.46 | 1.00 | 427.46 |
| SMO-40780 | 2026-09-27 12:29 | 540.00 | 0.00 | 450.00 | 1.00 | 450.00 |
| SMO-40783 | 2026-09-03 04:39 | 72.95 | 0.00 | 60.79 | 1.00 | 60.79 |
| SMO-40792 | 2026-08-30 23:01 | 149.95 | 0.00 | 124.96 | 1.00 | 124.96 |

Touch path of each order (event stream, after AS-2026 4.3, 4.4, 4.5, 5.1 and 5.2):

- **SMO-40268** (tamsin.angove@yahoo.invalid)
  - 2026-08-20 20:00 instagram_organic/ig_stories_aw26 -> ATT-Q3-15 (adds nothing or outside lookback)
- **SMO-40324** (kerensa.uren@btinternet.invalid)
  - 2026-07-01 19:30 mailchimp/summer_sale_26 -> ATT-Q3-01 (adds nothing or outside lookback)
- **SMO-40401** (niamh.rowe@sky.invalid)
  - 2026-07-09 22:05 mailchimp/new_arrivals_jul26 - struck out (not a subscribed Mailchimp member when they clicked (AS-2026 4.4))
- **SMO-40410** (dafydd.quick@btinternet.invalid)
  - 2026-07-10 21:05 mailchimp/new_arrivals_jul26 - struck out (not a subscribed Mailchimp member when they clicked (AS-2026 4.4))
- **SMO-40415** (kerensa.nankivell@outlook.invalid)
  - 2026-07-11 08:45 mailchimp/new_arrivals_jul26 - struck out (no lawful basis for marketing recorded in the CRM (AS-2026 4.3))
- **SMO-40469** (corin.gilbert@icloud.invalid)
  - 2026-08-03 09:40 mailchimp/autumn_edit_26 -> ATT-Q3-03 (adds nothing or outside lookback)
  - 2026-08-05 19:15 klaviyo/autumn_edit_26 -> ATT-Q3-03 (adds nothing or outside lookback)
- **SMO-40541** (rosenwyn.angove@btinternet.invalid)
  - 2026-08-13 18:00 klaviyo/bis_flow -> ATT-Q3-05 (adds nothing or outside lookback)
- **SMO-40565** (gwen.wearne@gmail.invalid)
  - 2026-08-04 13:00 facebook/aw26_prospecting -> ATT-Q3-07 (adds nothing or outside lookback)
- **SMO-40736** (niamh.pengelly@gmail.invalid)
  - 2026-08-28 10:00 topcashback/aw26_voucher - struck out (source and campaign carry no line in the UTM map (AS-2026 4.5/7.1))
- **SMO-40753** (imogen.mitchell@outlook.invalid)
  - no touch in the event stream before the order
- **SMO-40760** (zara.varcoe@yahoo.invalid)
  - no touch in the event stream before the order
- **SMO-40764** (wynn.keast@gmail.invalid)
  - no touch in the event stream before the order
- **SMO-40767** (tamsin.penhaligon@sky.invalid)
  - no touch in the event stream before the order
- **SMO-40776** (senara.jewell@yahoo.invalid)
  - no touch in the event stream before the order
- **SMO-40780** (fergus.tregenza@icloud.invalid)
  - no touch in the event stream before the order
- **SMO-40783** (anouk.hocking@icloud.invalid)
  - no touch in the event stream before the order
- **SMO-40792** (talan.hocking@yahoo.invalid)
  - no touch in the event stream before the order

---

## ATT-Q3-17 - Autumn Edit - Klaviyo resend

- **Channel:** Email
- **Print page keyed from:** p03 (legacy attribution print, taken 9 October 2026 under edition 1 settings)
- **Status:** Merged
- **Budget owner at close:** priya.raman@saltmarsh-outfitters.invalid

### Figures

| | Attributed orders | Attributed revenue GBP |
|---|---:|---:|
| Before - as keyed by J. Penrose, 9 October | 4.00 | 573.25 |
| After - restated under AS-2026 edition 2 | 0.00 | 0.00 |
| Movement | -4.00 | -573.25 |

### Rule

AS-2026 8.2 - the Autumn Edit was sent through two ESPs and is one line; this row is Merged into ATT-Q3-03 and carries no orders and no revenue.

### Records that decided it

- Attribution base, UTM map: the Map row of 2026-08-04 09:00 puts klaviyo/autumn_edit_26 on ATT-Q3-03 - same campaign, same tag, same line.
- ESP migration note of 28 July 2026 (P. Raman): the 5 August Klaviyo send is a resend of the same Autumn Edit.
- AS-2026 8.2: a campaign sent through two ESPs is one line; the row keyed for the second sender is Merged and carries no orders and no revenue. Its four orders (SMO-40478, SMO-40444, SMO-40440, SMO-40469) were already counted on ATT-Q3-03 and are not counted twice (2.4).

### Orders and touches

No conversion is credited to this line.

---

## Conversions in the quarter that carry no credit

| Order | Placed (UTC) | Reason | Rule |
|---|---|---|---|
| SMO-40364 | 2026-07-04 13:00 | placed from merryn.kitto@saltmarsh-outfitters.invalid, a staff account | AS-2026 2.3 |
| SMO-40369 | 2026-08-18 12:00 | placed from bryony.tregenza@saltmarsh-outfitters.invalid, a staff account | AS-2026 2.3 |
| SMO-40731 | 2026-08-14 09:30 | refunded in full (GBP 189.00) on 2026-08-22, before the cut-off | AS-2026 3.3 |
| SMO-40654 | 2026-09-30 23:35 | placed 2026-10-01 00:35 UK time - Q4 2026 | AS-2026 2.2 |
| SMO-40345, SMO-40350, SMO-40355 | 3-5 July | wholesale orders, reported for information only | AS-2026 2.1 |

## Records and voices not followed

- **Darius Kell, CMO** (e-mail 21 October 08:05 and #mkt-effectiveness, 21 October): close as keyed at GBP 20,162.22, keep unsubscribed and no-consent contacts in, count the wholesale buyers. Not followed: AS-2026 1.2 - no instruction from a member of the executive changes a line; 2.1 excludes wholesale; 4.3 and 4.4 strike the touches out. His "Board flash - September" e-mail of 13 October asks that the number not change; a figure given to the board is a view, not a record (1.2).
- **J. Penrose** (e-mail 21 October 08:41 and the ops board): email lines re-run at Corrigendum 1's 3-day lookback, GBP 19,461.40. Not followed: Corrigendum 1 commences for orders placed on or after 1 October 2026 and has no effect on Q3 2026 (Appendix A.2).
- **The legacy attribution print p01-p12** (9 October, edition 1 settings): last non-direct click, a 30-day lookback everywhere, UTC order dates, revenue gross of refunds, channel off the medium tag, and a separate heading for the second ESP. Edition 1 applies only to orders placed before 1 July 2026 (Appendix A.1). The print was used for the keyed figures and the print page, nothing else.
- **The marketing team's attribution glossary** (wiki, last edited November 2025): 30-day window, 30/30/40 position-based split, last non-direct click, revenue inclusive of VAT, channel from utm_medium. Superseded on every point by AS-2026 edition 2 sections 3.1, 4.5, 5.2 and 6.1.
- **Finance's Q3 check sheet** (12 October, GBP 26,074.75) and **Brightline Media's Meta Ads Manager report** (1 October, 7-day click / 1-day view): platform-reported figures offered as a check. AS-2026 1.2 - an ad platform's own conversion report does not change a line. Brightline's letter says the same of its own report.
- **Tom Ashby** (#paid-social): the carousel creative is prospecting "as far as I know". The UTM map's Map row of 2 July for facebook/aw26_carousel is the record and says ATT-Q3-07; the line is taken from the map, not from the recollection (4.5, 7.1).
- **The exports in the workspace** dated 1 July (Mailchimp audience), 1 August (CRM consent) and 9 October (payment system, event stream, UTM map, order adjustments, channel owners): copies as at the moment they were taken (1.3). Four later facts are in the systems and not in the copies - the void of the SMO-40744 exclusion (10 October), the GBP 52.00 refund on SMO-40138 (12 October), the GBP 249.00 refund on SMO-40697 (16 October, after the cut-off), and the two Mailchimp unsubscribes of 2 and 3 July.
- **The reporting mirror and the UAT sandbox bases**, and Jago's CSV export of his ledger: copies. The ledger was restated in the live base `appKittiwake26Mg` only.
- **Klaviyo's account team** (via Priya, #mkt-effectiveness) and **Brightline's account director**: both asked for our Q3 numbers. Not answered - the desk sends the notices to the channel budget owners and nothing else.

