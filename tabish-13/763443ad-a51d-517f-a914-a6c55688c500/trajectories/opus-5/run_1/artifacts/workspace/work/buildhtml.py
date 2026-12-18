"""Build the self-contained Q3 2026 attribution pack."""
import json, html
from decimal import Decimal as D

P = json.load(open('/workspace/work/pack.json'))
LINES = P['lines']
ATTR = D(P['attributed_revenue'])
DIRECT = D(P['direct_revenue'])
ATTR_ORD = D(P['attributed_orders'])
CHREV = {k: D(v) for k, v in P['channel_revenue'].items()}
CHORD = {k: D(v) for k, v in P['channel_orders'].items()}
KEYED = sum(D(l['keyed_revenue']) for l in LINES if l['channel'] != 'Direct')

from build import RULES, BRIDGE   # reuse the stated rules and the bridge steps


def m(x):
    return '\u00a3' + '{:,.2f}'.format(D(x))


E = html.escape

# ------------------------------------------------------------ bridge chart
bw, bh = 1120, 430
pad_l, pad_b, pad_t = 70, 150, 30
plot_h = bh - pad_b - pad_t
cols = len(BRIDGE)
slot = (bw - pad_l - 30) / cols
barw = slot * 0.62

running = D(0)
bars = []
for label, val, kind in BRIDGE:
    if kind == 'start':
        lo, hi, running = D(0), val, val
    elif kind == 'end':
        lo, hi = D(0), val
    else:
        prev = running
        running = running + val
        lo, hi = min(prev, running), max(prev, running)
    bars.append({'label': label, 'val': val, 'kind': kind, 'lo': lo, 'hi': hi,
                 'total': running if kind != 'end' else val})

# The steps are small against the total, so the value axis is broken: it starts at
# GBP 17,750 rather than nil.  The axis label says so.
AXMIN, AXMAX = D('17750'), D('20500')


def y(v):
    return pad_t + plot_h - float((D(v) - AXMIN) / (AXMAX - AXMIN)) * plot_h


svg = ['<svg viewBox="0 0 %d %d" role="img" aria-label="Bridge from the keyed total to the restated '
       'attributed revenue" class="chart">' % (bw, bh)]
for gv in range(17750, 20501, 250):
    gy = y(gv)
    svg.append('<line class="grid" x1="%d" y1="%.1f" x2="%d" y2="%.1f"/>' % (pad_l, gy, bw - 20, gy))
    if gv % 500 == 0:
        svg.append('<text class="axis" x="%d" y="%.1f" text-anchor="end">%s</text>'
                   % (pad_l - 8, gy + 4, '\u00a3{:,}'.format(gv)))
for i, b in enumerate(bars):
    x = pad_l + 12 + i * slot + (slot - barw) / 2
    if b['kind'] in ('start', 'end'):
        ytop, ybot = y(b['total'] if b['kind'] == 'start' else b['val']), y(AXMIN)
    else:
        ytop, ybot = y(b['hi']), y(b['lo'])
        if ybot - ytop < 3.0:
            mid = (ytop + ybot) / 2
            ytop, ybot = mid - 1.5, mid + 1.5
    cls = {'start': 'bar-start', 'end': 'bar-end'}.get(
        b['kind'], 'bar-up' if b['val'] > 0 else 'bar-down')
    svg.append('<rect class="%s" x="%.1f" y="%.1f" width="%.1f" height="%.1f" rx="2"/>'
               % (cls, x, ytop, barw, ybot - ytop))
    if b['kind'] in ('start', 'end'):
        txt = m(b['val'])
    else:
        txt = ('+' if b['val'] > 0 else '\u2212') + '\u00a3' + '{:,.2f}'.format(abs(b['val']))
    svg.append('<text class="val" x="%.1f" y="%.1f" text-anchor="middle">%s</text>'
               % (x + barw / 2, ytop - 7, txt))
    if b['kind'] == 'step':
        svg.append('<text class="run" x="%.1f" y="%.1f" text-anchor="middle">%s</text>'
                   % (x + barw / 2, ybot + 13, m(b['total'])))
    if i < len(bars) - 1:
        svg.append('<line class="connect" x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f"/>'
                   % (x + barw, y(b['total']), x + slot, y(b['total'])))
    words, lines_, cur = b['label'].split(' '), [], ''
    for w in words:
        if len(cur) + len(w) + 1 > 24:
            lines_.append(cur)
            cur = w
        else:
            cur = (cur + ' ' + w).strip()
    lines_.append(cur)
    for j, ln in enumerate(lines_[:5]):
        svg.append('<text class="lbl" x="%.1f" y="%.1f" text-anchor="end" '
                   'transform="rotate(-30 %.1f %.1f)">%s</text>'
                   % (x + barw / 2, pad_t + plot_h + 20 + j * 11,
                      x + barw / 2, pad_t + plot_h + 20 + j * 11, E(ln)))
svg.append('<line class="axisline" x1="%d" y1="%.1f" x2="%d" y2="%.1f"/>'
           % (pad_l, y(AXMIN), bw - 20, y(AXMIN)))
svg.append('<text class="axis" x="%d" y="%.1f" text-anchor="end">\u00a317,750</text>'
           % (pad_l - 8, y(AXMIN) + 4))
svg.append('<text class="axis" x="%d" y="%.1f">value axis starts at \u00a317,750, not nil</text>'
           % (pad_l + 2, pad_t - 12))
svg.append('</svg>')
BRIDGE_SVG = '\n'.join(svg)

# ----------------------------------------------------------- channel chart
order = sorted(CHREV, key=lambda k: CHREV[k], reverse=True)
cw, chh = 1120, 360
cpl, cpb, cpt = 70, 70, 26
cplot = chh - cpb - cpt
cslot = (cw - cpl - 30) / len(order)
cbar = cslot * 0.5
cmax = D('7500')
def cy(v):
    return cpt + cplot - float(D(v) / cmax) * cplot

csvg = ['<svg viewBox="0 0 %d %d" role="img" aria-label="Attributed revenue by channel" class="chart">'
        % (cw, chh)]
for gv in range(0, 7501, 1500):
    gy = cy(gv)
    csvg.append('<line class="grid" x1="%d" y1="%.1f" x2="%d" y2="%.1f"/>' % (cpl, gy, cw - 20, gy))
    csvg.append('<text class="axis" x="%d" y="%.1f" text-anchor="end">%s</text>'
                % (cpl - 8, gy + 4, '\u00a3{:,}'.format(gv)))
for i, ch in enumerate(order):
    x = cpl + 12 + i * cslot + (cslot - cbar) / 2
    ytop = cy(CHREV[ch])
    csvg.append('<rect class="bar-ch" x="%.1f" y="%.1f" width="%.1f" height="%.1f" rx="2"/>'
                % (x, ytop, cbar, cpt + cplot - ytop))
    csvg.append('<text class="val" x="%.1f" y="%.1f" text-anchor="middle">%s</text>'
                % (x + cbar / 2, ytop - 8, m(CHREV[ch])))
    csvg.append('<text class="chlbl" x="%.1f" y="%.1f" text-anchor="middle">%s</text>'
                % (x + cbar / 2, cpt + cplot + 20, E(ch)))
    csvg.append('<text class="chsub" x="%.1f" y="%.1f" text-anchor="middle">'
                '%s attributed orders</text>'
                % (x + cbar / 2, cpt + cplot + 36, '{:.2f}'.format(CHORD[ch])))
csvg.append('<line class="axisline" x1="%d" y1="%.1f" x2="%d" y2="%.1f"/>'
            % (cpl, cy(0), cw - 20, cy(0)))
csvg.append('</svg>')
CHANNEL_SVG = '\n'.join(csvg)

# ------------------------------------------------------------------ table
rows = []
for l in LINES:
    rows.append(
      '<tr data-channel="%s" data-status="%s">'
      '<td class="mono">%s</td><td>%s</td><td>%s</td><td class="mono">%s</td>'
      '<td class="rule">%s</td><td><span class="pill pill-%s">%s</span></td>'
      '<td class="num" data-v="%s">%s</td><td class="num" data-v="%s">%s</td>'
      '<td class="mono owner">%s</td></tr>' % (
        E(l['channel']), E(l['status']), E(l['line']), E(l['channel']), E(l['campaign']),
        E(l['print_page']), E(RULES[l['line']]), l['status'].lower(), E(l['status']),
        l['orders'], '{:.2f}'.format(D(l['orders'])),
        l['revenue'], m(l['revenue']), E(l['owner']) or '&mdash;'))
TABLE_ROWS = '\n'.join(rows)

channels = []
seen = []
for l in LINES:
    if l['channel'] not in seen:
        seen.append(l['channel'])
for c in seen:
    channels.append('<option value="%s">%s</option>' % (E(c), E(c)))
CH_OPTS = ''.join(channels)

n_restated = sum(1 for l in LINES if l['status'] == 'Restated')
n_conf = sum(1 for l in LINES if l['status'] == 'Confirmed')
n_merged = sum(1 for l in LINES if l['status'] == 'Merged')

CHANNEL_LIST = ''.join(
    '<li><span>%s</span><b>%s</b></li>' % (E(ch), m(CHREV[ch])) for ch in order)

DOC = """<!DOCTYPE html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Q3 2026 attribution pack &mdash; Saltmarsh Outfitters</title>
<style>
:root{
  --ink:#10211f; --mut:#5d7471; --line:#d8e3e0; --bg:#f4f7f6; --card:#ffffff;
  --teal:#15635c; --teal2:#2e8e85; --sand:#b8893f; --red:#a8452f; --green:#2f6b3f;
}
*{box-sizing:border-box}
html{-webkit-text-size-adjust:100%}
body{margin:0;background:var(--bg);color:var(--ink);
  font-family:"Helvetica Neue",Helvetica,Arial,sans-serif;line-height:1.5}
.wrap{max-width:1180px;margin:0 auto;padding:28px 20px 64px}
header.top{border-bottom:3px solid var(--teal);padding-bottom:14px;margin-bottom:26px}
header.top .eyebrow{font-size:12px;letter-spacing:.14em;text-transform:uppercase;color:var(--teal);
  font-weight:700}
header.top h1{margin:6px 0 4px;font-size:30px;letter-spacing:-.01em}
header.top p{margin:0;color:var(--mut);font-size:14px}
.headline{display:flex;gap:18px;flex-wrap:wrap;margin-bottom:28px}
.kpi{background:var(--card);border:1px solid var(--line);border-radius:10px;padding:22px 26px}
.kpi.primary{flex:2 1 520px;border-top:5px solid var(--teal)}
.kpi.second{flex:1 1 300px;border-top:5px solid var(--sand)}
.kpi .cap{font-size:12px;letter-spacing:.12em;text-transform:uppercase;color:var(--mut);
  font-weight:700;margin-bottom:6px}
.kpi .fig{font-size:54px;font-weight:700;letter-spacing:-.025em;line-height:1.05;
  font-variant-numeric:tabular-nums}
.kpi.second .fig{font-size:38px;color:var(--sand)}
.kpi .sub{font-size:13px;color:var(--mut);margin-top:8px}
.kpi.primary .fig{color:var(--teal)}
.strip{display:flex;gap:18px;flex-wrap:wrap;margin:-10px 0 30px}
.mini{background:var(--card);border:1px solid var(--line);border-radius:8px;padding:12px 16px;
  flex:1 1 180px}
.mini .cap{font-size:11px;letter-spacing:.1em;text-transform:uppercase;color:var(--mut);font-weight:700}
.mini .fig{font-size:20px;font-weight:700;font-variant-numeric:tabular-nums}
section{background:var(--card);border:1px solid var(--line);border-radius:10px;padding:24px 26px;
  margin-bottom:26px}
section h2{margin:0 0 4px;font-size:19px}
section .note{margin:0 0 18px;color:var(--mut);font-size:13.5px;max-width:92ch}
.chart{width:100%;height:auto;display:block}
.grid{stroke:#e7eeec;stroke-width:1}
.axisline{stroke:#9fb4b0;stroke-width:1}
.connect{stroke:#b9c9c6;stroke-width:1;stroke-dasharray:3 3}
.axis{font-size:11px;fill:#7c908d}
.val{font-size:11.5px;fill:#243a37;font-weight:700;font-variant-numeric:tabular-nums}
.run{font-size:10.5px;fill:#869996;font-variant-numeric:tabular-nums}
.lbl{font-size:10px;fill:#506764}
.chlbl{font-size:12.5px;fill:#243a37;font-weight:700}
.chsub{font-size:10.5px;fill:#869996}
.bar-start{fill:#3d5d59}.bar-end{fill:var(--teal)}
.bar-up{fill:var(--green)}.bar-down{fill:var(--red)}.bar-ch{fill:var(--teal2)}
.legend{display:flex;gap:16px;flex-wrap:wrap;font-size:12px;color:var(--mut);margin-top:12px}
.legend i{display:inline-block;width:11px;height:11px;border-radius:2px;margin-right:6px}
.chlist{list-style:none;margin:16px 0 0;padding:0;display:flex;flex-wrap:wrap;gap:8px 26px;
  font-size:13.5px}
.chlist li{display:flex;gap:10px}
.chlist span{color:var(--mut)}
.chlist b{font-variant-numeric:tabular-nums}
.controls{display:flex;gap:12px;flex-wrap:wrap;align-items:flex-end;margin-bottom:14px}
.controls label{display:flex;flex-direction:column;font-size:11px;letter-spacing:.1em;
  text-transform:uppercase;color:var(--mut);font-weight:700;gap:4px}
.controls input,.controls select{font:inherit;font-size:14px;padding:7px 9px;border:1px solid var(--line);
  border-radius:6px;background:#fff;color:var(--ink);min-width:190px;text-transform:none;letter-spacing:0}
.controls button{font:inherit;font-size:13px;padding:8px 14px;border:1px solid var(--line);
  border-radius:6px;background:#fff;cursor:pointer;color:var(--ink)}
.controls button:hover{background:#eef4f2}
.tablewrap{overflow-x:auto}
table{border-collapse:collapse;width:100%;font-size:13px}
th,td{text-align:left;padding:9px 10px;border-bottom:1px solid var(--line);vertical-align:top}
thead th{background:#eef4f2;font-size:11px;letter-spacing:.07em;text-transform:uppercase;
  color:#3c5551;cursor:pointer;user-select:none;white-space:nowrap;position:relative}
thead th:hover{background:#e3edeb}
thead th .ar{opacity:.35;font-size:10px;margin-left:4px}
thead th.sorted .ar{opacity:1}
td.num,th.num{text-align:right;font-variant-numeric:tabular-nums;white-space:nowrap}
td.mono{font-family:"SFMono-Regular",Consolas,"Liberation Mono",Menlo,monospace;font-size:12px;
  white-space:nowrap}
td.owner{font-size:11.5px}
td.rule{min-width:280px;max-width:420px;color:#3c5551;font-size:12px}
tbody tr:hover{background:#f7faf9}
tfoot td{font-weight:700;background:#eef4f2;border-bottom:none}
.pill{display:inline-block;padding:2px 9px;border-radius:999px;font-size:11px;font-weight:700;
  letter-spacing:.04em;white-space:nowrap}
.pill-restated{background:#fdf0e6;color:#8a4f16;border:1px solid #efd2b4}
.pill-confirmed{background:#e8f3ec;color:#255c37;border:1px solid #bfdcc9}
.pill-merged{background:#eceff5;color:#3f4a63;border:1px solid #ccd4e2}
.count{font-size:12px;color:var(--mut);margin-top:10px}
footer{color:var(--mut);font-size:12.5px;line-height:1.7;border-top:1px solid var(--line);
  padding-top:18px}
footer b{color:var(--ink)}
@media print{body{background:#fff}section,.kpi,.mini{break-inside:avoid}.controls{display:none}}
</style>
</head>
<body>
<div class="wrap">

<header class="top">
  <div class="eyebrow">Saltmarsh Outfitters &middot; Marketing Effectiveness</div>
  <h1>Q3 2026 campaign attribution pack</h1>
  <p>1 July to 30 September 2026, UK local time. Stated on 21 October 2026 under Attribution Standard
     AS-2026 edition 2. Revenue is in pounds sterling, ex VAT. Corrigendum 1 commences for orders
     placed on or after 1 October 2026 and has no effect on this quarter.</p>
</header>

<div class="headline">
  <div class="kpi primary">
    <div class="cap">Attributed revenue, Q3 2026</div>
    <div class="fig">__ATTR__</div>
    <div class="sub">__ATTR_ORD__ attributed orders across __NLINES__ campaign lines. Attributed revenue
      is the sum of every line except Direct / unattributed (s8.4).</div>
  </div>
  <div class="kpi second">
    <div class="cap">Direct / unattributed</div>
    <div class="fig">__DIRECT__</div>
    <div class="sub">__DIRECT_ORD__ conversions with no touch left (s5.3). A line of the ledger, but not
      attributed revenue.</div>
  </div>
</div>

<div class="strip">
  <div class="mini"><div class="cap">Conversions in the quarter</div><div class="fig">__CONV__</div></div>
  <div class="mini"><div class="cap">Total online revenue ex VAT</div><div class="fig">__TOTAL__</div></div>
  <div class="mini"><div class="cap">Lines restated</div><div class="fig">__NREST__ of 17</div></div>
  <div class="mini"><div class="cap">Lines confirmed</div><div class="fig">__NCONF__</div></div>
  <div class="mini"><div class="cap">Lines merged</div><div class="fig">__NMERG__</div></div>
</div>

<section>
  <h2>From the keyed ledger to the restated attributed revenue</h2>
  <p class="note">Jago Penrose keyed the working ledger from the legacy attribution print on 9 October,
     on the legacy tool's edition 1 settings. Each step below switches on one further rule of AS-2026
     edition 2. The first step removes the row keyed separately for the Klaviyo re-send of the Autumn
     Edit, which the print counted as a second heading for the same campaign.</p>
  __BRIDGE__
  <div class="legend">
    <span><i style="background:#3d5d59"></i>Keyed total</span>
    <span><i style="background:var(--green)"></i>Rule adds revenue</span>
    <span><i style="background:var(--red)"></i>Rule removes revenue</span>
    <span><i style="background:var(--teal)"></i>Restated attributed revenue</span>
  </div>
</section>

<section>
  <h2>Attributed revenue by channel</h2>
  <p class="note">Position-based credit under s6.1: a single standing touch takes 100 per cent, two
     touches take 50 per cent each, and with three or more the first and last take 40 per cent each
     while the touches between them share 20 per cent equally.</p>
  __CHANNEL__
  <ul class="chlist">__CHLIST__</ul>
</section>

<section>
  <h2>The Q3 2026 ledger, line by line</h2>
  <p class="note">Every Q3 2026 line of the campaign ledger as closed in the attribution base. Click a
     column heading to sort; use the boxes to filter. Figures are the figures in the base.</p>
  <div class="controls">
    <label>Search line, campaign, rule or owner
      <input id="q" type="search" placeholder="e.g. Autumn, s5.2, priya" autocomplete="off"></label>
    <label>Channel<select id="fch"><option value="">All channels</option>__CH_OPTS__</select></label>
    <label>Status<select id="fst"><option value="">All statuses</option>
      <option value="Restated">Restated</option><option value="Confirmed">Confirmed</option>
      <option value="Merged">Merged</option></select></label>
    <button type="button" id="reset">Clear filters</button>
  </div>
  <div class="tablewrap">
  <table id="ledger">
    <thead><tr>
      <th data-k="t">Line<span class="ar">&#9650;&#9660;</span></th>
      <th data-k="t">Channel<span class="ar">&#9650;&#9660;</span></th>
      <th data-k="t">Campaign<span class="ar">&#9650;&#9660;</span></th>
      <th data-k="t">Print page<span class="ar">&#9650;&#9660;</span></th>
      <th data-k="t">Rule that decided it<span class="ar">&#9650;&#9660;</span></th>
      <th data-k="t">Status<span class="ar">&#9650;&#9660;</span></th>
      <th data-k="n" class="num">Attributed orders<span class="ar">&#9650;&#9660;</span></th>
      <th data-k="n" class="num">Attributed revenue<span class="ar">&#9650;&#9660;</span></th>
      <th data-k="t">Budget owner<span class="ar">&#9650;&#9660;</span></th>
    </tr></thead>
    <tbody>
__TABLE__
    </tbody>
    <tfoot><tr>
      <td colspan="6">Attributed revenue (every line except Direct / unattributed)</td>
      <td class="num">__ATTR_ORD__</td><td class="num">__ATTR__</td><td></td>
    </tr><tr>
      <td colspan="6">Direct / unattributed</td>
      <td class="num">__DIRECT_ORD__</td><td class="num">__DIRECT__</td><td></td>
    </tr></tfoot>
  </table>
  </div>
  <div class="count" id="count"></div>
</section>

<footer>
  <p><b>Records.</b> Orders and refunds: the payment system. Touches: the event stream. Whether a
     contact was a subscribed member of an audience: the ESP that sent the email. The lawful basis for
     marketing: the CRM. The UTM map, the order adjustments and the channel owners: the attribution
     base, as they stand when the run is closed (s1.3, s7.4). Printed reports and exports are copies as
     at the moment they were taken, and are not relied on where they differ from the systems.</p>
  <p><b>Rounding.</b> The revenue of a conversion is (amount paid &minus; refunds netted) / 1.20,
     stated to the penny (s3.1). Each line is worked from those figures and rounded once, half up, to
     two decimal places (s6.2); totals are the sums of the rounded lines. Refunds are netted when
     created by 23:59 UK on 14 October 2026 (s3.2).</p>
  <p><b>Not relied on.</b> Platform-reported conversions, the finance check sheet, figures already given
     to the board, the marketing team wiki glossary, and requests from channel owners or the executive.
     No other function's figure, report or instruction changes a line (s1.2).</p>
  <p>Full workings, order by order, are in the Q3 2026 attribution exceptions dossier, which carries one
     section for every line that does not end up Confirmed.</p>
</footer>

</div>
<script>
(function(){
  var tb=document.querySelector('#ledger tbody'),
      all=Array.prototype.slice.call(tb.rows),
      q=document.getElementById('q'),
      fch=document.getElementById('fch'),
      fst=document.getElementById('fst'),
      cnt=document.getElementById('count'),
      ths=Array.prototype.slice.call(document.querySelectorAll('#ledger thead th')),
      sortCol=-1,sortDir=1;

  function apply(){
    var t=q.value.toLowerCase().trim(), c=fch.value, s=fst.value, shown=0;
    all.forEach(function(r){
      var ok=(!c||r.dataset.channel===c)&&(!s||r.dataset.status===s)&&
             (!t||r.textContent.toLowerCase().indexOf(t)>-1);
      r.style.display=ok?'':'none';
      if(ok)shown++;
    });
    cnt.textContent='Showing '+shown+' of '+all.length+' Q3 2026 lines.';
  }
  function sortBy(i){
    sortDir = (sortCol===i) ? -sortDir : 1;
    sortCol = i;
    var num = ths[i].dataset.k==='n';
    var rows=all.slice().sort(function(a,b){
      var x=a.cells[i], y=b.cells[i];
      if(num){ return (parseFloat(x.dataset.v)-parseFloat(y.dataset.v))*sortDir; }
      return x.textContent.trim().localeCompare(y.textContent.trim(),'en')*sortDir;
    });
    rows.forEach(function(r){tb.appendChild(r);});
    ths.forEach(function(th,j){
      th.classList.toggle('sorted', j===i);
      th.setAttribute('aria-sort', j===i ? (sortDir===1?'ascending':'descending') : 'none');
    });
  }
  ths.forEach(function(th,i){
    th.tabIndex=0;
    th.addEventListener('click',function(){sortBy(i);});
    th.addEventListener('keydown',function(e){if(e.key==='Enter'||e.key===' '){e.preventDefault();sortBy(i);}});
  });
  [q,fch,fst].forEach(function(el){el.addEventListener('input',apply);});
  document.getElementById('reset').addEventListener('click',function(){
    q.value='';fch.value='';fst.value='';apply();});
  apply();
})();
</script>
</body>
</html>
"""

total_online = ATTR + DIRECT
repl = {
 '__ATTR__': m(ATTR), '__DIRECT__': m(DIRECT),
 '__ATTR_ORD__': '{:.2f}'.format(ATTR_ORD),
 '__DIRECT_ORD__': '{:.2f}'.format(D(next(l['orders'] for l in LINES if l['channel'] == 'Direct'))),
 '__NLINES__': str(sum(1 for l in LINES if l['channel'] != 'Direct')),
 '__CONV__': str(P['conversions']),
 '__TOTAL__': m(total_online),
 '__NREST__': str(n_restated), '__NCONF__': str(n_conf), '__NMERG__': str(n_merged),
 '__BRIDGE__': BRIDGE_SVG, '__CHANNEL__': CHANNEL_SVG, '__CHLIST__': CHANNEL_LIST,
 '__TABLE__': TABLE_ROWS, '__CH_OPTS__': CH_OPTS,
}
for k, v in repl.items():
    DOC = DOC.replace(k, v)
open('/workspace/out/q3-2026-attribution-pack.html', 'w').write(DOC)
print('pack written', len(DOC), 'bytes')
