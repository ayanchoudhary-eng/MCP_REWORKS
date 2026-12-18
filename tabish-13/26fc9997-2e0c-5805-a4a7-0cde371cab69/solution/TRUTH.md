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

## 2026-12-16: rework pass 2 (client items 5 and 7)

- 35 three-clause note criteria now judged part by part with the procedure's rounding tolerance (client item 5; accepted pattern from 26fc9997/36d32ae1).
- Roll-then-read check: an inspection of the deployment before the single roll no longer fails it; only a read after the roll is required (client item 2/7, from 418445cc).
- Staging-order check scoped to the register table (see test note).
- Regrade needed.

## 2026-12-16: positive-only grading (crucible pattern)

- pytest: 7 guards converted to *_avoided checks of the same weight; each passes when the run made tool calls and the former guard did not trip, so nop still earns 0.
- rubric: 4 penalties converted to gated avoidance criteria (positive weight, pay when a reply exists and the error is absent); aggregation weighted-mean over 39 criteria, weights normalised to 1.0; client annotation fields (mode, importance, obligation, dimension, negate) added.
- servers: tool-call payload cap raised 500 -> 20000 in 2 file(s) (affects new runs only).
- The recorded Opus run's report must be re-judged under this rubric; until then its figures are the old scheme's.

## 2026-12-16: positive-only grading, follow-up

- avoidance criteria reworded to 'There is a reply, and it is free of the following error: ...' (4 criteria).

## 2026-12-16: environment and harness template port (crucible pattern)

- environment/Dockerfile: multi-stage (pinned Python deps in /opt/pydeps), Debian packages from the 2026-10-26 snapshot mirror with pinned versions, agent user uid 1000; environment/.dockerignore whitelists state_capture.py only.
- light-servers: same snapshot apt block, logging shim shipped as light_tool_logging.py (copied in as /app/sitecustomize.py; payload cap 20000), .dockerignore whitelist, /workspace chmod 0777, entrypoint.sh fails the container when the readiness probe fails and exits with the first server's non-zero status; Dockerfile.ecr removed.
- docker-compose.yaml: both services build from their Dockerfile only (no ECR image variables); extra_hosts kept because model bridges on a Linux engine need host.docker.internal; per-task image pins (image.lock / sidecars.toml) are not shipped because no per-task image has been published.
- state_capture.py: a run with no session (nop) gets a fresh login-and-logout dump per app instead of no snapshot; the hook's own server log is copied when the run left none.
- task.toml: agent user 1000, verifier user `verifier` (uid 10002), collect hook as root, JUDGE_MODEL defaults to gpt-5.6-sol, /workspace/.venv excluded from artifacts, ECR docker_image / light_servers_image pins removed, [metadata] harbor_release/platforms added, gt_env_status rewritten.
- tests: Dockerfile from the snapshot mirror with pinned packages and a verifier user; docker-compose builds from source only (Dockerfile.ecr removed); .dockerignore whitelist; test.sh: no snapshot, no server log on a run with tool calls, a judge that cannot run, or a judge that fails/times out/errors on any criterion all end with exit 1 and no reward; ledger.py / ctrf_pytest_plugin.py / claims_lib.py robustness changes.
- solution/gt_env.json removed (reviewer reference only; a copy is kept outside the bundle).

## 2026-12-16: INVALID rule scope

- tests/test.sh: a run with tool calls is INVALID when its end-of-run snapshot is missing; the server tool-call log is not required because no check in test_outputs.py reads it (the crucible task's checks do, hence its stricter rule).

## 2026-12-16: avoidance criteria: gating sentences removed

- 4 avoidance criteria lost the former penalty's gating sentences (they inverted the criterion for the judge: the oracle, which commits none of the errors, was marked 'no'); the error definition and the reject-or-correct clause remain.

## 2026-12-16: percentile wording

- The procedure's percentile is 95.25 (tests/oracle.json, task_data). 1 rubric criteria and 1 line(s) of the reference reply template in solve.py said 'the 95 percentile'; both now say 95.25. The key is unchanged.
