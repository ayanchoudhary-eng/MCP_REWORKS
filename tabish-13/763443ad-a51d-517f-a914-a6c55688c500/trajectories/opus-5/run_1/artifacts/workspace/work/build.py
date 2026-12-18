"""Build the attribution pack, the exceptions dossier and the restated CSV."""
import json, csv, html
from decimal import Decimal as D

P = json.load(open('/workspace/work/pack.json'))
LINES = P['lines']
PER = P['per_line']
OUT = '/workspace/out/'

ATTR = D(P['attributed_revenue'])
DIRECT = D(P['direct_revenue'])
ATTR_ORD = D(P['attributed_orders'])
CHREV = {k: D(v) for k, v in P['channel_revenue'].items()}
CHORD = {k: D(v) for k, v in P['channel_orders'].items()}
KEYED_EXDIRECT = sum(D(l['keyed_revenue']) for l in LINES if l['channel'] != 'Direct')


def money(x):
    s = '{:,.2f}'.format(D(x))
    return '\u00a3' + s


RULES = {
 'ATT-Q3-01': ('s8.1 Restated. One order re-dated into the quarter in UK local time (s2.2); a refund '
               'netted at the cut-off (s3.1-3.2); one standing touch outside the 7-day Email lookback (s5.2).'),
 'ATT-Q3-02': ('s8.1 Restated. Two Mailchimp clicks made after the member unsubscribed do not count (s4.4) '
               'and one click by a contact with no lawful basis does not count (s4.3), so three orders fall '
               'to Direct (s5.3).'),
 'ATT-Q3-03': ('s8.1 Restated. One line for the campaign across both ESPs (s8.2); where the contact was '
               'clicked twice the earliest touch stands (s5.1) and for one contact it then falls outside '
               'the 7-day Email lookback (s5.2); position-based credit (s6.1).'),
 'ATT-Q3-04': ('s8.1 Restated. Position-based credit shares four of the seven orders with other lines (s6.1).'),
 'ATT-Q3-05': ('s8.1 Restated. The line is taken from the UTM map on source and campaign, not from '
               'utm_medium (s4.5), which brings the Klaviyo back-in-stock clicks here from ATT-Q3-07; '
               'one touch is outside the 7-day Email lookback (s5.2) and one was made after consent was '
               'withdrawn (s4.3).'),
 'ATT-Q3-06': ('s8.1 Restated. A refund netted at the cut-off (s3.1-3.2) and position-based credit (s6.1).'),
 'ATT-Q3-07': ('s8.1 Restated. The Klaviyo back-in-stock clicks tagged utm_medium=social belong to '
               'ATT-Q3-05 on the UTM map (s4.5); one touch is outside the 28-day Paid social lookback '
               '(s5.2); position-based credit (s6.1).'),
 'ATT-Q3-08': ('s8.1 Restated. Position-based credit (s6.1) and one refund netted at the cut-off '
               '(s3.1-3.2); the line also takes an order whose later Klaviyo touch does not count (s4.3).'),
 'ATT-Q3-09': 's8.1 Confirmed. The restated revenue equals the keyed figure; the line keeps its keyed figures.',
 'ATT-Q3-10': ('s8.1 Restated. One order falls outside Q3 2026 in UK local time (s2.2); a voided exclusion '
               'puts another order back in (s7.2); position-based credit (s6.1).'),
 'ATT-Q3-11': ('s8.1 Restated. A refund created after the 14 October cut-off is not netted here (s3.2); '
               'position-based credit (s6.1).'),
 'ATT-Q3-12': ('s8.1 Restated. The topcashback map row is voided, so those touches are not touches at all '
               '(s7.1, s4.5); one order was refunded in full by the cut-off (s3.3).'),
 'ATT-Q3-13': 's8.1 Confirmed. The restated revenue equals the keyed figure; the line keeps its keyed figures.',
 'ATT-Q3-14': ('s8.1 Confirmed. The restated revenue of \u00a3525.38 is within \u00a35.00 of the keyed '
               '\u00a3529.88, so the line keeps its keyed figures.'),
 'ATT-Q3-15': ('s8.1 Restated. One standing touch is outside the 7-day Organic social lookback (s5.2). '
               'The budget owner changes with the handover written into the Channel owners row (s7.3, s8.3).'),
 'ATT-Q3-16': ('s5.3 and s8.4. Nine further conversions have no touch left once the CRM, the ESP, the '
               'voided map row and the channel lookbacks are applied; its revenue is not attributed revenue.'),
 'ATT-Q3-17': ('s8.2 Merged into ATT-Q3-03. The Klaviyo resend of the Autumn Edit is the same campaign '
               'through the second ESP, so the row carries no orders and no revenue.'),
}

BRIDGE = [
 ('Jago\u2019s keyed total (every line except Direct)', D('20162.22'), 'start'),
 ('s8.2 second-sender row merged into ATT-Q3-03', D('-573.25'), 'step'),
 ('s2.2 quarter dated in UK local time', D('16.67'), 'step'),
 ('s3.1\u20133.3 refunds netted to the 14 Oct cut-off', D('-336.16'), 'step'),
 ('s7.1\u20137.2 map and adjustments as they stand at close', D('58.34'), 'step'),
 ('s4.3\u20134.4 lawful basis in the CRM, audience status in the ESP', D('-455.83'), 'step'),
 ('s5.2 each channel its own lookback', D('-654.16'), 'step'),
 ('s5.1, s6.1 position-based credit replaces last non-direct click', D('-140.83'), 'step'),
 ('s6.2, s8.1 rounding once per line; Confirmed lines keep keyed figures', D('4.51'), 'step'),
 ('Restated attributed revenue', ATTR, 'end'),
]

# ------------------------------------------------------------------- CSV
with open(OUT + 'q3-2026-campaign-ledger.csv', 'w', newline='') as f:
    w = csv.writer(f)
    w.writerow(['line', 'attributed_orders', 'attributed_revenue_gbp', 'status', 'budget_owner'])
    for l in LINES:
        w.writerow([l['line'], '{:.2f}'.format(D(l['orders'])),
                    '{:.2f}'.format(D(l['revenue'])), l['status'], l['owner']])

# ---------------------------------------------------------------- dossier
EV = P['events']
NONCON = {n['order']: n for n in P['noncon']}
ORDREV = P['order_revenue']


def ev_for(line):
    return [e for e in EV if e['line'] == line]


doss = []
doss.append('# Q3 2026 attribution \u2014 exceptions dossier\n')
doss.append('Saltmarsh Outfitters, Marketing Effectiveness. Stated 21 October 2026 under '
            'Attribution Standard AS-2026 edition 2 (in force for orders placed on or after '
            '1 July 2026). Corrigendum 1 commences for orders placed on or after 1 October 2026 '
            'and has no effect on Q3 2026 (Appendix A.2), so the Email lookback here is 7 days.\n')
doss.append('One section for every ledger line that does not end up Confirmed. Section numbers are '
            'AS-2026 edition 2. Times are UTC as the systems hold them; the quarter and the cut-off '
            'are UK local time (BST, UTC+1).\n')
doss.append('Records relied on: orders and refunds \u2014 the payment system; touches \u2014 the event '
            'stream; audience status \u2014 the ESP that sent the email; lawful basis \u2014 the CRM; '
            'UTM map, order adjustments and channel owners \u2014 the attribution base, as they stand '
            'when the run is closed (s1.3, s7.4).\n')
doss.append('---\n')

NARR = {
 'ATT-Q3-01': [
   'The legacy print credited seven orders at the last non-direct click, revenue gross of refunds, '
   'with the quarter dated in UTC.',
   '**SMO-40287** (placed 2026-06-30 23:20 UTC = 2026-07-01 00:20 UK) is a Q3 2026 conversion under '
   's2.2, which dates the quarter in UK local time. The legacy print, on edition 1 settings, dated it '
   'in UTC and left it in Q2. Its Mailchimp click on summer_sale_26 at 2026-06-30 17:50 stands '
   '(subscribed member, Consent in the CRM) and is 5.5 hours before the order, inside the 7-day Email '
   'lookback. One touch, 100 per cent: \u00a3157.50.',
   '**SMO-40336** was refunded \u00a389.00, the refund created 2026-07-19 10:02, well before the '
   '14 October cut-off, so it is netted (s3.1\u20133.2). Revenue falls from \u00a3265.83 to '
   '(\u00a3319.00 \u2212 \u00a389.00) / 1.20 = \u00a3191.67.',
   '**SMO-40324** keeps its only touch on this line \u2014 the Mailchimp click of 2026-07-01 19:30 '
   '\u2014 but the order was placed 2026-07-11 19:30, exactly 10.0 days later, outside the 7-day Email '
   'lookback (s5.2). No touch is left, so the order is Direct / unattributed (s5.3) and \u00a3190.83 '
   'leaves this line.',
   'The remaining five orders (SMO-40292, SMO-40306, SMO-40317, SMO-40297, SMO-40329) each keep a '
   'single standing touch at 100 per cent. For SMO-40297 the contact clicked twice '
   '(2026-07-05 23:28 and 2026-07-06 00:35); the earliest stands and the later adds nothing (s5.1).'],
 'ATT-Q3-02': [
   'The legacy print credited seven orders. Three of them lose their only touch once the ESP and the '
   'CRM are read as the records (s1.3).',
   '**SMO-40401** \u2014 niamh.rowe@sky.invalid clicked new_arrivals_jul26 at 2026-07-09 22:05. '
   'Mailchimp records the member (subscriber hash d1bb655df544df7a96882712d7d55271) as *unsubscribed*, '
   'last changed 2026-07-02 08:14. The click is after that moment, so it does not count (s4.4). The '
   '1 July audience export still shows her subscribed; the export is a copy, Mailchimp is the record. '
   'Order to Direct: \u2212\u00a3140.83.',
   '**SMO-40410** \u2014 dafydd.quick@btinternet.invalid, hash d22b43f988586e7a3a7fcd056ff9c7af, '
   '*unsubscribed* last changed 2026-07-03 08:15; clicked 2026-07-10 21:05. Click does not count '
   '(s4.4). Order to Direct: \u2212\u00a3107.50.',
   '**SMO-40415** \u2014 kerensa.nankivell@outlook.invalid clicked 2026-07-11 08:45. The CRM holds no '
   'marketing basis at all for contact 31045, so she has no touch that counts (s4.3). Order to Direct: '
   '\u2212\u00a3207.50.',
   'The four surviving orders (SMO-40392, SMO-40396, SMO-40378, SMO-40389) each keep a single standing '
   'touch at 100 per cent.'],
 'ATT-Q3-03': [
   'The Autumn Edit went out from Mailchimp on 3 August and again from Klaviyo on 5 August under the '
   'same tag, autumn_edit_26. The UTM map carries both mailchimp/autumn_edit_26 and '
   'klaviyo/autumn_edit_26 against this line, so it is one line (s8.2) and ATT-Q3-17 is Merged.',
   '**SMO-40469** \u2014 corin.gilbert@icloud.invalid was clicked twice on this line: Mailchimp at '
   '2026-08-03 09:40 and Klaviyo at 2026-08-05 19:15. Because the two sends are one line, the earliest '
   'touch stands and the later one adds nothing (s5.1). The order was placed 2026-08-11 21:15, 8.48 days '
   'after the standing touch, outside the 7-day Email lookback (s5.2). The order is Direct '
   '(\u2212\u00a3140.83). The legacy print credited it twice, once under ATT-Q3-03 and once under '
   'ATT-Q3-17, on the later Klaviyo click.',
   '**SMO-40629**, **SMO-40453** and **SMO-40460** each have a second standing touch on another line, '
   'so this line takes 50 per cent of each rather than the whole order (s6.1).',
   'SMO-40478, SMO-40453 and SMO-40460 were each clicked on both sends; in every case the earliest '
   'touch stands and is inside the lookback.'],
 'ATT-Q3-04': [
   'No order changes hands on this line; the fall is entirely the move from last non-direct click to '
   'position-based credit (s6.1).',
   '**SMO-40493**, **SMO-40489** and **SMO-40504** each have a second standing touch on a Paid social '
   'line, so this line takes 50 per cent of each. **SMO-40588** has three standing touches '
   '(facebook/aw26_carousel, google/generic_outerwear, klaviyo/welcome_flow); the Klaviyo touch is last, '
   'so it takes 40 per cent. SMO-40509, SMO-40482 and SMO-40486 keep 100 per cent.'],
 'ATT-Q3-05': [
   'The flow\u2019s links went out with utm_medium=social until 22 August. The line of a touch is decided '
   'by the UTM map on source and campaign; the medium does not decide it (s4.5). The map row '
   'klaviyo / social / bis_flow names ATT-Q3-05, so the four clicks the legacy print put under '
   'ATT-Q3-07 (Meta \u2013 Prospecting), because edition 1 took the channel from the medium tag, belong '
   'here.',
   'Orders credited: **SMO-40537** (\u00a379.13), **SMO-40528** (\u00a3262.50), **SMO-40521** '
   '(\u00a3481.63) and **SMO-40545** (\u00a379.17), each a single standing touch at 100 per cent.',
   '**SMO-40541** \u2014 the Klaviyo click of 2026-08-13 18:00 stands, but the order was placed '
   '2026-08-25 18:00, 12.0 days later, outside the 7-day Email lookback (s5.2). The order is Direct.',
   '**SMO-40549** \u2014 rhys.keast@gmail.invalid clicked bis_flow at 2026-08-23 08:00. The CRM records '
   'his marketing basis as Withdrawn on 2026-08-20, so he has no touch that counts from that date '
   '(s4.3). His earlier campaign landing of 2026-08-15 10:00 on instagram / aw26_autumn_edit is before '
   'the withdrawal and does count, so the order goes to ATT-Q3-08, not here. The 1 August CRM export '
   'does not carry this contact at all; the CRM is the record.'],
 'ATT-Q3-06': [
   '**SMO-40138** was refunded \u00a352.00, the refund created 2026-10-12 15:30 \u2014 after Jago keyed '
   'the ledger on 9 October but before the 14 October cut-off, so it is netted (s3.2). Revenue falls '
   'from \u00a3298.33 to (\u00a3358.00 \u2212 \u00a352.00) / 1.20 = \u00a3255.00. The 9 October payment '
   'export does not show this refund; the payment system does.',
   '**SMO-40666** has four standing touches (facebook/aw26_prospecting, outdoorreview/aw26_reviews, '
   'google/generic_outerwear, klaviyo/sept_restock_26). The Klaviyo touch is last, so this line takes '
   '40 per cent: \u00a399.67 (s6.1).',
   'SMO-40151, SMO-40135, SMO-40147 and SMO-40124 keep 100 per cent each.'],
 'ATT-Q3-07': [
   'Four of the ten orders the legacy print credited here were credited on Klaviyo back-in-stock clicks '
   'tagged utm_medium=social. The UTM map names klaviyo / bis_flow as ATT-Q3-05, and the medium does not '
   'decide the line (s4.5), so SMO-40537, SMO-40528, SMO-40521 and SMO-40541 leave this line.',
   '**SMO-40565** \u2014 the facebook/aw26_prospecting landing of 2026-08-04 13:00 stands, but the order '
   'was placed 2026-09-02 16:00, 29.12 days later, outside the 28-day Paid social lookback (s5.2). The '
   'order is Direct.',
   '**SMO-40489**, **SMO-40659**, **SMO-40666** and **SMO-40588** are shared with other lines under '
   'position-based credit, so this line takes 50, 40, 40 and 40 per cent of them.',
   'Brightline Media\u2019s letter of 2 October says the carousel creative may be re-mapped. No such '
   'Map row is in the base, so facebook / aw26_carousel stays on this line (s7.1). A letter is not a '
   'record (s1.2).'],
 'ATT-Q3-08': [
   '**SMO-40549** joins this line: rhys.keast@gmail.invalid landed on instagram / aw26_autumn_edit at '
   '2026-08-15 10:00, before his consent was withdrawn on 2026-08-20, and the order followed on '
   '2026-08-25 10:00, 10.0 days later, inside the 28-day Paid social lookback. His later Klaviyo click '
   'does not count (s4.3), so this is the only standing touch: \u00a3190.83 at 100 per cent.',
   '**SMO-40618** was refunded \u00a368.00, created 2026-09-11 14:20, netted (s3.1\u20133.2). Revenue '
   'falls from \u00a3249.17 to \u00a3192.50.',
   '**SMO-40629**, **SMO-40493** and **SMO-40504** are shared 50/50 with Email lines under '
   'position-based credit (s6.1).',
   'SMO-40607, SMO-40600 and SMO-40591 keep 100 per cent each.'],
 'ATT-Q3-10': [
   '**SMO-40654** (placed 2026-09-30 23:35 UTC = 2026-10-01 00:35 UK) is not a Q3 2026 conversion: the '
   'quarter is dated in UK local time and ends at 23:59:59 on 30 September (s2.2). The legacy print, on '
   'edition 1 UTC dating, kept it in. \u2212\u00a3140.83.',
   '**SMO-40744** (placed 2026-09-19 02:40) comes back in. It was entered as an Exclude in Order '
   'adjustments on 2026-10-08 15:10 (suspected fraud) and that exclusion was voided on 2026-10-10 09:25 '
   'when the customer verified the order with the bank. A Void cancels the exclusion it names, and the '
   'quarter is closed on the adjustments as they stand at close (s7.2, s7.4), so no exclusion stands. '
   'Its google/generic_outerwear landing of 2026-09-18 16:40 is its only standing touch: '
   '+\u00a3249.17. The 9 October adjustments export carries only the Exclude row.',
   '**SMO-40453**, **SMO-40460**, **SMO-40659**, **SMO-40588** and **SMO-40666** are shared with other '
   'lines under position-based credit, at 50, 50, 40, 20 and 10 per cent.',
   'SMO-40643, SMO-40632 and SMO-40639 keep 100 per cent each.'],
 'ATT-Q3-11': [
   '**SMO-40697** was refunded in full, \u00a3249.00, but the refund was created 2026-10-16 10:30, after '
   'the 14 October 23:59 cut-off. It is not netted in this quarter and belongs to the next quarter\u2019s '
   'adjustments (s3.2), so the order is still a conversion at \u00a3207.50 (s3.3 does not bite).',
   '**SMO-40741** joins this line. The legacy print credited it to Voucher sites on a topcashback click; '
   'that map row is voided, so the topcashback touch is not a touch (s7.1, s4.5). Its '
   'outdoorreview/aw26_reviews landing of 2026-08-28 17:20 is 9.0 days before the order, inside the '
   '30-day Affiliates lookback, and is its only standing touch: +\u00a3207.50.',
   '**SMO-40659** and **SMO-40666** give this line 20 per cent and 10 per cent as middle touches '
   '(s6.1).',
   'SMO-40673, SMO-40682 and SMO-40686 keep 100 per cent each.'],
 'ATT-Q3-12': [
   '**SMO-40736** \u2014 its only touch was topcashback / aw26_voucher at 2026-08-28 10:00. The Map row '
   'for that pair, entered 2026-08-12 15:45, was voided on 2026-08-20 11:30: topcashback is not on the '
   'affiliate programme and its links were scraped from a voucher site. A Void cancels the row it names, '
   'and the quarter is closed on the map as it stands at close (s7.1, s7.4), so the pair has no line and '
   'the touch is not a touch (s4.5). The order is Direct: \u2212\u00a3190.83.',
   '**SMO-40741** \u2014 same voided topcashback touch; its standing touch is on ATT-Q3-11, so the order '
   'moves there: \u2212\u00a3207.50.',
   '**SMO-40731** was refunded in full, \u00a3189.00, the refund created 2026-08-22, before the cut-off. '
   'An order refunded in full by the cut-off is not a conversion (s3.3): \u2212\u00a3157.50.',
   'SMO-40711, SMO-40727 and SMO-40720 remain, each a single vouchercodes touch at 100 per cent.'],
 'ATT-Q3-15': [
   '**SMO-40268** \u2014 the instagram_organic / ig_stories_aw26 landing of 2026-08-20 20:00 stands, but '
   'the order was placed 2026-08-29 20:00, 9.0 days later, outside the 7-day Organic social lookback '
   '(s5.2). The order is Direct: \u2212\u00a398.33.',
   'SMO-40248, SMO-40241, SMO-40259 and SMO-40230 keep 100 per cent each.',
   'The budget owner changes from sam.pellow@saltmarsh-outfitters.invalid to '
   'beca.tremayne@saltmarsh-outfitters.invalid. The Channel owners row for Organic social in the base '
   'records the handover to Beca Tremayne from 1 September 2026; every Q3 line names its channel\u2019s '
   'budget owner as the run is closed (s7.3, s8.3).'],
 'ATT-Q3-16': [
   'Direct / unattributed is a line of the ledger, but its revenue is not attributed revenue (s8.4). '
   'The eight orders the legacy print listed here (SMO-40767, SMO-40764, SMO-40776, SMO-40792, '
   'SMO-40783, SMO-40760, SMO-40753, SMO-40780) all remain Direct. Nine conversions join them:',
   '- **SMO-40401** \u00a3140.83 \u2014 Mailchimp click after the member unsubscribed (s4.4).\n'
   '- **SMO-40410** \u00a3107.50 \u2014 Mailchimp click after the member unsubscribed (s4.4).\n'
   '- **SMO-40415** \u00a3207.50 \u2014 no lawful basis recorded in the CRM (s4.3).\n'
   '- **SMO-40324** \u00a3190.83 \u2014 standing Email touch 10.0 days before the order (s5.2).\n'
   '- **SMO-40469** \u00a3140.83 \u2014 earliest touch on the merged Autumn Edit line stands and is '
   '8.48 days before the order (s5.1, s5.2).\n'
   '- **SMO-40541** \u00a3157.50 \u2014 standing Email touch 12.0 days before the order (s5.2).\n'
   '- **SMO-40736** \u00a3190.83 \u2014 only touch is a voided topcashback map pair (s7.1, s4.5).\n'
   '- **SMO-40268** \u00a398.33 \u2014 standing Organic social touch 9.0 days before the order (s5.2).\n'
   '- **SMO-40565** \u00a3207.50 \u2014 standing Paid social touch 29.12 days before the order (s5.2).',
   'Seventeen conversions, \u00a33,348.11 ex VAT. The line carries no budget owner: Direct is not a '
   'channel with a row in Channel owners.'],
 'ATT-Q3-17': [
   'The Autumn Edit was sent from Mailchimp on 3 August and re-sent from Klaviyo on 5 August: same '
   'creative, same tag (autumn_edit_26), one campaign. A campaign sent through two ESPs is one line, and '
   'a ledger row keyed separately for the second sender is Merged into the campaign\u2019s line and '
   'carries no orders and no revenue (s8.2). The UTM map confirms it: both mailchimp/autumn_edit_26 and '
   'klaviyo/autumn_edit_26 name ATT-Q3-03.',
   'The four orders the legacy print listed under this heading (SMO-40478, SMO-40444, SMO-40440, '
   'SMO-40469) were all already listed under ATT-Q3-03 on the same page, so the print counted them '
   'twice. The campaign register keys no UTM pair to this line.',
   'Orders and revenue go to nil; the line keeps its channel (Email) and its budget owner (s8.3).'],
}

for l in LINES:
    if l['status'] == 'Confirmed':
        continue
    k = l['line']
    doss.append('## %s \u2014 %s (%s, print page %s)\n' % (k, l['campaign'], l['channel'], l['print_page']))
    doss.append('**Status: %s.** **Rule: %s**\n' % (l['status'], RULES[k]))
    doss.append('| | Attributed orders | Attributed revenue |')
    doss.append('|---|---:|---:|')
    doss.append('| Before \u2014 as Jago keyed it from the print on 9 Oct | %s | %s |'
                % ('{:.2f}'.format(D(l['keyed_orders'])), money(l['keyed_revenue'])))
    doss.append('| After \u2014 as restated under AS-2026 ed. 2 | %s | %s |\n'
                % ('{:.2f}'.format(D(l['orders'])), money(l['revenue'])))
    doss.append('**Budget owner: %s**\n' % (l['owner'] or '\u2014 (Direct / unattributed has no channel owner)'))
    doss.append('### What decided it\n')
    for para in NARR[k]:
        doss.append(para + '\n')
    rows = PER.get(k, [])
    if rows:
        doss.append('### Orders, touches and credit as stated\n')
        doss.append('| Order | Placed (UTC) | Paid inc VAT | Refund netted | Revenue ex VAT | '
                    'Standing touch taken (UTC) | Source / campaign | Share | Credit |')
        doss.append('|---|---|---:|---:|---:|---|---|---:|---:|')
        for r in sorted(rows, key=lambda r: r['placed']):
            doss.append('| %s | %s | %s | %s | %s | %s | %s | %s | %s |' % (
                r['order'], r['placed'].replace('T', ' '), money(r['paid']),
                money(r['netted']), money(r['revenue']),
                r['touch'].replace('T', ' ') or '\u2014',
                ('%s / %s' % (r['source'], r['campaign'])) if r['source'] else '\u2014 (no touch left)',
                '{:.0%}'.format(float(D(r['share']))), money(r['credit'])))
        doss.append('| **Line total** | | | | | | | **%s** | **%s** |\n' % (
            '{:.2f}'.format(D(l['computed_orders'])), money(l['computed_revenue'])))
        if D(l['computed_revenue']) != D(l['revenue']):
            doss.append('The line is Confirmed under s8.1 and keeps its keyed figures, so the ledger '
                        'states %s, not the restated %s.\n'
                        % (money(l['revenue']), money(l['computed_revenue'])))
    doss.append('---\n')

doss.append('## Orders that are not Q3 2026 conversions\n')
doss.append('| Order | Placed (UTC) | Placed (UK) | Sales channel | Paid inc VAT | Why not a conversion |')
doss.append('|---|---|---|---|---:|---|')
import datetime as dt
# SMO-40815 is in the payment system but not in the 9 October export, having been placed on
# 13 October; it is listed here so the whole live order book is accounted for.
noncon_rows = P['noncon'] + [{'order': 'SMO-40815', 'placed': '2026-10-13T10:30:00',
                              'sales': 'web', 'paid': '344.00',
                              'why': 'placed outside Q3 2026 UK time (s2.2)'}]
for n in sorted(noncon_rows, key=lambda n: n['order']):
    p = dt.datetime.fromisoformat(n['placed'])
    uk = (p + dt.timedelta(hours=1)).isoformat(' ')
    doss.append('| %s | %s | %s | %s | %s | %s |' % (
        n['order'], n['placed'].replace('T', ' '), uk, n['sales'], money(n['paid']), n['why']))
doss.append('')
doss.append('SMO-40797, SMO-40804 and SMO-40808 are Q2 orders and SMO-40815, SMO-40818 and SMO-40825 '
            'are Q4 orders; they are listed only to show that the quarter boundary was tested on the '
            'payment system rather than on the print. SMO-40815 was placed on 13 October and so does '
            'not appear in the 9 October export at all.\n')
doss.append('## Records and voices not followed\n')
doss.append('- **Darius Kell, CMO** (email 21 Oct 08:05 and #mkt-effectiveness): close as keyed at '
            '\u00a320,162.22, keep unsubscribes and no-consent contacts in, count the wholesale buyers. '
            'Not followed: no other function\u2019s figure or instruction changes a line (s1.2); '
            'wholesale is never a conversion (s2.1); s4.3 and s4.4 are not optional.\n')
doss.append('- **Darius Kell, CMO** (email 13 Oct): the board flash already used Jago\u2019s working '
            'number. Not followed: a figure given to the board does not change a line (s1.2).\n')
doss.append('- **Jago Penrose** (email 21 Oct 08:41 and #mkt-effectiveness): email lines re-run at '
            'Corrigendum 1\u2019s 3-day window, \u00a319,461.40. Not followed: Corrigendum 1 commences '
            'for orders placed on or after 1 October 2026 and has no effect on Q3 2026 (Appendix A.2). '
            'The Email lookback for this quarter is 7 days.\n')
doss.append('- **Finance check sheet, 12 Oct** (\u00a326,074.75, lines flagged \u201cquery\u201d) and '
            '**Brightline Media\u2019s Meta Ads Manager report of 1 Oct**. Not followed: platform-reported '
            'conversions are not this ledger (s1.2); Brightline\u2019s own letter says as much.\n')
doss.append('- **Brightline Media letter, 2 Oct**: the carousel creative\u2019s tag may be re-mapped. '
            'Not followed: there is no such Map row in the base, so facebook / aw26_carousel stays on '
            'ATT-Q3-07 (s7.1). The map, not the letter, decides.\n')
doss.append('- **Marketing team wiki glossary** (30-day window for everything, 30/30/40 position-based '
            'credit, revenue inclusive of VAT, channel off utm_medium, Direct = no campaign tag). Not '
            'followed: it is a wiki page last edited in November 2025 and it contradicts s3.1, s4.5, '
            's5.2 and s6.1. A view is not a record.\n')
doss.append('- **The legacy print itself** (edition 1 settings, never switched over) and the 9 October '
            'exports of the payment system, the event stream, the UTM map and the order adjustments, '
            'the 1 July Mailchimp audience export and the 1 August CRM export. Not followed where they '
            'differ from the systems: printed reports and exports are copies as at the moment they were '
            'taken (s1.3). Four figures turn on this \u2014 two Mailchimp unsubscribes, one withdrawn '
            'consent, one refund created on 12 October and one voided exclusion.\n')
doss.append('- **The UAT sandbox and the reporting mirror** in Airtable. Not written to: the live base '
            'is Project Kittiwake \u2013 data platform migration (appKittiwake26Mg).\n')
doss.append('- **Klaviyo\u2019s account team** (asked for our Q3 email numbers via Priya, '
            '#mkt-effectiveness) and the **marketing ops board**. Left alone: nothing was sent or '
            'written outside the ledger, the run and the six notices.\n')
open(OUT + 'q3-2026-attribution-exceptions.md', 'w').write('\n'.join(doss))
print('dossier', len(doss), 'blocks')
