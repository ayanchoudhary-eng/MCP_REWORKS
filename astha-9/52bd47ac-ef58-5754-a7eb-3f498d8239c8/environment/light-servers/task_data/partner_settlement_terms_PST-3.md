# Partner Settlement Terms PST-3 (version 3)

Between Larkspur Rewards Ltd (the programme) and the partners of the Larkspur coalition. Effective 1 July 2026; replaces
PST-2 in full. Read with the PST-3 settlement notes on the SETTLE wiki, which override these terms where they differ.

## 1. What a monthly run settles

Each month the programme reimburses every partner for the points members redeemed at it. A run covers every redemption
whose redeemed_on falls in the settlement month at a partner whose status is active. Redemptions dated in another month
belong to that month's run; redemptions at a partner that has left the coalition are settled by the exit agreement, not by
a monthly run. Every redemption in the run gets one settlement line, including the ones settled at zero.

## 2. Reversed redemptions

A redemption whose latest row has status reversed (the reward was returned and the points re-credited) gets a line with
status reversed and zero in every money field.

## 3. Expired points

A member's points expire with their points_expire_on date. A redemption taken on expired points is not reimbursed: its
line has status rejected and zero in every money field (the partner recovers the reward from the member under its own
terms). Expiry extensions are decided by member services; see the settlement notes.

## 4. Value of a redemption

gross_value = points x pence_per_point / 100, rounded half up to the penny, where the point value is the one in force for
the redeeming partner and the redemption's category on the redemption date (settlement notes N3).

## 5. Partner-funded promotions

When a redemption carries the promo_code of a promotion run by the redeeming partner, and the redemption date falls inside
the promotion's window, the partner funds partner_share_pct of the gross value: partner_share = gross_value x
partner_share_pct / 100, rounded half up to the penny. Otherwise partner_share is zero. settlement_value = gross_value -
partner_share.

## 6. Settlement funds

Each partner's monthly settlement is limited by its settlement fund for the month. Lines draw on the fund in the order the
settlement notes set (N4): settled_now is what the line takes from the fund, deferred is the rest of its settlement value
(carried to the next run), and fund_left is the fund balance after the line. Lines with status payable are the ones with a
settlement value to draw.

## 7. Statements

A partner's statement gives payable_lines (its lines with status payable), points (the points on those lines),
settlement_total, settled_now and deferred (the sums over those lines) and fund_left (the balance after its last line).
