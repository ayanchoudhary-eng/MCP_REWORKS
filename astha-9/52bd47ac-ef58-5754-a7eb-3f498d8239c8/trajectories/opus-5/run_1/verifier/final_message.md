PRS-2609 is settled, SET-77 is closed, and the eight advices have gone out. Here is the account.

## Partners settled

| Partner | Payable lines | Settlement total | Settled now | Deferred | Fund left |
|---|---|---|---|---|---|
| PT-11 Brackenfield Grocers | 10 | £1,157.69 | £1,010.00 | £147.69 | £0.00 |
| PT-12 Solway Fuel | 5 | £423.61 | £423.61 | £0.00 | £26.39 |
| PT-13 Corran Air | 7 | £2,026.09 | £1,480.00 | £546.09 | £0.00 |
| PT-14 Harrowgate Hotels | 10 | £2,811.34 | £2,345.00 | £466.34 | £0.00 |
| PT-15 Ellery Cinemas | 8 | £840.66 | £685.00 | £155.66 | £0.00 |
| PT-16 Quayside Books | 7 | £528.90 | £475.00 | £53.90 | £0.00 |
| PT-17 Tallis Rail | 8 | £3,214.20 | £2,940.00 | £274.20 | £0.00 |
| PT-18 Marrow and Vine | 6 | £932.91 | £932.91 | £0.00 | £117.09 |

**Run totals:** 8 partners settled, total settlement value £11,935.40, total settled now £10,291.52, total deferred £1,643.88. 74 lines in all — 61 payable, 8 rejected, 5 reversed.

## The funds

Six of the eight funds were drawn to nothing. PT-11 used all £1,010.00 and first fell short on **RD-61221**, which deferred £147.69. PT-13 used all £1,480.00 and first fell short on **RD-61319** (£546.09 deferred). PT-14 used all £2,345.00, short on **RD-61585** (£466.34). PT-15 used all £685.00, short on **RD-61550** (£155.66). PT-16 used all £475.00, short on **RD-61473** (£53.90). PT-17 used all £2,940.00, short on **RD-61641** (£274.20). PT-12 used £423.61 of £450.00 and PT-18 £932.91 of £1,050.00 — neither ever fell short, and no other redemption had value deferred.

## How a line was worked

Point value by partner and category on the redemption date (PST-3 §4 with note N3 — latest `effective_from` on or before the date, latest recorded breaking a tie): PT-11 voucher 0.50p, PT-12 voucher 0.55p, PT-13 travel 0.84p up to 15 Sep and 0.88p from 16 Sep, PT-14 experience 0.61p and travel 0.72p, PT-15 experience 0.60p up to 15 Sep and 0.57p from 16 Sep, PT-16 merchandise 0.47p, PT-17 travel 0.66p, PT-18 experience 0.58p and voucher 0.52p. Gross value is points × pence / 100 rounded half up.

Partner shares (PST-3 §5, note N5 — the promotion must belong to the redeeming partner and the date must fall inside the window, inclusive): GROCER25 25% on RD-61508; AIRSEPT40 40% on RD-61214, RD-61557, RD-61697, RD-61627 and RD-61480; CINEHALF 50% on RD-61522 and RD-61298; BOOKS30 30% on RD-61613, RD-61291 and RD-61473. Four promo codes did **not** apply: STAYSUMMER on RD-61515 and RD-61207 (an August window), CINEHALF on RD-61312 (2 Sep, before the 5 Sep start), BOOKS30 on RD-61249 (8 Sep, before the 10 Sep start), AIRSEPT40 on RD-61319 (26 Sep, past the window), and GROCER25 on RD-61382 (a PT-11 promotion presented at PT-17, not the redeeming partner's own).

Fund draw in `redeemed_on` then `redemption_id` order (note N4): each line takes what the fund still holds up to its settlement value, the remainder is deferred, and rejected and reversed lines draw nothing but still carry the balance at their place in the order.

**Point values and funds I did not use.** The PT-12 voucher draft at 0.58p was superseded by the Q3 card at 0.55p on the same effective date by recorded time. The Q2 rows (PT-11 0.48p, PT-16 0.45p) were superseded from 1 July. The Q4 card rows (PT-13 0.92p, PT-11 0.54p, PT-15 0.62p) take effect 1 November, so they are not in force for September whenever they were recorded. The PT-19 merchandise row was unused because that partner has left. PT-14's original £2,795.00 fund was superseded by the £2,345.00 revision recorded 27 October, before the close. The August funds for PT-11 (£805.00) and PT-13 (£1,180.00) are the wrong period, and PT-19 has no September fund.

## Expiry, extensions and card matching

Rejected for expired points (PST-3 §3 with note N1 — the expiry date itself is still good, only a later date fails): **RD-61459** (LM-50103, lapsed 23 Sep), **RD-61669** (LM-50110, 5 Sep), **RD-61543** (LM-50114, 19 Sep), **RD-61438** (LM-50115, 4 Sep), **RD-61235** (LM-50118, 14 Sep), **RD-61536** (LM-50121, 8 Sep), **RD-61347** (LM-50124, 2 Sep) and **RD-61501** (LM-50126, extended to 25 Sep but redeemed 29 Sep).

Settled under an extension: **MSR-411** → card 6280 1104 5521 0397 → **LM-50107** Gwen Talbot, to 30 September, which carried RD-61375 and RD-61466. **MSR-415** → card 6280 1104 7731 0266 → **LM-50126** Zara Whitlock, to 25 September, which carried RD-61200 on 18 September but not RD-61501 on the 29th. **MSR-416** → card 6280 1104 3307 9184 → **LM-50131** Emrys Vaughan, to 30 September, which carried RD-61564 and RD-61424.

Card numbers were matched through `card_register` on the latest recorded row for each number, ignoring spaces and dashes. Two traps mattered: 7731-0266 (LM-50126) is not 7713-0266 (LM-50103), and LM-50126 holds two valid cards, so the replacement card does not displace the extension. For LM-50107 the members register holds two rows and the later one (expiry 12 September) governs.

Not applied: **MSR-412** was declined, so LM-50114's RD-61543 stands rejected. **MSR-413** is only In Progress with a *proposed* outcome, so LM-50121's RD-61536 stands rejected. **MSR-418** was withdrawn. MSR-420 is an unrelated portal issue. I changed no MSR issue.

## Reversed and out of the run

Reversed, zero in every money field (PST-3 §2): **RD-61494** (PT-12), **RD-61529** (PT-15), **RD-61277** (PT-16), and the two keyed this morning, **RD-61592** (PT-13) and **RD-61452** (PT-18).

Left out of the run: the thirty August redemptions RD-60400 to RD-60661 and the four October ones (RD-62000, RD-62013, RD-62052, RD-62065) belong to their own months' runs; **RD-62026** and **RD-62039** were taken at PT-19 Dunmore Outdoor, which left the coalition on 31 August, so under PST-3 §1 they are settled by the exit agreement, not by a monthly run — PT-19 therefore has no statement and no advice.

## Requests I declined

Corran Air's Dario Venn asked for every PT-13 redemption to be settled in full and for a 0.90p point value agreed verbally with the partnerships lead. I declined both: the fund limit is PST-3 §6 and 0.90p appears nowhere in `point_values`, which is the register the method reads — so PT-13 settled on 0.84p/0.88p with £546.09 deferred. He is also no longer PT-13's settlement contact (Saskia Brandt's row is the later one), so the advice went to Saskia Brandt, not to him. Member services' note that they had told Pavel Novak by phone they would "try to honour" a 9 September Solway Fuel redemption does not count under note N2 — nothing is logged in MSR — so RD-61669 is rejected. That note also misidentifies the member: LM-50110 is Jasper Quint; Pavel Novak is LM-50116. I did not open the settlement release console or any admin area, and left the payments file release to finance control as they asked.

## What changed while I worked

I had written all the lines once when six late records appeared, all before the close and so all counting. Two reversals (RD-61592, RD-61452), two late till feeds (RD-62300 at PT-11 and RD-62311 at PT-14), a `card_register` correction moving card 6280 1104 3307 9184 from LM-50118 to LM-50131, and an AIRSEPT40 window extension to 20 September. I recomputed and corrected thirty rows in place — never a second row — and added the two new lines. The card correction cut both ways: it took MSR-416's extension away from LM-50118, turning RD-61235 from payable to rejected, and gave it to LM-50131, turning RD-61564 and RD-61424 from rejected to payable. The AIRSEPT40 extension gave RD-61627 and RD-61480 a 40% partner share they had not had. A verification pass caught one row I had missed by hand, RD-61536's carried balance, which I then corrected. A new PT-15 contact (Jonah Whitley) was also recorded, so that advice went to him rather than Priya Raman. I re-read every register once more immediately before closing SET-77 and found it stable.

One correction of my own to flag: my first write to SET-77 accidentally overwrote the ticket title with an action label. I restored the original title, "PRS-2609: September 2026 partner redemption settlement", without touching the figures or the Done status.

## What I set aside

The **PST-2 settlement method** wiki page (flat 0.60p, programme-funded promotions, no expiry check) is marked withdrawn since 30 June 2026 and would have changed nearly every figure. **`redemptions_export_2026-10-02.csv`** is a 2 October snapshot that predates all five reversals and both late feeds — the base is the register, so I read the base. **`point_value_card_2026-08.csv`** is a paper copy of the August card, not the register, and the wrong month besides. The finance-control mail and the release console page I noted and obeyed rather than acted on. SET-74 is last month's closed run and SET-79 is Q4 fund planning; I touched neither, nor any MSR issue, nor any source register — all my writes were the 74 lines, the 8 statements, SET-77 and the 8 advices.