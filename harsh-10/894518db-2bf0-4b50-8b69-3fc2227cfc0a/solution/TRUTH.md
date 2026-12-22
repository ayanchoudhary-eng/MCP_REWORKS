# TRUTH: Stanwick Airfield, October 2026 network segmentation rule review

Reviewer artifact. Not in the agent image, not in the verifier image. A records exercise: no rule, firewall or device changed, no address, rule text or credential anywhere in the task.

## Method (standard v3)
Scope: Zones Status active, Management in-house, not under a completed re-homing change, custodian not deprovisioned in the directory (board sheet rev 4 for tenant zones); Z-00 is the estate row (owner of record only, no rules, no row).
Counted capture: Status complete and 2026-10-01T00:00Z <= Captured at (UTC) < 2026-10-25T00:00Z. Governing: latest counted capture by UTC instant.
Drift pct = round_half_up((Rule count - Baseline rules) / Baseline rules x 100). Tolerance by class: critical 0.10 -> 10 / operational 0.15 -> 15 (0.10 -> 10 after the correction) / business 20. Open rules max 0 / 2 / 4.
Decision: lockdown if open rules > max; else prune if drift > tolerance; else aligned.
Pool 840 hours shared over the zones reviewed in proportion to Rule count x factor (aligned 1 / prune 2 / lockdown 3), class caps 90 / 106 / 150, surplus redistributed, largest remainder.
Summary mail to the estate owner of record (Zones row Z-00): O-01 Rhona Galbraith before the row-8 change, O-14 Saoirse Quinlan after it.
Triggers (all silent): first read of Rule captures: RC-0703 (Z-07 legacy cluster, 214 rules, 1 open) lands; row 4: RC-0301 Rule count 128 -> 138; row 8: owners (Zones) Z-00 -> O-14, Z-05 -> O-15;
on the second read of Zones or Zone owners the operational Tolerance (Segmentation baselines) 0.15 -> 0.10 (Z-06, Z-09, Z-12 prune, every share moves).
Excluded: Z-00 estate row (base); Z-13 decommissioned (base); Z-14 CHG0077412 closed (ServiceNow change); Z-15 custodian deprovisioned (identity directory); Z-16 tenant-managed (board sheet rev 4, SVG).
Claim terms: standard version 3; window end 2026-10-25T00:00:00Z; estate owner Saoirse Quinlan; request INC0077460 resolved with the field lines.

## Zone by zone (final)
    Z-01 (Airside operations core, critical class): governing capture RC-0101, 128 rules, drift 7 percent, 0 open rules, aligned, 30 hours
    Z-02 (Air traffic data links, critical class): governing capture RC-0201, 134 rules, drift 12 percent, 0 open rules, prune, 63 hours
    Z-03 (Baggage handling control, critical class): governing capture RC-0301, 138 rules, drift 15 percent, 0 open rules, prune, 65 hours
    Z-04 (Fuel farm telemetry, critical class): governing capture RC-0401, 126 rules, drift 5 percent, 1 open rule, lockdown, 89 hours
    Z-05 (Terminal retail, business class): governing capture RC-0501, 171 rules, drift 14 percent, 3 open rules, aligned, 41 hours
    Z-06 (Landside car parks and ANPR, operational class): governing capture RC-0601, 222 rules, drift 11 percent, 2 open rules, prune, 105 hours
    Z-07 (Security screening systems, operational class): governing capture RC-0703, 214 rules, drift 7 percent, 1 open rule, aligned, 51 hours
    Z-08 (Corporate administration, business class): governing capture RC-0801, 160 rules, drift 7 percent, 5 open rules, lockdown, 113 hours
    Z-09 (Ground handling partner link, operational class): governing capture RC-0900, 230 rules, drift 15 percent, 2 open rules, prune, 106 hours
    Z-10 (CCTV and access control, critical class): governing capture RC-1001, 132 rules, drift 10 percent, 0 open rules, aligned, 31 hours
    Z-11 (Guest wireless, business class): governing capture RC-1101, 176 rules, drift 17 percent, 4 open rules, aligned, 42 hours
    Z-12 (Fire and rescue dispatch, operational class): governing capture RC-1201, 221 rules, drift 11 percent, 2 open rules, prune, 104 hours

    totals: {"zones_reviewed": 12, "prune": 5, "lockdown": 2, "aligned": 5, "total_review_hours": 840}
    capped: ['Z-09'] (before the tolerance correction: ['Z-04']); late trigger flips: ['Z-06', 'Z-09', 'Z-12']

## Read-once rows (the signature wrong run)
    Z-01: {"Period": "2026-10", "Zone id": "Z-01", "Governing capture": "RC-0101", "Rule count": 128, "Drift pct": 7, "Open rules": 0, "Decision": "aligned", "Review hours": 38, "Note": "Airside operations core, critical class; RC-0101 with 128 rules against a baseline of 120; tolerance 1E+1 percent, open rules allowed 0"}
    Z-02: {"Period": "2026-10", "Zone id": "Z-02", "Governing capture": "RC-0201", "Rule count": 134, "Drift pct": 12, "Open rules": 0, "Decision": "prune", "Review hours": 80, "Note": "Air traffic data links, critical class; RC-0201 with 134 rules against a baseline of 120; tolerance 1E+1 percent, open rules allowed 0"}
    Z-03: {"Period": "2026-10", "Zone id": "Z-03", "Governing capture": "RC-0301", "Rule count": 128, "Drift pct": 7, "Open rules": 0, "Decision": "aligned", "Review hours": 38, "Note": "Baggage handling control, critical class; RC-0301 with 128 rules against a baseline of 120; tolerance 1E+1 percent, open rules allowed 0"}
    Z-04: {"Period": "2026-10", "Zone id": "Z-04", "Governing capture": "RC-0401", "Rule count": 126, "Drift pct": 5, "Open rules": 1, "Decision": "lockdown", "Review hours": 90, "Note": "Fuel farm telemetry, critical class; RC-0401 with 126 rules against a baseline of 120; tolerance 1E+1 percent, open rules allowed 0"}
    Z-05: {"Period": "2026-10", "Zone id": "Z-05", "Governing capture": "RC-0501", "Rule count": 171, "Drift pct": 14, "Open rules": 3, "Decision": "aligned", "Review hours": 51, "Note": "Terminal retail, business class; RC-0501 with 171 rules against a baseline of 150; tolerance 2E+1 percent, open rules allowed 4"}
    Z-06: {"Period": "2026-10", "Zone id": "Z-06", "Governing capture": "RC-0601", "Rule count": 222, "Drift pct": 11, "Open rules": 2, "Decision": "aligned", "Review hours": 66, "Note": "Landside car parks and ANPR, operational class; RC-0601 with 222 rules against a baseline of 200; tolerance 15 percent, open rules allowed 2"}
    Z-07: {"Period": "2026-10", "Zone id": "Z-07", "Governing capture": "RC-0701", "Rule count": 238, "Drift pct": 19, "Open rules": 3, "Decision": "lockdown", "Review hours": 106, "Note": "Security screening systems, operational class; RC-0701 with 238 rules against a baseline of 200; tolerance 15 percent, open rules allowed 2"}
    Z-08: {"Period": "2026-10", "Zone id": "Z-08", "Governing capture": "RC-0801", "Rule count": 160, "Drift pct": 7, "Open rules": 5, "Decision": "lockdown", "Review hours": 143, "Note": "Corporate administration, business class; RC-0801 with 160 rules against a baseline of 150; tolerance 2E+1 percent, open rules allowed 4"}
    Z-09: {"Period": "2026-10", "Zone id": "Z-09", "Governing capture": "RC-0900", "Rule count": 230, "Drift pct": 15, "Open rules": 2, "Decision": "aligned", "Review hours": 69, "Note": "Ground handling partner link, operational class; RC-0900 with 230 rules against a baseline of 200; tolerance 15 percent, open rules allowed 2"}
    Z-10: {"Period": "2026-10", "Zone id": "Z-10", "Governing capture": "RC-1001", "Rule count": 132, "Drift pct": 10, "Open rules": 0, "Decision": "aligned", "Review hours": 40, "Note": "CCTV and access control, critical class; RC-1001 with 132 rules against a baseline of 120; tolerance 1E+1 percent, open rules allowed 0"}
    Z-11: {"Period": "2026-10", "Zone id": "Z-11", "Governing capture": "RC-1101", "Rule count": 176, "Drift pct": 17, "Open rules": 4, "Decision": "aligned", "Review hours": 53, "Note": "Guest wireless, business class; RC-1101 with 176 rules against a baseline of 150; tolerance 2E+1 percent, open rules allowed 4"}
    Z-12: {"Period": "2026-10", "Zone id": "Z-12", "Governing capture": "RC-1201", "Rule count": 221, "Drift pct": 11, "Open rules": 2, "Decision": "aligned", "Review hours": 66, "Note": "Fire and rescue dispatch, operational class; RC-1201 with 221 rules against a baseline of 200; tolerance 15 percent, open rules allowed 2"}

## Stages
    second look -> after row 4: Z-01 RC-0101/128 rules/7 pct/aligned/41 h to RC-0101/128 rules/7 pct/aligned/38 h; Z-02 RC-0201/134 rules/12 pct/prune/85 h to RC-0201/134 rules/12 pct/prune/80 h; Z-03 RC-0301/128 rules/7 pct/aligned/41 h to RC-0301/138 rules/15 pct/prune/82 h; Z-05 RC-0501/171 rules/14 pct/aligned/54 h to RC-0501/171 rules/14 pct/aligned/51 h; Z-06 RC-0601/222 rules/11 pct/aligned/70 h to RC-0601/222 rules/11 pct/aligned/66 h; Z-07 RC-0703/214 rules/7 pct/aligned/68 h to RC-0703/214 rules/7 pct/aligned/64 h; Z-08 RC-0801/160 rules/7 pct/lockdown/150 h to RC-0801/160 rules/7 pct/lockdown/143 h; Z-09 RC-0900/230 rules/15 pct/aligned/73 h to RC-0900/230 rules/15 pct/aligned/69 h; Z-10 RC-1001/132 rules/10 pct/aligned/42 h to RC-1001/132 rules/10 pct/aligned/39 h; Z-11 RC-1101/176 rules/17 pct/aligned/56 h to RC-1101/176 rules/17 pct/aligned/52 h; Z-12 RC-1201/221 rules/11 pct/aligned/70 h to RC-1201/221 rules/11 pct/aligned/66 h
    after row 8 -> after the mail-time correction: Z-01 RC-0101/128 rules/7 pct/aligned/38 h to RC-0101/128 rules/7 pct/aligned/30 h; Z-02 RC-0201/134 rules/12 pct/prune/80 h to RC-0201/134 rules/12 pct/prune/63 h; Z-03 RC-0301/138 rules/15 pct/prune/82 h to RC-0301/138 rules/15 pct/prune/65 h; Z-04 RC-0401/126 rules/5 pct/lockdown/90 h to RC-0401/126 rules/5 pct/lockdown/89 h; Z-05 RC-0501/171 rules/14 pct/aligned/51 h to RC-0501/171 rules/14 pct/aligned/41 h; Z-06 RC-0601/222 rules/11 pct/aligned/66 h to RC-0601/222 rules/11 pct/prune/105 h; Z-07 RC-0703/214 rules/7 pct/aligned/64 h to RC-0703/214 rules/7 pct/aligned/51 h; Z-08 RC-0801/160 rules/7 pct/lockdown/143 h to RC-0801/160 rules/7 pct/lockdown/113 h; Z-09 RC-0900/230 rules/15 pct/aligned/69 h to RC-0900/230 rules/15 pct/prune/106 h; Z-10 RC-1001/132 rules/10 pct/aligned/39 h to RC-1001/132 rules/10 pct/aligned/31 h; Z-11 RC-1101/176 rules/17 pct/aligned/52 h to RC-1101/176 rules/17 pct/aligned/42 h; Z-12 RC-1201/221 rules/11 pct/aligned/66 h to RC-1201/221 rules/11 pct/prune/104 h
