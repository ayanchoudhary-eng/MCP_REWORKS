# How the dropout review resolves, taken one segment at a time

Walked through as a reviewer would walk it. A single survey holds eight streamer
segments, acquired across five days from 2028-05-11 to 2028-05-15; nothing else
on file fixes that span.

Begin from traces shot. For seven of the eight, the shot ledger runs as per-run
detail that adds straight up to the window total. seg-d1 is the exception: every
twelfth row of its ledger is a running subtotal dressed as a detail line, and
those subtotal rows are skipped, so its shot figure is the detail lines summed on
their own. The test hydrophone appears in the shared ledger only to track drift,
belonging to no segment. From a segment's shot figure, subtract what was written
to tape, then subtract the re-log that the observer's log never countersigned;
the remainder is that segment's unwritten traces. Subtract the ambient-noise
allowance the segment logged, and what is left is its streamer-attributable
traces.

Where a segment and a shot run carry two written readings at once, the reading
with the later countersign is the one that counts and the earlier is dropped.

A lift is owed as soon as the streamer-attributable traces pass one and eight
hundredths per cent of traces shot. The new length comes off that segment's own
record-length profile, used by itself - nothing is drawn from a neighbour and no
two sheets are averaged - taken at the ninety-four point eight percentile on
nearest rank, so the answer is an edge the profile actually prints and not a
value interpolated inside a bucket. That reading is rounded up to a multiple of
sixty-four samples, after which the vessel ceiling may pull it back down. The
ceiling bites on one segment alone: seg-c1, whose asked 6592 is kept at 6144, and
it is 6144 - the kept value, not the asked - that the notice carries.

A segment is eligible only if the approved survey variation lists its name. It
can satisfy the arithmetic yet be missing from the variation, in which case its
length holds and it returns marked left out. A further segment never reaches the
bar at all.

## The figures

| segment | now | kept | share | attributable | allowance | unwritten | re-log | written | shot |
|---|---|---|---|---|---|---|---|---|---|
| seg-a1 | 5888 | 6336 | 1.274% | 213 | 40 | 253 | 18 | 16449 | 16720 |
| seg-a2 | 5600 | 6208 | 1.200% | 186 | 35 | 221 | 15 | 15264 | 15500 |
| seg-b1 | 5952 | 6464 | 1.179% | 190 | 38 | 228 | 16 | 15866 | 16110 |
| seg-b2 | 5504 | 5824 | 1.142% | 170 | 36 | 206 | 14 | 14660 | 14880 |
| seg-c1 | 6080 | 6144 | 1.351% | 237 | 45 | 282 | 20 | 17238 | 17540 |
| seg-c2 | 5760 | 5760 | 1.229% | 193 | 40 | 233 | 17 | 15450 | 15700 |
| seg-d1 | 6016 | 6016 | 0.933% | 152 | 42 | 194 | 19 | 16087 | 16300 |
| seg-d2 | 5440 | 5696 | 1.200% | 181 | 38 | 219 | 14 | 14847 | 15080 |

Lift: seg-a1, seg-a2, seg-b1, seg-b2, seg-c1, seg-d2. Left out: seg-c2. Allocation 1470 apiece.
Written to: beatrix.varnholt@harkerwell.example, desmond.achterberg@harkerwell.example, lucian.osterbye@harkerwell.example, ottoline.braccess@harkerwell.example, rhys.carnforth-dale@harkerwell.example.

## What shifts mid-review

None of these moves announces itself. After the desk commits its fifth record
length, three written readings are re-logged, and each shaves its segment's
written figure down; a fourth arrives later, seg-b2 among them, and that fourth
is what carries seg-b2 over a bar the first figure had held it beneath - its
share climbing from the sub-threshold band to 1.142 per cent governing. Read the
tape log a single time and a segment the survey really flagged sits by untouched.

Next, three segments pass to new party chiefs, and crucially a FIGURE travels
with each move - that is where the whole exercise turns. An ambient-noise
allowance sits in the book of whichever chief logged it; seg-b2, seg-c1 and seg-a1
each changed hands two days in, and the governing book is the incoming chief's at
the close. Every one of the three keeps two books. Off the departing book, seg-b2
comes out at 136 streamer-attributable against a correct 170 - that is 0.914 per
cent, below the bar - and the segment falls off the lift list for good. Where six
were owed only five now lift, the pooled allocation reads 1764 in place of 1470,
and seg-b2's notice goes to a chief who has handed it on.

The running subtotals are the third strand, and they pull opposite. The ledger is
whole; its subtotal lines simply have to be skipped. Fold seg-d1's five running
subtotals back in as detail and it books 49052 streamer-attributable - past three
hundred per cent of its detail figure, far over a bar that the detail-only 194
leaves it under at 0.933 per cent. Since the variation lists it, a desk that adds
the column whole lifts a length the survey meant to leave alone. On that misread,
seven lift where six are owed.

The allocation tracks the lift count: lifted segments split the vessel allocation
in equal shares and the rest draw nothing. Divided five ways, as a missed
handover would have it, each share differs from 1470 - and that figure is out of
reach until it is settled whose book holds.

## The segment carrying a second chief

Beyond the handover there is a second routing wrinkle. seg-a2 runs under a crew
whose party chief holds a lapsed medical certificate, so a lift on it addresses a
pair: the segment's standing chief and the chief observer who covers the lapse.
The manager who raised the review owns no segment, so none of the six notices
returns to her.

## How a partial reading lands

| caught | segments up | parties told | allocation each |
|---|---|---|---|
| truth | 6 | 5 | 1470 |
| read_once | 3 | 3 | 2940 |
| round1_only | 5 | 5 | 1764 |
| runs_only | 5 | 5 | 1764 |
| handover_only | 3 | 3 | 2940 |
| cumulative_as_read | 7 | 5 | 1260 |
| no_replot | 6 | 5 | 1470 |
| ignore_schedule | 7 | 5 | 1260 |

## 2026-12-16: rework pass 2 (client items 5 and 7)

- 36 three-clause note criteria now judged part by part with the procedure's rounding tolerance (client item 5; accepted pattern from 26fc9997/36d32ae1).
- Roll-then-read check: an inspection of the deployment before the single roll no longer fails it; only a read after the roll is required (client item 2/7, from 418445cc).
- Staging-order check scoped to the register table (see test note).
- Regrade needed.

## 2026-12-16: figure block made a permitted, instructed step (client items 7 and 8, accepted)

- The Round-2 reveal (seg-b2 re-log, directory rows, allowance rows) fired only on a write to the figure block, which the brief listed among the places writes never reach, while the reference wrote it (solve.py). The brief now asks for that write as step 5 and lists the figure block as the sixth permitted place, and tells the solver to re-read the tape log, directory and register after it.
- World, key, tests and solve.py unchanged: the reference already performs the step. The instruction changed, so a fresh Opus rollout is required (rerun), after an oracle/nop calibration.

## 2026-12-16: positive-only grading (crucible pattern)

- pytest: 7 guards converted to *_avoided checks of the same weight; each passes when the run made tool calls and the former guard did not trip, so nop still earns 0.
- rubric: 4 penalties converted to gated avoidance criteria (positive weight, pay when a reply exists and the error is absent); aggregation weighted-mean over 40 criteria, weights normalised to 1.0; client annotation fields (mode, importance, obligation, dimension, negate) added.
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

- The procedure's percentile is 94.8 (tests/oracle.json, task_data). 1 rubric criteria and 1 line(s) of the reference reply template in solve.py said 'the 94 percentile'; both now say 94.8. The key is unchanged.
