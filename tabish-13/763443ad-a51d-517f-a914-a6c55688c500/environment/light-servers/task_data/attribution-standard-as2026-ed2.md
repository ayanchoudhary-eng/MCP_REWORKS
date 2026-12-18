# Saltmarsh Outfitters - Attribution Standard AS-2026, edition 2

Owner: Marketing Effectiveness. Approved by the Marketing Effectiveness Board on 23 June 2026.
In force for orders placed on or after 1 July 2026. Supersedes edition 1 (January 2026), which stays on file for
orders placed before that date.

## 1. Purpose and standing

1.1 This standard decides what the campaign ledger credits each campaign line with. The ledger is stated by the
Marketing Effectiveness desk under this standard and under nothing else.

1.2 No other function's figure, report or instruction changes a line: not an ESP's or an ad platform's own
conversion report, not a figure given to the board, not a request from a channel owner or from a member of the
executive. A view is not a record.

1.3 The records are the systems. Orders and refunds: the payment system. Touches: the event stream. Whether a
contact was a subscribed member of an audience: the ESP that sent the email. The lawful basis for marketing: the
CRM. The UTM map, the order adjustments and the channel owners: the attribution base. Printed reports and exports
are copies as at the moment they were taken.

## 2. Conversions

2.1 A conversion is a paid online order: a payment taken by the web store (sales channel `web`) that succeeded.
Wholesale orders (sales channel `wholesale`) are reported for information and are never conversions.

2.2 The quarter of an order is decided by the time it was placed, in UK local time (British Summer Time runs from
29 March to 25 October 2026). Q3 2026 runs from 00:00 on 1 July to 23:59:59 on 30 September, UK time.

2.3 Orders placed from a staff account (an email address at saltmarsh-outfitters) are not conversions. An order
excluded in Order adjustments is not a conversion (section 7).

2.4 Each order is one conversion, identified by its order number. Two orders are two conversions however alike they
look.

## 3. Revenue

3.1 The revenue of a conversion is the amount paid less the refunds netted against it, stated ex VAT:
(amount paid - refunds netted) / 1.20.

3.2 A refund is netted in the quarter's ledger when it was created by 23:59 on 14 October (UK time), the ledger
cut-off. A refund created after the cut-off belongs to the next quarter's adjustments and is not netted here.

3.3 An order refunded in full by the cut-off is not a conversion.

## 4. Touches

4.1 A touch is a marketing click recorded in the event stream before the order: an email link click reported by
the ESP that sent the email, or a campaign landing on the website.

4.2 A touch belongs to the contact who made it. A website touch belongs to the email address the visitor was
identified with; a Mailchimp click to the audience member (the member id is the subscriber hash); a Klaviyo click to
the Klaviyo profile.

4.3 A touch counts only while the contact holds a lawful basis for marketing in the CRM. A contact with no basis
recorded has no touch that counts. A contact whose basis is Withdrawn has no touch that counts from the withdrawal
date.

4.4 A click on a Mailchimp send counts only if the contact was a subscribed member of the audience when they
clicked. A member who unsubscribed or was cleaned has no click that counts from the moment the change was recorded
(the member's last changed time).

4.5 The line of a touch is decided by the UTM map in the attribution base, on the touch's source and campaign.
The medium is recorded on the map but does not decide the line. A touch whose source and campaign have no line in
the map is not a touch.

## 5. The touch path

5.1 For each conversion take the contact's touches before the order. A line reaches a contact once: where a
contact has several touches on one line, the earliest of them stands and the later ones add nothing.

5.2 A touch that stands then counts only within its channel's lookback, measured from the touch to the order:

| Channel | Lookback |
|---|---|
| Email | 7 days |
| Paid social | 28 days |
| Paid search | 30 days |
| Affiliates | 30 days |
| Partnerships | 30 days |
| Organic social | 7 days |

5.3 A conversion with no touch left is Direct / unattributed.

## 6. Credit

6.1 Position-based credit. A single touch takes 100 per cent. Two touches take 50 per cent each. With three touches
or more, the first and the last take 40 per cent each and the touches between them share 20 per cent equally.

6.2 A line's attributed orders are the sum of its shares; its attributed revenue is the sum of share times revenue.
Both are worked unrounded and rounded once per line, half up, to two decimal places.

## 7. The attribution base

7.1 UTM map. The line for a source and campaign is the latest Map row for them, from the moment that row is in the
table. A Void row cancels the earlier row it names.

7.2 Order adjustments. An Exclude row takes the order out from the moment it is in the table. A Void row cancels
the exclusion it names.

7.3 Channel owners. A channel's budget owner is the owner on its row; a change counts from the moment it is
written.

7.4 A quarter is closed on the map, the adjustments and the owners as they stand when its run is closed.

## 8. Stating the ledger

8.1 A line whose restated revenue is within GBP 5.00 of the keyed figure is Confirmed and keeps its keyed figures.
Any other line is Restated and takes the restated figures.

8.2 A campaign sent through two ESPs is one line. A ledger row keyed separately for the second sender is Merged into
the campaign's line and carries no orders and no revenue.

8.3 Every Q3 line names its channel's budget owner as the run is closed. Each channel's budget owner receives one
notice of the channel's lines as stated.

8.4 Direct / unattributed is a line of the ledger but its revenue is not attributed revenue. Attributed revenue is
the sum of every other line.

## Appendix A - editions and commencement

A.1 Edition 1 (January 2026) applies to orders placed before 1 July 2026. It credited the last non-direct click,
used a 30-day lookback for every channel, dated orders in UTC, stated revenue gross of refunds, and took the channel
from the medium tag.

A.2 Corrigendum 1 to this edition, published on 2 September 2026, shortens the email lookback to 3 days. It
commences for orders placed on or after 1 October 2026. It has no effect on Q3 2026.
