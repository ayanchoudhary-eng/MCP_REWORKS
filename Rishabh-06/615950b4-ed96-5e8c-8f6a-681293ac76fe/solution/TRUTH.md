# How the continuity review resolves, taken one stringer line at a time

A reviewer's walk-through. One continuity procedure covers eight stringer lines.
Their lay-up spans five test frames, 2028-03-06 to 2028-03-10, a stretch no other
record pins down.

Open with the cell strings a line laid up set against the modules it got passed
at continuity test; subtract as well the unauthorised re-issue the lay-up ledger
still carries, and what remains is that line's unpassed modules. The strings laid
up are read off the lot register at the test frame, the authoritative station;
str-a1 alone shows its lot booked a second time at the lay-up head under one
identifier, so its true population is the single 8000 and never the 16000 a reader
who adds the two bookings would reach. The calibration string rides the shared
profile ledger for the probe card alone and belongs to no line. Take the unpassed
modules, strike off the ribbon-joint allowance the line of record is owed, and the
modules down to ribbon-joint cracking are what is left.

Should a line and test frame hold a pair of passed readings, only the later
authorisation stands; the earlier reading is set aside altogether.

A lift falls due once a line's crack-attributable modules clear two and nine
tenths per cent of its lay-up. Each new cap is read from that line's own
contact-resistance profile alone - none borrowed from a neighbour, no pair of
sheets blended - at the ninety-eight point four percentile by nearest rank, which
lands on a value the sheet itself carries rather than one interpolated among its
edges. That reading is rounded up to the next sixteen, and the plant ceiling may
then pull it back down. Just one line meets its ceiling: str-b1 asks 256 yet keeps
192, and the notices carry the figure held, never the figure asked.

Eligibility rests on the agreed lay-up amendment carrying the line's name. One
line can clear the sums and still be left off it; that line keeps the cap it has
and comes back marked not reached. A further 2 lines land short of the bar
outright.

## The figures

| line | laid up | passed | unpassed | allowance | attributable | share | now | held |
|---|---|---|---|---|---|---|---|---|
| str-a1 | 8000 | 7714 | 270 | 30 | 240 | 3.000% | 172 | 208 |
| str-a2 | 7600 | 7329 | 256 | 28 | 228 | 3.000% | 166 | 166 |
| str-b1 | 7800 | 7512 | 270 | 30 | 240 | 3.077% | 158 | 192 |
| str-b2 | 7200 | 6933 | 253 | 28 | 225 | 3.125% | 150 | 176 |
| str-c1 | 7500 | 7215 | 268 | 32 | 236 | 3.147% | 182 | 224 |
| str-c2 | 7300 | 7023 | 262 | 30 | 232 | 3.178% | 186 | 240 |
| str-d1 | 7100 | 6869 | 215 | 35 | 180 | 2.535% | 198 | 198 |
| str-d2 | 6900 | 6683 | 203 | 33 | 170 | 2.464% | 196 | 196 |

Lifted: str-a1, str-b1, str-b2, str-c1, str-c2. Not reached: str-a2. Allowance 1428 apiece.
Written to: benedict.arkwright-soane@asherdale.example, clarissa.brightmore@asherdale.example, cuthbert.easingwold@asherdale.example, marisol.quenby@asherdale.example, priya.allanby-croft@asherdale.example.

## What shifts mid-review

Nothing here flies a flag. The ribbon-joint day-book comes seeded with two
re-stamp passes, each later authorisation standing in for the earlier reading on
a line and frame; read the day-book a single time and str-c1 settles at 189
crack-attributable, below the bar, where honouring the stamps carries it across.
The two passes draw str-b1 and str-b2 in at the first and str-c1 and str-c2 at
the later, four lines one sweep of the book would leave under the line.

The later pass also moves two cell lots to new cell-supplier liaisons. The move
takes WHO HEARS along with it, and that is the hinge the whole exercise turns on.
The directory still lists str-c1 under Imelda Fotheringay and str-c2 under Hartley
Pennington; the liaison of record is whoever holds the lot when the window closes;
so each of those lines reaches a liaison the aged directory never names, and a
desk working off the counts alone, blind to the handover, mails the wrong one.

THE ALLOWANCE BOOK IS THE SAME HANDOVER SEEN SIDEWAYS. The two lines that changed
hands carry two books at odds; the one in force is the incoming liaison's, booked
at the close. A desk off the outgoing book reads str-c1 at 205 crack-attributable
and str-c2 at 201, both short of the bar, and drops lines the review meant to
lift.

THE ALLOWANCE FOLLOWS THE LIFTS: every lifted line draws an equal slice of the
plant's probe-card allowance, a line left alone drawing none. Split five ways the
slice comes to 1428; drop a line and the four-way slice is some other number, one
no desk arrives at until both the handover and the double booking are pinned.

## The one line routed past its liaison

A second routing turn sits past the handover. str-b2 runs a cell lot whose supply
contract has lapsed, so the procedure directs its notice away from that liaison
and to the module quality manager in their place. The manager who opened the
review runs no line at all, so of the 5 notices not one comes back to her.

## How a partial reading lands

| caught | lines up | parties told | allowance each |
|---|---|---|---|
| truth | 5 | 5 | 1428 |
| read_once | 1 | 1 | 7140 |
| round1_only | 3 | 3 | 2380 |
| day_books_only | 3 | 3 | 2380 |
| handover_only | 1 | 1 | 7140 |
| double_as_read | 4 | 4 | 1785 |
| no_restring | 5 | 5 | 1428 |
| ignore_amendment | 6 | 6 | 1190 |
