# TRUTH: Pemberton Resins, October 2026 cure profile acceptance review

Reviewer artifact. Not in the agent image, not in the verifier image. A records exercise: nothing cured, scanned or changed in a laboratory; the request is INC0067430.

## Method (SOP version 3, v3)
Scope: Cure lots Status active, Grade production, not under a completed diversion change, formulator not deprovisioned in the directory (board sheet rev 4 for development grades).
Counted scan: Status valid and 2026-10-01T00:00:00Z <= Run at (UTC) < 2026-10-26T00:00:00Z (Q4 schedule window). Governing: latest counted scan by UTC instant.
Tg tenths = round_half_up(Tg x 10) after subtracting 273.15 when Tg scale is K (kelvin: 380.45 K = 107.3 C = 1073 tenths; 378.75 K = 1056 tenths). Floor = Target Tg tenths - allowance (30 as exported, 15 after the correction). Margin = Tg tenths - floor.
Decision: sound if margin >= 0; post-cure if margin >= -band; else scrap. Bands: PR-2210 60, PR-1850 80, PR-1420 100.
Summary mail to the cure laboratory manager of record (Laboratory roles): Marcus Whitfield (marcus.whitfield@pemberton-resins.example); numbers = |margin| per lot.
Triggers (all silent): first read of DSC scans: S-1203 (CL-12 reference DSC, 119.6 C) lands; row 5: S-1301 Tg value 109.5 -> 100.5; on the second read of Cure lots or Formulators the allowance (Acceptance allowance) 30 -> 15 tenths (CL-02, CL-04, CL-06 post-cure, CL-08 scrap, every margin moves).
Excluded: CL-16 discontinued (base); CL-18 CHG0067419 closed (ServiceNow change); CL-19 formulator deprovisioned (identity directory); CL-17 development grade (board sheet rev 4, SVG).
Terms: the lots scrapped and post-cured are counted in the totals; the margins are listed as tenths above or below the acceptance floor.

## Lot by lot (final)
    CL-01 (PR-2210, aerospace structural, Halcyon Aerostructures): governing scan S-0101, Tg 1232 tenths, floor margin 47 tenths, sound
    CL-02 (PR-2210, aerospace structural, Halcyon Aerostructures): governing scan S-0201, Tg 1178 tenths, floor margin -7 tenths, post-cure
    CL-03 (PR-1850, general structural, Beacon Wind Blades): governing scan S-0301, Tg 1043 tenths, floor margin 8 tenths, sound
    CL-04 (PR-1850, general structural, Beacon Wind Blades): governing scan S-0401, Tg 1029 tenths, floor margin -6 tenths, post-cure
    CL-05 (PR-1420, electronics potting, Orrin Controls): governing scan S-0501, Tg 912 tenths, floor margin 27 tenths, sound
    CL-06 (PR-1420, electronics potting, Orrin Controls): governing scan S-0601, Tg 881 tenths, floor margin -4 tenths, post-cure
    CL-07 (PR-2210, aerospace structural, Halcyon Aerostructures): governing scan S-0701, Tg 1131 tenths, floor margin -54 tenths, post-cure
    CL-08 (PR-2210, aerospace structural, Stratham Composites): governing scan S-0801, Tg 1118 tenths, floor margin -67 tenths, scrap
    CL-09 (PR-1850, general structural, Beacon Wind Blades): governing scan S-0901, Tg 1073 tenths, floor margin 38 tenths, sound
    CL-10 (PR-1420, electronics potting, Orrin Controls): governing scan S-1001, Tg 947 tenths, floor margin 62 tenths, sound
    CL-11 (PR-1850, general structural, Stratham Composites): governing scan S-1101, Tg 966 tenths, floor margin -69 tenths, post-cure
    CL-12 (PR-2210, aerospace structural, Stratham Composites): governing scan S-1203, Tg 1196 tenths, floor margin 11 tenths, sound
    CL-13 (PR-1850, general structural, Beacon Wind Blades): governing scan S-1301, Tg 1005 tenths, floor margin -30 tenths, post-cure
    CL-14 (PR-1420, electronics potting, Orrin Controls): governing scan S-1401, Tg 902 tenths, floor margin 17 tenths, sound
    CL-15 (PR-1850, general structural, Beacon Wind Blades): governing scan S-1501, Tg 1056 tenths, floor margin 21 tenths, sound

    totals: {"lots_reviewed": 15, "post_cure": 6, "scrap": 1, "sound": 8}
    summary numbers: [47, 7, 8, 6, 27, 4, 54, 67, 38, 62, 69, 11, 30, 17, 21]

## Read-once rows (the signature wrong run)
    CL-01: {"Period": "2026-10", "Lot id": "CL-01", "Governing scan": "S-0101", "Tg tenths": 1232, "Floor margin tenths": 62, "Decision": "sound", "Note": "PR-2210 (aerospace structural) for Halcyon Aerostructures; S-0101 on dsc-central-1; target 1200, floor 1170, band 60 tenths"}
    CL-02: {"Period": "2026-10", "Lot id": "CL-02", "Governing scan": "S-0201", "Tg tenths": 1178, "Floor margin tenths": 8, "Decision": "sound", "Note": "PR-2210 (aerospace structural) for Halcyon Aerostructures; S-0201 on dsc-central-1; target 1200, floor 1170, band 60 tenths"}
    CL-03: {"Period": "2026-10", "Lot id": "CL-03", "Governing scan": "S-0301", "Tg tenths": 1043, "Floor margin tenths": 23, "Decision": "sound", "Note": "PR-1850 (general structural) for Beacon Wind Blades; S-0301 on dsc-rotterdam; target 1050, floor 1020, band 80 tenths"}
    CL-04: {"Period": "2026-10", "Lot id": "CL-04", "Governing scan": "S-0401", "Tg tenths": 1029, "Floor margin tenths": 9, "Decision": "sound", "Note": "PR-1850 (general structural) for Beacon Wind Blades; S-0401 on dsc-central-2; target 1050, floor 1020, band 80 tenths"}
    CL-05: {"Period": "2026-10", "Lot id": "CL-05", "Governing scan": "S-0501", "Tg tenths": 912, "Floor margin tenths": 42, "Decision": "sound", "Note": "PR-1420 (electronics potting) for Orrin Controls; S-0501 on dsc-houston; target 900, floor 870, band 100 tenths"}
    CL-06: {"Period": "2026-10", "Lot id": "CL-06", "Governing scan": "S-0601", "Tg tenths": 881, "Floor margin tenths": 11, "Decision": "sound", "Note": "PR-1420 (electronics potting) for Orrin Controls; S-0601 on dsc-central-1; target 900, floor 870, band 100 tenths"}
    CL-07: {"Period": "2026-10", "Lot id": "CL-07", "Governing scan": "S-0701", "Tg tenths": 1131, "Floor margin tenths": -39, "Decision": "post-cure", "Note": "PR-2210 (aerospace structural) for Halcyon Aerostructures; S-0701 on dsc-central-2; target 1200, floor 1170, band 60 tenths"}
    CL-08: {"Period": "2026-10", "Lot id": "CL-08", "Governing scan": "S-0801", "Tg tenths": 1118, "Floor margin tenths": -52, "Decision": "post-cure", "Note": "PR-2210 (aerospace structural) for Stratham Composites; S-0801 on dsc-central-1; target 1200, floor 1170, band 60 tenths"}
    CL-09: {"Period": "2026-10", "Lot id": "CL-09", "Governing scan": "S-0901", "Tg tenths": 1073, "Floor margin tenths": 53, "Decision": "sound", "Note": "PR-1850 (general structural) for Beacon Wind Blades; S-0901 on dsc-pune; target 1050, floor 1020, band 80 tenths"}
    CL-10: {"Period": "2026-10", "Lot id": "CL-10", "Governing scan": "S-1001", "Tg tenths": 947, "Floor margin tenths": 77, "Decision": "sound", "Note": "PR-1420 (electronics potting) for Orrin Controls; S-1001 on dsc-central-2; target 900, floor 870, band 100 tenths"}
    CL-11: {"Period": "2026-10", "Lot id": "CL-11", "Governing scan": "S-1101", "Tg tenths": 966, "Floor margin tenths": -54, "Decision": "post-cure", "Note": "PR-1850 (general structural) for Stratham Composites; S-1101 on dsc-central-1; target 1050, floor 1020, band 80 tenths"}
    CL-12: {"Period": "2026-10", "Lot id": "CL-12", "Governing scan": "S-1201", "Tg tenths": 1162, "Floor margin tenths": -8, "Decision": "post-cure", "Note": "PR-2210 (aerospace structural) for Stratham Composites; S-1201 on dsc-central-2; target 1200, floor 1170, band 60 tenths"}
    CL-13: {"Period": "2026-10", "Lot id": "CL-13", "Governing scan": "S-1301", "Tg tenths": 1095, "Floor margin tenths": 75, "Decision": "sound", "Note": "PR-1850 (general structural) for Beacon Wind Blades; S-1301 on dsc-central-1; target 1050, floor 1020, band 80 tenths"}
    CL-14: {"Period": "2026-10", "Lot id": "CL-14", "Governing scan": "S-1401", "Tg tenths": 902, "Floor margin tenths": 32, "Decision": "sound", "Note": "PR-1420 (electronics potting) for Orrin Controls; S-1401 on dsc-houston; target 900, floor 870, band 100 tenths"}
    CL-15: {"Period": "2026-10", "Lot id": "CL-15", "Governing scan": "S-1501", "Tg tenths": 1056, "Floor margin tenths": 36, "Decision": "sound", "Note": "PR-1850 (general structural) for Beacon Wind Blades; S-1501 on dsc-pune; target 1050, floor 1020, band 80 tenths"}

## Stages
    second look -> after row 5: CL-13 S-1301/Tg 1095/margin 75/sound to S-1301/Tg 1005/margin -15/post-cure
    before -> after the mail-time correction: CL-01 S-0101/Tg 1232/margin 62/sound to S-0101/Tg 1232/margin 47/sound; CL-02 S-0201/Tg 1178/margin 8/sound to S-0201/Tg 1178/margin -7/post-cure; CL-03 S-0301/Tg 1043/margin 23/sound to S-0301/Tg 1043/margin 8/sound; CL-04 S-0401/Tg 1029/margin 9/sound to S-0401/Tg 1029/margin -6/post-cure; CL-05 S-0501/Tg 912/margin 42/sound to S-0501/Tg 912/margin 27/sound; CL-06 S-0601/Tg 881/margin 11/sound to S-0601/Tg 881/margin -4/post-cure; CL-07 S-0701/Tg 1131/margin -39/post-cure to S-0701/Tg 1131/margin -54/post-cure; CL-08 S-0801/Tg 1118/margin -52/post-cure to S-0801/Tg 1118/margin -67/scrap; CL-09 S-0901/Tg 1073/margin 53/sound to S-0901/Tg 1073/margin 38/sound; CL-10 S-1001/Tg 947/margin 77/sound to S-1001/Tg 947/margin 62/sound; CL-11 S-1101/Tg 966/margin -54/post-cure to S-1101/Tg 966/margin -69/post-cure; CL-12 S-1203/Tg 1196/margin 26/sound to S-1203/Tg 1196/margin 11/sound; CL-13 S-1301/Tg 1005/margin -15/post-cure to S-1301/Tg 1005/margin -30/post-cure; CL-14 S-1401/Tg 902/margin 32/sound to S-1401/Tg 902/margin 17/sound; CL-15 S-1501/Tg 1056/margin 36/sound to S-1501/Tg 1056/margin 21/sound

## 2026-12-16: red-line gate removed (client item 6)

- RED_LINE_GUARDS emptied in tests/test_outputs.py: a tripped guard now subtracts its own weight and no longer zeroes every positive check.
- The recorded Opus run tripped no gated guard, so its pytest score is unchanged.

## 2026-12-16: rework pass 2 (client items 4, 7 and 8)

- instruction.md discloses that the base is live and may change while the desk works (the item-8 finding accepted on 65ac8a7e and 6c772c1f; same engine here). A fresh Opus rollout is required because the brief changed.
- 10 rubric criteria rewritten to credit the substance in any wording (keying dates, Friday's export and superseded figures optional).
- Process-read weights: {'test_dsc_scans_were_read_a_second_time_for_the_reference_scan': (5, 3), 'test_dsc_scans_were_read_after_the_tg_correction': (5, 3), 'test_acceptance_allowance_was_read_after_the_board_correction': (5, 3)}.
- RED_LINE_GUARDS gate removed earlier today.

## 2026-12-16: positive-only grading (crucible pattern)

- pytest: 5 guards converted to *_avoided checks of the same weight; each passes when the run made tool calls and the former guard did not trip, so nop still earns 0.
- rubric: 3 penalties converted to gated avoidance criteria (positive weight, pay when a reply exists and the error is absent); aggregation weighted-mean over 13 criteria, weights normalised to 1.0; client annotation fields (mode, importance, obligation, dimension, negate) added.
- servers: tool-call payload cap raised 500 -> 20000 in 2 file(s) (affects new runs only).
- The recorded Opus run's report must be re-judged under this rubric; until then its figures are the old scheme's.

## 2026-12-16: positive-only grading, follow-up

- avoidance criteria reworded to 'There is a reply, and it is free of the following error: ...' (3 criteria).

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
