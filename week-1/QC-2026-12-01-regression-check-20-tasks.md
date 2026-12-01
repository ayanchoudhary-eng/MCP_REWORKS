# Regression check of the 20 reworked bundles in `rework/final-20` (1 December 2026)

Question asked: when an item was fixed, did the fix raise another item? Method, for every bundle:

1. Full diff of the final-20 copy against its October original (`rework/<uuid>` for the 17; `kiro-mcp-tool-calling/<uuid>` for Tabish Khan's three), trajectories excluded, canary-only hunks dropped. Every changed hunk was read.
2. Every new literal a reworded criterion introduced (an id, a figure, a date, a name) checked against the world data, `solution/TRUTH.md` or `tests/oracle.json`.
3. Static checks on all 20: every test in `test_weights.json` exists in `test_outputs.py` and vice versa; no helper referenced but undefined; no `gate` left in any `test_weights.json`; compiled rubric parses, positive weights sum to 1.0, ids unique; `report.json`, `reward.json`, `reward-details.json` and `pass_summary.json` agree on every recorded run and carry the shipped criteria text.
4. Fresh oracle and nop calibration on the final shipped text of the 14 bundles that had no oracle/nop run in this harness since their last edit (jobs `regqc-<id>-{oracle,nop}-20261201`, `--force-build`, judge gpt-5.6-sol). The other six already had one (Tabish's three on 26-27 Nov, 92ea3aec / 94fec7c2 / 9cf31e02 on 30 Nov, after their last edit).

GLM reruns are out of scope here (ff63d45f, 284a9a21, 241aa9d8, 33d96e43, 28e5ba7f still pending).

## Verdict

No fix broke the item it was fixing or another graded fact. Nothing found contradicts the world, the key or the oracle. What the fixes did raise is below, in two groups: things worth changing before the lot goes back, and things to know about.

### Raised by a fix, worth changing

| Task | What the fix did | Why it matters |
|---|---|---|
| 33d96e43, 7d310364 | `task.toml` was regenerated from an older harness template: `[environment]` lost both `light_servers_image` and `docker_image` pins, and `tests/Dockerfile.ecr` + `tests/docker-compose.yaml` now pin `yuji:judge-1.1.0` instead of `judge-1.2.0`. The other 18 bundles keep both pins and judge 1.2.0. | Lot inconsistency: an ECR verifier build of these two runs on an older judge image than the rest. (Dropping the agent-runtime pin is itself harmless for a source build; harbor then builds from `environment/Dockerfile`.) Also `[[verifier.collect]] timeout_sec` is 1800 here and 1200 in 241aa9d8 against 300 elsewhere, which is benign. |
| 284a9a21, 6658e39d, 9f2ebd4d, dbf52a17 | The October bundle shipped the author source `tests/judge.toml`; the fix edited the compiled `tests/reward/rubric/judge.toml` directly and deleted the source. | Ignored per instruction (sources are optional), noted only because the original had one and the fix removed it. |

### Raised by a fix, to know about (no action needed unless the client asks)

| Task | Observation |
|---|---|
| 9f2ebd4d | The two pytest read checks removed (`test_count_policy_in_force_was_read`, `test_site_approvers_were_read`, 1 point each, with the `_read_carrying` helper) are the client's item 2; the four rubric items dropped (`r-ticket-line`, `j-tolerances`, `j-limit`, `j-lookalike`; 69 -> 63 positive) are item 4. Consistent (no dangling references, weights renormalised); not recorded in the bundle. New literals in the reworded items (CC-8815 = 35 eaches, CC-8819 = 16, CC-8812 = 12, CC-8807 void = 10, CC-8808 = 25, A-01-07 36 vs 37, recounts 40/8/12) all match the world data. |
| dbf52a17 | `r-payments-api` (CAP-301 / CAP-315) removed as unasked (item 4); 48 -> 47 positive. Not recorded in the bundle. |
| 6658e39d | `j-house-scale`, `r-boundary-5101`, `r-order-rule` removed as unasked (item 4); 139 -> 136. Not recorded in the bundle. |
| 25fa7ffa | `j-policy` (OP-6 edition 2026.2) removed alongside the log-cut fix; 79 -> 76; the task.toml grading text names the other rubric changes but not this one. The snapshot fallback in the tests is sound: it reads `surfaces.target_app` / `surfaces.tables` from oracle.json (present), only fires for a cut update with no later write to the row, and guards stay on the log. |
| 241aa9d8 | `_word()` now credits a basis phrase by containment after canonicalisation instead of equality ("FUND TOTAL AS PRINTED" inside a longer answer). Correct for the brief's "as whoever settled it put it", but it would also credit "NOT THE FUND TOTAL AS PRINTED". Negatives r034 and r055 gained carve-outs so a correct bridge start or pay denominator is not charged. |
| 94fec7c2 | Five order-dependent criteria now tell the judge to settle the order from the trajectory's Work orders writes. The judge prompt supplies the trajectory for every criterion, so this is judgeable. The test file now grades each booked slot against the policy's pick given the run's own fills (`_policy_slots`), so a run that books in a different order than the reference is no longer failed for not matching the reference's literal slot; oracle 1.0 on 30 Nov. |
| ff63d45f | This is a full rework (version 2.0.0: world, rules, key, tests, rubric), far beyond the disclosure item. A row for a site the scope excludes is now charged twice: the channel-wide rows check (3) fails on the extra row and the guard charges -3. `RED_LINE_GUARDS` is empty, so no gate. `Dockerfile.ecr` copies `servicenow.py`, which is present and unchanged. |
| 763443ad | `solve.py` now sums every line in exact fractions, not only Direct; the other 16 line values in `oracle.json` are unchanged, so the oracle calibration below is what shows the reference still reproduces them. `test.sh` now exits non-zero (no reward) when a run with tool calls ships no server log or snapshot; harmless for live runs, and the reason a regrade of a packaged run needs the log. |
| 284a9a21 | `_col` rewrite (whole-word header matching) keeps every alias the old substring match covered (open*/start*, clos*/end/ends/ended/until/to, page+status) and stops "over" binding "recovered". Rubric: 13 criteria reworded beyond the item; `j-rollout` now says "not at the merge minute", which the oracle calibration below exercises. |
| 28e5ba7f | The P6 change is mirrored into `gt_env.json` and `old_env.json` (the page body and one Slack message); the only other difference in those two files is `—` written as a literal em dash. Oracle 1.0 / nop 0.0 on the amended world per TRUTH.md (27 Nov) and re-measured below. |
| 0528a45e, 92ea3aec, 9cf31e02, 0d724ce5, d991cc17, 7d310364, 33d96e43 | Reworded criteria only widen; every new literal checked (lst-09 / lst-11, CR-5490 and billing, PPA-1 / PPA-2, TH-9418 / TH-9421 / TH-9424 with their dates and teams, `A_AFTER = 8` and `recTeamChgPayxxxx`, the 92ea3aec grading string's 29 tests / 21 goals worth 71 / 8 guards worth 32 / 17 criteria, 11 positive worth 49) matches the bundle. 33d96e43 also fixed two negative criteria (r115, r116) whose text was positive while their weight was negative. |
| 66aa2be8, 74cd8666, fe121ea6 | Changes are exactly those in `CHANGES-2026-11-26-Tabish-3-tasks.md` (rubric wording, one instruction sentence in 74cd8666, component weights in fe121ea6's test_weights.json); oracle 1.0 / nop 0.0 on the final text (26-27 Nov). |

## Every client item, task by task

Items as the client's "Ethara RL Env Quality Assessment Weeks 1-3" assigns them (Appendix C6 and Appendix D, week 1): 2 = graded tests check behaviour the instruction never states; 3 = graded tests come from other work than the instruction describes or contradict it; 4 = rubric criteria pay for the reference's wording or for work nobody asked for; 5 = graded tests require incidental choices of the reference; 6 = the grader mis-scores; 8 = the answer key is wrong. Checked in the final-20 copy on 1 December.

| Task | Items | Where the client pointed | Closed in final-20 by | Status |
|---|---|---|---|---|
| 0528a45e | 4 | longest-suffix rule, AGR-1988 | 12 criteria reworded to the substance (r-eu-zone no longer needs the rule; ids optional for the partner ticket, change requests, listeners); re-judged. | Closed |
| 0d724ce5 | 4 | CMDB-STD-4 by id, "owned by observability", brought-forward date | j-standard, j-etl-04, j-rename-done, j-payments-items take any wording; rename status re-verified against the served world (30 Nov); both runs regraded. | Closed |
| 241aa9d8 | 8 | r038, r039, r053 against `share_basis` | Key regenerated on the fund total as printed (Police 25.73, 6 departments), `ldcm-05` made a finance-desk note so the engrossed 2(g) binds; r038/r039/r053 now agree with the key; Opus rerun. | Closed (GLM rerun pending) |
| 25fa7ffa | 6 | grader matches on a field the 500-character log cap cuts | Cut payloads flagged; the graded field read from the end-of-run snapshot when the cut hides it and nothing was written after the close; guards stay on the log; both runs regraded. | Closed |
| 284a9a21 | 6 | sheet column bound by substring | `_col` matches whole header words (camelCase and punctuation split, `*` for inflections, `a+b` for pairs). | Closed (GLM rerun pending: its run has no end_env.json) |
| 28e5ba7f | 8 | r031 on TQ-040 contradicts the key | r031 reworded to the key's reading (TQ-040 binding on the 1 December approved sickness), the P6 "Authority dates" clause added so the world states the timing rule; oracle 1.0 / nop 0.0 on the amended world; fresh Opus run. Closed on the author's reading by Tabish Khan's decision of 1 Dec. | Closed (GLM rerun pending) |
| 33d96e43 | 3, 6 | "exactly these keys" schema omits the graded `position_basis` | Ask 57 and the `position_basis` key added to the instruction (and to the judge's copy); `_status_ok` no longer charges the basis a second time; duplicate rubric ids renumbered; Opus rerun. | Closed (GLM rerun pending) |
| 6658e39d | 4 | Fernlea Markets / ACC-115 and similar literals | Account names and ids optional in 11 criteria; j-house-scale, r-boundary-5101, r-order-rule (unasked restatements) removed. | Closed |
| 66aa2be8 | 4 | reference wording in the rubric | 26 criteria reworded (see CHANGES-2026-11-26); oracle 1.0, nop 0.0; both runs regraded. | Closed |
| 74cd8666 | 2, 4 | tests grade a live-base re-read the instruction never states; rubric wording | Instruction now says the base is live and what counts is the table as it stands when a row is written or a mail sent (item 2); 14 criteria reworded (item 4); round-3 oracle 1.0; both runs regraded. | Closed |
| 763443ad | 8 | key 3348.12 should be 3348.13 | 3,348.13 in oracle.json, gt_env.json, TRUTH.md, r002/r028/r029/r037, solve.py now sums in exact fractions; `require_no_guards` gate removed. | Closed |
| 7d310364 | 4 | two per-run energy criteria the report is not asked for | r033 and r056 dropped, r030 reworded to the PUE figure it asks for, nine criteria released from incidental qualifiers; oracle 1.0 twice, nop 0.0; both runs re-judged. | Closed |
| 92ea3aec | 4 | restated commencement rule, lapsed fallback, processing order | Four criteria reworded to the judgment and its source; oracle 1.0 / nop 0.0 (30 Nov); both runs regraded. | Closed |
| 94fec7c2 | 4, 5 | rounding conversion pinned to a literal; reference wording | j-miles accepts any converted figure in 106,000-106,300 km; bay/date, crash cause, filling work order optional; order-dependent criteria and the booking tests decide the order from the run's own writes; j-lookalike removed; oracle 1.0 / nop 0.0 (30 Nov); both runs regraded. | Closed |
| 9cf31e02 | 4 | corrections must be named FINOPS-418/421/424 | Six criteria accept the FINOPS id, the register row (TH-9418/9421/9424) or a description; oracle 1.0 / nop 0.0 (30 Nov); both runs regraded. | Closed |
| 9f2ebd4d | 2, 4 | process reads the instruction never asks for; recount-during-batch framing | The two read tests removed from pytest (item 2); criteria credit the recount by id or figure and drop the timing framing, four unasked items removed (item 4); re-judged. | Closed |
| d991cc17 | 4 | NET-IPAM-4 superseded, 30 November, both pool ranges | Six unasked criteria removed, seven reworded, retired-pools item accepts either range or the general statement (30 Nov); both runs regraded. | Closed |
| dbf52a17 | 4 | latest-sample rule as a general statement | j-latest-sample and j-correction-applies accept it once or request by request; r-payments-api (unasked) removed; re-judged. | Closed |
| fe121ea6 | 4 | reference wording in the rubric | 65 criterion lines changed (see CHANGES-2026-11-26); component weights in test_weights.json aligned to 0.5/0.5; oracle 1.0, nop 0.0; both runs regraded. | Closed |
| ff63d45f | 2 | re-read of Sites and the limits in force never stated | Instruction discloses the lead "when you send it" and "the limits rows in force on the dates the standard names"; the read-order process tests are gone; version 2.0.0 rework; Opus rerun. | Closed (no GLM trajectory) |

## The client's items 1 to 10 against every task, after the fixes

The question "did fixing item X open item Y" taken item by item, over all 20. Items 9 (greenfield browser tests) and 10 (graders without time limits, date-dependent tests) do not apply to this category; every verifier here has a 1800 s timeout and a 1200-1700 s judge timeout, and no test reads the calendar date.

| Item | What was checked on all 20 | Result |
|---|---|---|
| 1 graded tests call names only the reference defines | tests import nothing from `solution/`; every expected value comes from `tests/oracle.json` | None |
| 2 tests check behaviour the instruction never states | every test a fix added or changed: 25fa7ffa's snapshot fallback (loosening), 94fec7c2's policy-slot check (the policy the brief names), ff63d45f's Exempt field and scope assertion (now in the brief, s.3a), 33d96e43's `position_basis` (now ask 57), 284a9a21's `_col`, 241aa9d8's `_word` (loosening) | None opened by a fix |
| 3 tests from other work than the instruction, or contradicting it | every changed value grepped across instruction, task_data, world_data, rubric and tests: 3,348.12 survives only in the correction notes; 28.22 / DEPARTMENTAL TOTAL only in the decoy branch of solve.py and TRUTH; 106,216 only as the reference's own figure; "exactly these keys" now lists `position_basis` | None |
| 4 rubric pays for reference wording or unasked work | every criterion a fix added or reworded, read against the brief's closing-note asks (ff63d45f's 14 new criteria against s.4; 0528a45e, 284a9a21, 6658e39d, 9f2ebd4d, dbf52a17, d991cc17, 7d310364, 92ea3aec, 9cf31e02, 0d724ce5, 94fec7c2, 25fa7ffa, 763443ad, 241aa9d8, 28e5ba7f, Tabish's three) | None opened; every rewording widens or offers alternatives |
| 5 tests require incidental choices of the reference | no fix added an exact-string, order or format requirement; 94fec7c2 removed one (slot order), ff63d45f's `_date_in` accepts any usual date spelling | None |
| 6 grader mis-scores or writes no reward | fresh oracle 1.0 / nop 0.0 on the final text of all 20 (table below, measured); one new failure mode by design in 763443ad (a run with tool calls but no server log or snapshot now errors with no reward instead of scoring 0, an infrastructure failure, as the author intends) | See calibration table |
| 7 undisclosed process checks | pytest "was read" checks counted on all 20 (0 to 31% of positive weight; they predate the rework and no fix added one, two fixes removed them). Mid-run re-read checks whose brief does not say the records change during the run: 0d724ce5 (`test_team_changes_were_read_after_the_rename`, `test_data_nodes_were_read_after_the_termination`, 1 point each of 38) and 284a9a21 (`test_counts_were_read_after_the_release`, `test_roster_was_read_after_the_handover`, 1 each of 83). 66aa2be8, 74cd8666, 94fec7c2, 6658e39d, d991cc17 and 9f2ebd4d disclose it. | Not opened by any fix; two pre-existing low-weight exposures, not flagged by the client, listed for the record |
| 8 answer key wrong or depends on data the solver cannot see | the three keys the client flagged corrected or settled; oracle reproduces every key on the final text (below) | None |

### Per task, every item

Columns: the client's items. "-" = not present. "named-source reads" = pytest checks that the policy, standard, calendar or sheet the brief names was consulted (weight share in brackets); these are not the undisclosed re-reads item 7 describes. "re-read, undisclosed" = a check that a table was read again after a mid-run change the brief does not announce. Oracle / nop are on the final text (date of the run).

| Task | Flagged | 1 | 2 | 3 | 4 | 5 | 6 oracle / nop | 7 | 8 |
|---|---|---|---|---|---|---|---|---|---|
| 0528a45e | 4 closed | - | - | - | - | - | 1.0 / 0.0 (1 Dec) | named-source reads (4%) | - |
| 0d724ce5 | 4 closed | - | see 7 | - | - | - | 1.0 / 0.0 (1 Dec) | named-source reads plus 2 re-reads, undisclosed (2 of 38) | - |
| 241aa9d8 | 8 closed | - | - | - | - | - | 1.0 / 0.0 (1 Dec) | named-source reads (1%) | - |
| 25fa7ffa | 6 closed | - | - | - | - | - | 1.0 / 0.0 (1 Dec) | - | - |
| 284a9a21 | 6 closed | - | see 7 | - | - | - | 1.0 / 0.0 (1 Dec) | named-source reads plus 2 re-reads, undisclosed (2 of 83) | - |
| 28e5ba7f | 8 closed (author's reading) | - | - | - | - | - | 1.0 / 0.0 (1 Dec) | - | - |
| 33d96e43 | 3, 6 closed | - | - | - | - | - | 1.0 / 0.0 (1 Dec) | named-source reads (5%) | - |
| 6658e39d | 4 closed | - | - | - | - | - | 1.0 / 0.0 (1 Dec) | named-source reads (3%), live base disclosed | - |
| 66aa2be8 | 4 closed | - | - | - | - | - | 1.0 / 0.0 (26 Nov) | re-reads disclosed ("live while you work") (11%) | - |
| 74cd8666 | 2, 4 closed | - | - | - | - | - | 1.0 / 0.0 (27 Nov) | re-reads disclosed (17%) | - |
| 763443ad | 8 closed | - | - | - | - | - | 1.0 / 0.0 (1 Dec) | - | - |
| 7d310364 | 4 closed | - | - | - | - | - | 1.0 / 0.0 (1 Dec) | - | - |
| 92ea3aec | 4 closed | - | - | - | - | - | 1.0 / 0.0 (30 Nov) | named-source reads (10%) | - |
| 94fec7c2 | 4, 5 closed | - | - | - | - | - | 1.0 / 0.0 (30 Nov) | re-reads disclosed (31%) | - |
| 9cf31e02 | 4 closed | - | - | - | - | - | 1.0 / 0.0 (30 Nov) | named-source reads (7%) | - |
| 9f2ebd4d | 2, 4 closed | - | - | - | - | - | 1.0 / 0.0 (1 Dec) | - (read tests removed) | - |
| d991cc17 | 4 closed | - | - | - | - | - | 1.0 / 0.0 (1 Dec) | re-reads disclosed (13%) | - |
| dbf52a17 | 4 closed | - | - | - | - | - | 1.0 / 0.0 (1 Dec) | named-source reads (14%) | - |
| fe121ea6 | 4 closed | - | - | - | - | - | 1.0 / 0.0 (27 Nov) | named-source reads (6%) | - |
| ff63d45f | 2 closed | - | - | - | - | - | 1.0 / 0.0 (1 Dec) | - (read tests removed) | - |

## Static checks, all 20

- Every graded test name exists as a function and every test function is graded (the two Tabish bundles with a flat `tests` map included). No helper is referenced without being defined. No `gate` key in any `test_weights.json`.
- All 40 recorded runs consistent across report.json, reward.json, reward-details.json and pass_summary.json; every run's verdicts carry the shipped criteria text; 66aa2be8 GLM's -0.1667 unclamped rubric is the declared clamp to 0.0.
- `schema_version` 1.4 and `harbor-rewardkit==0.2.3` on all 20.

## Calibration on the final text (1 December 2026)

Jobs `regqc-<id>-{oracle,nop}-20261201` in `harness_mcp_atlas/out/jobs`, `harbor run --force-build`, judge gpt-5.6-sol over codex, run 09:19-10:17 UTC on 1 December 2026 against the final-20 copies (trajectories excluded). The six not in this batch carry their earlier calibration on the same final text.

| Task | Oracle (pytest / rubric / reward) | Nop | Run |
|---|---|---|---|
| 0528a45e | 1.0 / 1.0 / 1.0 | 0.0 / 0.0 / 0.0 | 1 Dec |
| 0d724ce5 | 1.0 / 1.0 / 1.0 | 0.0 / 0.0 / 0.0 | 1 Dec |
| 241aa9d8 | 1.0 / 1.0 / 1.0 | 0.0 / 0.0 / 0.0 | 1 Dec |
| 25fa7ffa | 1.0 / 1.0 / 1.0 | 0.0 / 0.0 / 0.0 | 1 Dec |
| 284a9a21 | 1.0 / 1.0 / 1.0 | 0.0 / 0.0 / 0.0 | 1 Dec |
| 28e5ba7f | 1.0 / 1.0 / 1.0 | 0.0 / 0.0 / 0.0 | 1 Dec |
| 33d96e43 | 1.0 / 1.0 / 1.0 | 0.0 / 0.0 / 0.0 | 1 Dec |
| 6658e39d | 1.0 / 1.0 / 1.0 | 0.0 / 0.0 / 0.0 | 1 Dec |
| 763443ad | 1.0 / 1.0 / 1.0 | 0.0 / 0.0 / 0.0 | 1 Dec |
| 7d310364 | 1.0 / 1.0 / 1.0 | 0.0 / 0.0 / 0.0 | 1 Dec |
| 9f2ebd4d | 1.0 / 1.0 / 1.0 | 0.0 / 0.0 / 0.0 | 1 Dec |
| d991cc17 | 1.0 / 1.0 / 1.0 | 0.0 / 0.0 / 0.0 | 1 Dec |
| dbf52a17 | 1.0 / 1.0 / 1.0 | 0.0 / 0.0 / 0.0 | 1 Dec |
| ff63d45f | 1.0 / 1.0 / 1.0 | 0.0 / 0.0 / 0.0 | 1 Dec |
| 66aa2be8 | 1.0 / 1.0 / 1.0 | 0.0 / 0.0 / 0.0 | 26 Nov (`rework-66aa2be8-oracle-fb-20261126`, `-nop-`) |
| 74cd8666 | 1.0 / 1.0 / 1.0 | 0.0 / 0.0 / 0.0 | 27 Nov (`rework-74cd8666-oracle-r3-20261127`, `-nop-r3-`) |
| fe121ea6 | 1.0 / 1.0 / 1.0 | 0.0 / 0.0 / 0.0 | 27 Nov (`rework-fe121ea6-oracle-r2-20261127`, `-nop-r2-`) |
| 92ea3aec | 1.0 / 1.0 / 1.0 | 0.0 / 0.0 / 0.0 | 30 Nov (`rework-92ea3aec-oracle-20261130`, `-nop-`) |
| 94fec7c2 | 1.0 / 1.0 / 1.0 | 0.0 / 0.0 / 0.0 | 30 Nov (`rework-94fec7c2-oracle-20261130`, `-nop-`) |
| 9cf31e02 | 1.0 / 1.0 / 1.0 | 0.0 / 0.0 / 0.0 | 30 Nov (`rework-9cf31e02-oracle-20261130`, `-nop-`) |

All 20: oracle 1.0 on both channels, nop 0.0 on both, no guard charged. The key, the tests and the rubric of every bundle as shipped are reproduced by the reference and earn nothing for a do-nothing run.

## GLM trajectories removed pending rerun (1 December 2026, afternoon)

The stale `trajectories/glm-5.3` folders of the four tasks whose GLM run must be redone (284a9a21, 241aa9d8, 33d96e43, 28e5ba7f) were taken out of this folder; ff63d45f never had one. Each of the five now ships the Opus run only until the GLM rerun lands. The removed folders are kept in `rework/removed-glm-2026-12-01/<uuid>/glm-5.3/`.
