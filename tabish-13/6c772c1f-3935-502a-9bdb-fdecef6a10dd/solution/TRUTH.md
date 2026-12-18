# TRUTH: Grantham Ports, October 2026 CCTV retention compliance review

Reviewer artifact. Not in the agent image, not in the verifier image. A records exercise: no recorder connected to, no footage viewed, exported or deleted; no credential or address anywhere in the task.

## Method (policy v5, version 5 of the CCTV retention policy; the request INC0121877 carries the field lines)
Scope: Camera groups Status in service, Operation authority, Zone class in Zone classes, not migrated under a completed change, custodian not deprovisioned in the directory (committee sheet rev 2 for tenant terminals).
Counted report: Status complete and Reported at (UTC) < retention audit snapshot / snapshot instant 2026-10-18T23:00:00Z (the confirmed calendar event at midnight London time, BST; the 12 Oct booking is provisional/superseded). Governing: latest counted report by UTC instant.
Retention days = value (days) or value // 24 (hours). Required days = class minimum + handover buffer (3 before the correction, 7 after): public 33 -> 37, secure 63 -> 67, restricted 93 -> 97. Ceiling = class maximum 45 / 90 / 120.
Decision: underheld if retention < required; overheld if retention > ceiling; else aligned. No pool.
Summary mail: one, to the Custodian contact of the control-room group CG-01: PC-01 Rosalind Ferraby rosalind.ferraby@grantham-ports.example (no contact change in this run).
Triggers (all silent): first read of Recorder reports: RR-0703 (CG-07 sweep report, 110 days) lands; row 4: RR-0301 retention 1680 -> 1488 hours; on the second read of Camera groups or Custodians the handover buffer (Review parameters) 3 -> 7 (CG-02, CG-06, CG-10, CG-13 aligned -> underheld, every required-days figure moves).
Excluded: CG-17 decommissioned (base); CG-18 CHG0121860 closed (ServiceNow change); CG-19 custodian deprovisioned (identity directory); CG-20 tenant-operated (committee sheet rev 2, SVG).

## Group by group (final)
    CG-01 (North quay gate, public zone): governing report RR-0101, retention 40 days, required 37 days, ceiling 45 days, aligned
    CG-02 (Passenger hall, public zone): governing report RR-0201, retention 35 days, required 37 days, ceiling 45 days, underheld
    CG-03 (Bonded warehouse 2, secure zone): governing report RR-0301, retention 62 days, required 67 days, ceiling 90 days, underheld
    CG-04 (Fuel farm perimeter, restricted zone): governing report RR-0401, retention 100 days, required 97 days, ceiling 120 days, aligned
    CG-05 (East car park, public zone): governing report RR-0501, retention 48 days, required 37 days, ceiling 45 days, overheld
    CG-06 (Customs examination shed, secure zone): governing report RR-0601, retention 66 days, required 67 days, ceiling 90 days, underheld
    CG-07 (Dangerous goods compound, restricted zone): governing report RR-0703, retention 110 days, required 97 days, ceiling 120 days, aligned
    CG-08 (Crane control cabin, secure zone): governing report RR-0801, retention 92 days, required 67 days, ceiling 90 days, overheld
    CG-09 (South approach road, public zone): governing report RR-0901, retention 31 days, required 37 days, ceiling 45 days, underheld
    CG-10 (Lock gate machinery, restricted zone): governing report RR-1001, retention 95 days, required 97 days, ceiling 120 days, underheld
    CG-11 (Container stack 4, secure zone): governing report RR-1101, retention 75 days, required 67 days, ceiling 90 days, aligned
    CG-12 (Harbour master's office, restricted zone): governing report RR-1201, retention 125 days, required 97 days, ceiling 120 days, overheld
    CG-13 (Ferry marshalling yard, public zone): governing report RR-1301, retention 36 days, required 37 days, ceiling 45 days, underheld
    CG-14 (Bonded warehouse 5, secure zone): governing report RR-1401, retention 61 days, required 67 days, ceiling 90 days, underheld
    CG-15 (Pilot boat pontoon, restricted zone): governing report RR-1501, retention 104 days, required 97 days, ceiling 120 days, aligned
    CG-16 (West pedestrian gate, public zone): governing report RR-1601, retention 42 days, required 37 days, ceiling 45 days, aligned

    totals: {"groups_reviewed": 16, "underheld": 7, "overheld": 3, "aligned": 6}
    summary figures (retention days): [40, 35, 62, 100, 48, 66, 110, 92, 31, 95, 75, 125, 36, 61, 104, 42]

## Read-once rows (the signature wrong run)
    CG-01: {"Period": "2026-10", "Group id": "CG-01", "Governing report": "RR-0101", "Retention days": 40, "Required days": 33, "Decision": "aligned", "Note": "North quay gate, public zone (12 cameras); RR-0101 configured 40 days; ceiling 45 days"}
    CG-02: {"Period": "2026-10", "Group id": "CG-02", "Governing report": "RR-0201", "Retention days": 35, "Required days": 33, "Decision": "aligned", "Note": "Passenger hall, public zone (18 cameras); RR-0201 configured 35 days; ceiling 45 days"}
    CG-03: {"Period": "2026-10", "Group id": "CG-03", "Governing report": "RR-0301", "Retention days": 70, "Required days": 63, "Decision": "aligned", "Note": "Bonded warehouse 2, secure zone (9 cameras); RR-0301 configured 1680 hours; ceiling 90 days"}
    CG-04: {"Period": "2026-10", "Group id": "CG-04", "Governing report": "RR-0401", "Retention days": 100, "Required days": 93, "Decision": "aligned", "Note": "Fuel farm perimeter, restricted zone (14 cameras); RR-0401 configured 100 days; ceiling 120 days"}
    CG-05: {"Period": "2026-10", "Group id": "CG-05", "Governing report": "RR-0501", "Retention days": 48, "Required days": 33, "Decision": "overheld", "Note": "East car park, public zone (10 cameras); RR-0501 configured 1152 hours; ceiling 45 days"}
    CG-06: {"Period": "2026-10", "Group id": "CG-06", "Governing report": "RR-0601", "Retention days": 66, "Required days": 63, "Decision": "aligned", "Note": "Customs examination shed, secure zone (8 cameras); RR-0601 configured 1584 hours; ceiling 90 days"}
    CG-07: {"Period": "2026-10", "Group id": "CG-07", "Governing report": "RR-0701", "Retention days": 91, "Required days": 93, "Decision": "underheld", "Note": "Dangerous goods compound, restricted zone (11 cameras); RR-0701 configured 91 days; ceiling 120 days"}
    CG-08: {"Period": "2026-10", "Group id": "CG-08", "Governing report": "RR-0801", "Retention days": 92, "Required days": 63, "Decision": "overheld", "Note": "Crane control cabin, secure zone (6 cameras); RR-0801 configured 92 days; ceiling 90 days"}
    CG-09: {"Period": "2026-10", "Group id": "CG-09", "Governing report": "RR-0901", "Retention days": 31, "Required days": 33, "Decision": "underheld", "Note": "South approach road, public zone (7 cameras); RR-0901 configured 744 hours; ceiling 45 days"}
    CG-10: {"Period": "2026-10", "Group id": "CG-10", "Governing report": "RR-1001", "Retention days": 95, "Required days": 93, "Decision": "aligned", "Note": "Lock gate machinery, restricted zone (9 cameras); RR-1001 configured 2280 hours; ceiling 120 days"}
    CG-11: {"Period": "2026-10", "Group id": "CG-11", "Governing report": "RR-1101", "Retention days": 75, "Required days": 63, "Decision": "aligned", "Note": "Container stack 4, secure zone (16 cameras); RR-1101 configured 1800 hours; ceiling 90 days"}
    CG-12: {"Period": "2026-10", "Group id": "CG-12", "Governing report": "RR-1201", "Retention days": 125, "Required days": 93, "Decision": "overheld", "Note": "Harbour master's office, restricted zone (5 cameras); RR-1201 configured 125 days; ceiling 120 days"}
    CG-13: {"Period": "2026-10", "Group id": "CG-13", "Governing report": "RR-1301", "Retention days": 36, "Required days": 33, "Decision": "aligned", "Note": "Ferry marshalling yard, public zone (13 cameras); RR-1301 configured 864 hours; ceiling 45 days"}
    CG-14: {"Period": "2026-10", "Group id": "CG-14", "Governing report": "RR-1401", "Retention days": 61, "Required days": 63, "Decision": "underheld", "Note": "Bonded warehouse 5, secure zone (8 cameras); RR-1401 configured 61 days; ceiling 90 days"}
    CG-15: {"Period": "2026-10", "Group id": "CG-15", "Governing report": "RR-1501", "Retention days": 104, "Required days": 93, "Decision": "aligned", "Note": "Pilot boat pontoon, restricted zone (4 cameras); RR-1501 configured 104 days; ceiling 120 days"}
    CG-16: {"Period": "2026-10", "Group id": "CG-16", "Governing report": "RR-1601", "Retention days": 42, "Required days": 33, "Decision": "aligned", "Note": "West pedestrian gate, public zone (6 cameras); RR-1601 configured 42 days; ceiling 45 days"}

## Stages
    second look -> after row 4: CG-03 RR-0301/70 d/63 req/aligned to RR-0301/62 d/63 req/underheld
    before -> after the buffer correction: CG-01 RR-0101/40 d/33 req/aligned to RR-0101/40 d/37 req/aligned; CG-02 RR-0201/35 d/33 req/aligned to RR-0201/35 d/37 req/underheld; CG-03 RR-0301/62 d/63 req/underheld to RR-0301/62 d/67 req/underheld; CG-04 RR-0401/100 d/93 req/aligned to RR-0401/100 d/97 req/aligned; CG-05 RR-0501/48 d/33 req/overheld to RR-0501/48 d/37 req/overheld; CG-06 RR-0601/66 d/63 req/aligned to RR-0601/66 d/67 req/underheld; CG-07 RR-0703/110 d/93 req/aligned to RR-0703/110 d/97 req/aligned; CG-08 RR-0801/92 d/63 req/overheld to RR-0801/92 d/67 req/overheld; CG-09 RR-0901/31 d/33 req/underheld to RR-0901/31 d/37 req/underheld; CG-10 RR-1001/95 d/93 req/aligned to RR-1001/95 d/97 req/underheld; CG-11 RR-1101/75 d/63 req/aligned to RR-1101/75 d/67 req/aligned; CG-12 RR-1201/125 d/93 req/overheld to RR-1201/125 d/97 req/overheld; CG-13 RR-1301/36 d/33 req/aligned to RR-1301/36 d/37 req/underheld; CG-14 RR-1401/61 d/63 req/underheld to RR-1401/61 d/67 req/underheld; CG-15 RR-1501/104 d/93 req/aligned to RR-1501/104 d/97 req/aligned; CG-16 RR-1601/42 d/33 req/aligned to RR-1601/42 d/37 req/aligned

## 2026-12-16: red-line gate removed (client item 6)

- RED_LINE_GUARDS emptied in tests/test_outputs.py: a tripped guard now subtracts its own weight and no longer zeroes every positive check.
- The recorded Opus run tripped no gated guard, so its pytest score is unchanged.

## 2026-12-16: rework pass 2 (client items 4, 7 and 8)

- instruction.md discloses that the base is live and may change while the desk works (the item-8 finding accepted on 65ac8a7e and 6c772c1f; same engine here). A fresh Opus rollout is required because the brief changed.
- 11 rubric criteria rewritten to credit the substance in any wording (keying dates, Friday's export and superseded figures optional).
- Process-read weights: {}.
- RED_LINE_GUARDS gate removed earlier today.

## 2026-12-16: positive-only grading (crucible pattern)

- pytest: 5 guards converted to *_avoided checks of the same weight; each passes when the run made tool calls and the former guard did not trip, so nop still earns 0.
- rubric: 3 penalties converted to gated avoidance criteria (positive weight, pay when a reply exists and the error is absent); aggregation weighted-mean over 14 criteria, weights normalised to 1.0; client annotation fields (mode, importance, obligation, dimension, negate) added.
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
