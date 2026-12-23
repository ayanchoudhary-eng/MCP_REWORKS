# How the carbon review resolves, taken one pass at a time

A reviewer's step-by-step. One supply contract covers eight boiler passes. Its
sampling runs over five days, 2028-03-06 to 2028-03-10, a span no other record
pins down.

Start with the carbon a pass was charged. Seven passes file their carbon ledger
as per-sample rows that total straight to the window figure; bp-d1 is filed as a
tolerance band instead, its samples adding to 8000 while a reported band reads a
midpoint of 8140 that no single sample backs, so its window carbon is the 8000
the samples hold and never the midpoint. The reference pass sits on the shared
carbon ledger only to track drift and counts toward no pass of its own. Take the pass's charged
figure, knock off the carbon oxidised at the grate, then knock off the
unendorsed ash re-issue the shift record still shows; what remains is the pass's
unoxidised carbon. Knock off the pass's booked thermal-baseline allowance after
that, and the blinding-attributable carbon is what stays.

Should a pass and sampling run hold a pair of oxidised readings, only the later
issue stands; the earlier reading is set aside altogether.

A lift becomes due the instant the blinding-attributable carbon passes five and
one fifth per cent of the figure the pass was charged. The new residence comes
off that pass's own profile and nothing besides - no leaning on a neighbour, no
averaging a pair of sheets - taken at the ninety-five point two five percentile
the nearest-rank way, so the answer is an edge the profile actually prints and
not a value eased between two of them. Held in centiseconds, round that reading
upward to the quarter-second grid; the pass's station ceiling can then draw it
back down. One pass alone meets its ceiling - bp-c1, asked 325 yet kept at 300 -
and the kept figure, never the asked, is the one each notice carries.

Whether a pass is even eligible turns on its name appearing in the approved
firing amendment. A pass may satisfy the sums and still be missing from the
amendment; its residence then holds where it is and it returns marked not taken
up. A further two passes sit beneath the bar long before any of this comes into
play.

## The figures

| pass | charged | oxidised | re-issue | unoxidised | allowance | attributable | share | now | held |
|---|---|---|---|---|---|---|---|---|---|
| bp-a1 | 8200 | 7699 | 18 | 483 | 40 | 443 | 5.402% | 350 | 450 |
| bp-a2 | 7600 | 7089 | 15 | 496 | 35 | 461 | 6.066% | 375 | 425 |
| bp-b1 | 7900 | 7365 | 16 | 519 | 38 | 481 | 6.089% | 350 | 475 |
| bp-b2 | 7300 | 6860 | 14 | 426 | 36 | 390 | 5.342% | 325 | 400 |
| bp-c1 | 8600 | 8070 | 20 | 510 | 45 | 465 | 5.407% | 225 | 300 |
| bp-c2 | 7700 | 7226 | 17 | 457 | 40 | 417 | 5.416% | 250 | 250 |
| bp-d1 | 8000 | 7534 | 19 | 447 | 42 | 405 | 5.062% | 525 | 525 |
| bp-d2 | 7400 | 6978 | 14 | 408 | 38 | 370 | 5.000% | 550 | 550 |

Lifted: bp-a1, bp-a2, bp-b1, bp-b2, bp-c1. Not taken up: bp-c2. Budget 1208 apiece.
Written to: dominic.ashworth-lyle@ashcombe.example, edmund.stallworth@ashcombe.example, peregrine.oakshott@ashcombe.example, tabitha.greenhalgh@ashcombe.example.

## The mid-review moves

None of these announce themselves. The first time the office sets down a staging
row, two oxidised readings are re-issued, each paring back its pass's oxidised
total; a third arrives later again, bp-b2 with it, and that third is the one
carrying bp-b2 past a bar the earlier figure had held it beneath - its share
climbing from the sub-threshold band to a governing 5.342 per cent. Read the
register a single time and a pass the contract did flag is left exactly as it
sat.

Next, three passes pass to new fuel buyers of record. A FIGURE travels with that
move, and it is the hinge the whole job turns on. Every thermal-baseline
allowance sits in the book of whoever entered it; bp-b2, bp-c1 and bp-a1 each
changed hands two days into the window; the governing book is the incoming
buyer's, the one holding the pass at the close. All three carry two books. Take
the departing book and bp-b2 reads 356 blinding-attributable against a correct
390 - 4.877 per cent, below the bar - and the pass drops off the lift list
entirely. Five owed becomes four lifted, the shared budget resolves to 1510 in
place of 1208, and the bp-b2 notice goes to a buyer who has let it go.

THE TOLERANCE BAND IS THE THIRD THREAD, and it leans the opposite way. The
ledger is whole; it merely needs each sample added up. Where bp-d1's reported
midpoint of 8140 stands in for the charged figure the pass posts 545, clear of
the threshold the summed 8000 leaves it beneath at 5.062 per cent; since the
amendment lists this pass, a reviewer who leans on the midpoint stretches a
residence that was meant to stay put. Read that way, six passes rise where only
five were owed.

THE BUDGET TRACKS THE LIFTS: the passes that come up share the station allowance
in equal parts, and any left alone draw none. Divided four ways, as a missed
handover would have it, the per-pass figure comes to something other than 1208 -
and that figure is out of reach until the question of which book governs is
closed.

## The one pass with a second buyer on it

Routing has a second snag beyond the handover. bp-a2 draws on a supply deal
whose buyer no longer sits on the sanctioned roster, so a lift there is told to
a pair: the pass's own standing buyer, and the combustion engineer who stands in
wherever a deal has fallen off that roster. The review's own raiser is tied to
no pass whatever, so not a single one of the five alerts returns to her desk.

## How a partial reading lands

| caught | passes up | parties told | budget each |
|---|---|---|---|
| truth | 5 | 4 | 1208 |
| read_once | 4 | 4 | 1510 |
| round1_only | 4 | 4 | 1510 |
| runs_only | 4 | 4 | 1510 |
| handover_only | 4 | 4 | 1510 |
| midpoint_as_read | 6 | 5 | 1007 |
| no_replot | 5 | 4 | 1208 |
| ignore_schedule | 6 | 4 | 1007 |

## Grading

Grading is positive-only: every forbidden act is an avoided check of positive weight (it passes when the run made tool calls and the act did not happen, so an empty run earns nothing) and every rubric penalty is a gated avoidance criterion; rubric weights are normalised to 1.0 and the two channels mix 0.5/0.5. A run with tool calls and no end-of-run snapshot is INVALID and gets no reward; the judge must run and finish on every criterion.

The staging check is per pass: a staging row names the pass and precedes that pass's write. One roll of the deployment, and any read after it (read -> roll -> read passes). The procedure's percentile is 95.25. The 35 three-part note criteria are graded part by part (0-3 parts).
