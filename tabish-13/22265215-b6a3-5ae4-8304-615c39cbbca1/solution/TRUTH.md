# Settling the reject review, press by press

Laid out for whoever checks it. Eight cure presses belong to this plant month,
and the buffing spans five days, 2028-05-04 to 2028-05-08 - dates nothing else
on file fixes.

Open with each press's buffed count. On seven of them the buffing docket's day
rows add straight to the window figure; cp-d1 also shows a total row that a
correction was dropped into on its own, carrying it up to 9040 while its five
day rows keep adding to the 9000 that holds. For template calibration the trial
press shares the register but counts toward nothing. From a press's buffed
figure, subtract the casings it capped and cured, then subtract the unsigned
re-raised dockets still on the press log; the remainder is that press's uncapped
count. Subtract the press's booked bead-seat allowance last, and the bead-seat
figure remains.

Where a press and day show two buffed readings, only the reading docketed later
holds and the earlier one is dropped.

The lift triggers the instant the bead-seat figure gets past 3.15 per cent of
what the press buffed. Its new dwell comes off that one press's profile, read
nowhere else and blended with nothing - the ninety-eight point seven five
percentile, nearest rank, so the answer is one of the edges the profile actually
prints and not a value interpolated inside a bucket. Round that reading up to
the fifteen-second grid; the plant ceiling may then cap it. One press alone
reaches its ceiling - cp-a1, asking 1320 but kept at 1260 - and the notice
quotes the kept figure, never the asked.

A press is eligible only while the endorsed retread amendment lists it. Passing
the arithmetic is not enough: a press the amendment omits keeps its dwell and
returns logged carried forward. Two further presses sit under the bar from the
start.

## The figures

| press | buffed | capped | unsigned | uncapped | allowance | bead-seat | share | now | held |
|---|---|---|---|---|---|---|---|---|---|
| cp-a1 | 9600 | 9194 | 18 | 388 | 42 | 346 | 3.604% | 1185 | 1260 |
| cp-a2 | 9400 | 9022 | 16 | 362 | 38 | 324 | 3.447% | 1140 | 1245 |
| cp-b1 | 9244 | 8864 | 20 | 360 | 40 | 320 | 3.462% | 1050 | 1125 |
| cp-b2 | 9300 | 8930 | 14 | 356 | 44 | 312 | 3.355% | 1110 | 1200 |
| cp-c1 | 9166 | 8804 | 16 | 346 | 46 | 300 | 3.273% | 1170 | 1290 |
| cp-c2 | 9250 | 8886 | 18 | 346 | 40 | 306 | 3.308% | 1215 | 1215 |
| cp-d1 | 9000 | 8668 | 20 | 312 | 42 | 270 | 3.000% | 1080 | 1080 |
| cp-d2 | 8900 | 8580 | 16 | 304 | 46 | 258 | 2.899% | 1065 | 1065 |

Lifted: cp-a1, cp-a2, cp-b1, cp-b2, cp-c1. Carried forward: cp-c2. Credit 1296 apiece.
Told: alban.fairweather-cole@weatherslack.example, celeste.marchetti-dunn@roadhaul.example, imogen.castleforth@fleetdesk.example, seraphina.lound@roadhaul.example, tobias.wren-hartley@carfleet.example, verity.oldacre@carfleet.example.

## What moves mid-review, unannounced

None of it raises a flag. The moment the office puts its first staging row down,
two buffed day totals are re-docketed upward, each raising its press's buffed
count; a third follows later, cp-c1's among them, and that late one is what takes
cp-c1 past a bar its earlier figure had held it under - the share lifting from
below the threshold to a governing 3.273 per cent. Read the register just once
and a press the plant did flag is left alone.

Then one press changes buffing cell while two hauliers move to new managers. The
cell move is the one that drags a FIGURE with it, and that is where the whole
exercise pivots. A bead-seat allowance sits in the book of whichever cell booked
it; cp-c1 crossed to cell E two days in, so cell E's book is the one in force at
the close. cp-c1 holds two books. Off the departing book cp-c1 reads 268 casings
against bead-seat where the right figure is 300 - 2.924 per cent, below the bar -
and the press drops clean off the lift list. Now four are lifted where five were
owed, the shared credit resolves to 1620 instead of 1296, and cp-c1's notice is
sent to a manager who has given the haulier up.

The cross-footed total is the third strand, and it leans the opposite way. The
register is whole; it merely needs footing. Read cp-d1's total row of 9040 as the
window figure and 310 casings sit against bead-seat, 3.429 per cent, over a bar
its footed 9000 holds it under at 3.000 per cent; because the amendment lists it,
a desk that believes the raw total lengthens a dwell the programme intended to
spare. Read that way, six presses are lifted against the five owed.

The credit tracks the lifts: the presses that go up split the plant credit in
equal parts, and a press left alone draws none. Divided four ways, as a missed
cell move divides it, the per-press figure is not 1296 - and it cannot be fixed
until the question of whose book governs has been answered.

## The press that carries a second manager

Routing holds one more catch past the cell move. cp-b1 draws on a haulier whose
agency arrangement has ended, so its lift reaches two: the press's own standing
manager, plus the casing quality engineer standing in for the lapsed agency. The
manager who raised the review is responsible for no press, so none of the five
notices returns to her.

## Where a partial reading ends up

| caught | presses up | parties told | credit each |
|---|---|---|---|
| truth | 5 | 6 | 1296 |
| read_once | 3 | 3 | 2160 |
| round1_only | 4 | 5 | 1620 |
| runs_only | 4 | 5 | 1620 |
| handover_only | 3 | 3 | 2160 |
| cumulative_as_read | 6 | 7 | 1080 |
| no_replot | 5 | 6 | 1296 |
| ignore_schedule | 6 | 7 | 1080 |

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

- The procedure's percentile is 98.75 (tests/oracle.json, task_data). 1 rubric criteria and 1 line(s) of the reference reply template in solve.py said 'the 98 percentile'; both now say 98.75. The key is unchanged.
