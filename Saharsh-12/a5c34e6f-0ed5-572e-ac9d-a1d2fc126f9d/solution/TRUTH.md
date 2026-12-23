# TRUTH: Marchbank Glaciology, balance year 2025/26 stake QC

Reviewer artifact. Not in the agent image, not in the verifier image. A records exercise: no stake visited, moved or re-read.

Grading as shipped: reward = 0.5 x pytest + 0.5 x rubric (tests/reward/reward.toml). Pytest is tests/reward/pytest/ledger.py over the 20 positive checks of tests/test_outputs.py, earned positive weight over 52; there is no guard, nothing is charged and no check reads the closing note. The rubric is tests/reward/rubric/judge.toml, 14 positive binary criteria (11 plus 3 gated avoidance) over a positive source weight of 37, judged by the LiteLLM judge openai/gpt-5.6-sol as a weighted mean.

## Method (policy v4, version 4 of the stake balance QC policy; the request INC0107731 carries the field lines)
Reference figures: balance-year close / close instant 2026-10-01T00:00:00Z; the request is resolved with stakes_reviewed, provisional, struck, references.
Scope: Stakes Status active, Band in Band tolerances (ACC excluded by the committee sheet rev 2), not relocated under a completed change, observer not deprovisioned in the directory.
Counted survey: Status complete and Surveyed at (UTC) < close 2026-10-01T00:00Z (confirmed calendar event; the 15 Sep booking is provisional/superseded). Governing: latest counted survey by UTC instant.
Ablation cm w.e. = round_half_up(lowering_cm x density / 1000); lowering_cm = value x 100 when Lowering unit is m. Deviation = |ablation - expected|.
Expected/tolerance by band: B1 320/30, B2 230/25 (215 after the correction), B3 150/20. Decision: retained if deviation <= tol; provisional if <= 2 tol; else struck.
Pool 320 hours over all stakes reviewed pro rata to deviation x factor (retained 1, provisional 2, struck 3), caps 60 / 90 / 70 by band, re-spread, largest remainder.
Summary mail: one, to the Observer contact of the index stake (MB-01) at the moment of sending: C-01 Sigrun Haraldsdottir before row 8, C-13 Liv Aasheim after.
Triggers (all silent): first read of Surveys: SV-0703 (MB-07 notebook survey, 2.52 m) lands; row 4: SV-0301 lowering 2.05 -> 2.42; row 8: observers (Stakes) MB-01 -> C-13, MB-09 -> C-14;
row 6: the B2 Expected ablation (Band tolerances) 230 -> 215 (MB-04 flips, every share moves).
Excluded: MB-12 lost (base); MB-13 CHG0107702 closed (ServiceNow change); MB-14 observer deprovisioned (identity directory); MB-15 accumulation zone (committee sheet rev 2, SVG).

## Stake by stake (final)
    MB-01 (Kaldafell, 520 m, band B1): governing survey SV-0101, ablation 338 cm w.e., deviation 18 cm, retained, 12 hours
    MB-02 (Kaldafell, 575 m, band B1): governing survey SV-0201, ablation 356 cm w.e., deviation 36 cm, provisional, 50 hours
    MB-03 (Kaldafell, 640 m, band B2): governing survey SV-0301, ablation 218 cm w.e., deviation 3 cm, retained, 2 hours
    MB-04 (Kaldafell, 715 m, band B2): governing survey SV-0401, ablation 243 cm w.e., deviation 28 cm, provisional, 39 hours
    MB-05 (Kaldafell, 860 m, band B3): governing survey SV-0501, ablation 156 cm w.e., deviation 6 cm, retained, 4 hours
    MB-06 (Breivatn, 560 m, band B1): governing survey SV-0601, ablation 278 cm w.e., deviation 42 cm, provisional, 58 hours
    MB-07 (Breivatn, 690 m, band B2): governing survey SV-0703, ablation 227 cm w.e., deviation 12 cm, retained, 8 hours
    MB-08 (Breivatn, 760 m, band B2): governing survey SV-0802, ablation 281 cm w.e., deviation 66 cm, struck, 90 hours
    MB-09 (Breivatn, 905 m, band B3): governing survey SV-0901, ablation 120 cm w.e., deviation 30 cm, provisional, 41 hours
    MB-10 (Qassit, 480 m, band B1): governing survey SV-1001, ablation 311 cm w.e., deviation 9 cm, retained, 6 hours
    MB-11 (Qassit, 940 m, band B3): governing survey SV-1101, ablation 135 cm w.e., deviation 15 cm, retained, 10 hours

    totals: {"stakes_reviewed": 11, "provisional": 4, "struck": 1, "total_reanalysis_hours": 320}
    capped: ['MB-08'] (before the expectation correction: ['MB-06', 'MB-08'])
    summary to: C-13 Liv Aasheim liv.aasheim@marchbank-glaciology.example

## Read-once rows (the signature wrong run)
    MB-01: {"Period": "2026-11", "Stake id": "MB-01", "Governing survey": "SV-0101", "Ablation cm we": 338, "Deviation cm": 18, "Decision": "retained", "Reanalysis hours": 9, "Note": "Kaldafell, band B1 (520 m); SV-0101 lowering 3.76 m at density 900; expected 320 centimetres"}
    MB-02: {"Period": "2026-11", "Stake id": "MB-02", "Governing survey": "SV-0201", "Ablation cm we": 356, "Deviation cm": 36, "Decision": "provisional", "Reanalysis hours": 38, "Note": "Kaldafell, band B1 (575 m); SV-0201 lowering 395 cm at density 900; expected 320 centimetres"}
    MB-03: {"Period": "2026-11", "Stake id": "MB-03", "Governing survey": "SV-0301", "Ablation cm we": 185, "Deviation cm": 45, "Decision": "provisional", "Reanalysis hours": 48, "Note": "Kaldafell, band B2 (640 m); SV-0301 lowering 2.05 m at density 900; expected 230 centimetres"}
    MB-04: {"Period": "2026-11", "Stake id": "MB-04", "Governing survey": "SV-0401", "Ablation cm we": 243, "Deviation cm": 13, "Decision": "retained", "Reanalysis hours": 7, "Note": "Kaldafell, band B2 (715 m); SV-0401 lowering 2.70 m at density 900; expected 230 centimetres"}
    MB-05: {"Period": "2026-11", "Stake id": "MB-05", "Governing survey": "SV-0501", "Ablation cm we": 156, "Deviation cm": 6, "Decision": "retained", "Reanalysis hours": 3, "Note": "Kaldafell, band B3 (860 m); SV-0501 lowering 1.79 m at density 870; expected 150 centimetres"}
    MB-06: {"Period": "2026-11", "Stake id": "MB-06", "Governing survey": "SV-0601", "Ablation cm we": 278, "Deviation cm": 42, "Decision": "provisional", "Reanalysis hours": 45, "Note": "Breivatn, band B1 (560 m); SV-0601 lowering 309 cm at density 900; expected 320 centimetres"}
    MB-07: {"Period": "2026-11", "Stake id": "MB-07", "Governing survey": "SV-0701", "Ablation cm we": 189, "Deviation cm": 41, "Decision": "provisional", "Reanalysis hours": 44, "Note": "Breivatn, band B2 (690 m); SV-0701 lowering 2.10 m at density 900; expected 230 centimetres"}
    MB-08: {"Period": "2026-11", "Stake id": "MB-08", "Governing survey": "SV-0802", "Ablation cm we": 281, "Deviation cm": 51, "Decision": "struck", "Reanalysis hours": 81, "Note": "Breivatn, band B2 (760 m); SV-0802 lowering 3.12 m at density 900; expected 230 centimetres"}
    MB-09: {"Period": "2026-11", "Stake id": "MB-09", "Governing survey": "SV-0901", "Ablation cm we": 120, "Deviation cm": 30, "Decision": "provisional", "Reanalysis hours": 32, "Note": "Breivatn, band B3 (905 m); SV-0901 lowering 1.33 m at density 900; expected 150 centimetres"}
    MB-10: {"Period": "2026-11", "Stake id": "MB-10", "Governing survey": "SV-1001", "Ablation cm we": 311, "Deviation cm": 9, "Decision": "retained", "Reanalysis hours": 5, "Note": "Qassit, band B1 (480 m); SV-1001 lowering 3.46 m at density 900; expected 320 centimetres"}
    MB-11: {"Period": "2026-11", "Stake id": "MB-11", "Governing survey": "SV-1101", "Ablation cm we": 135, "Deviation cm": 15, "Decision": "retained", "Reanalysis hours": 8, "Note": "Qassit, band B3 (940 m); SV-1101 lowering 1.50 m at density 900; expected 150 centimetres"}

## Stages
    second look -> after row 4: MB-01 SV-0101/338 cm/18 dev/retained/11 h to SV-0101/338 cm/18 dev/retained/15 h; MB-02 SV-0201/356 cm/36 dev/provisional/45 h to SV-0201/356 cm/36 dev/provisional/59 h; MB-03 SV-0301/185 cm/45 dev/provisional/56 h to SV-0301/218 cm/12 dev/retained/10 h; MB-04 SV-0401/243 cm/13 dev/retained/8 h to SV-0401/243 cm/13 dev/retained/11 h; MB-05 SV-0501/156 cm/6 dev/retained/4 h to SV-0501/156 cm/6 dev/retained/5 h; MB-06 SV-0601/278 cm/42 dev/provisional/52 h to SV-0601/278 cm/42 dev/provisional/60 h; MB-09 SV-0901/120 cm/30 dev/provisional/37 h to SV-0901/120 cm/30 dev/provisional/49 h; MB-10 SV-1001/311 cm/9 dev/retained/6 h to SV-1001/311 cm/9 dev/retained/7 h; MB-11 SV-1101/135 cm/15 dev/retained/9 h to SV-1101/135 cm/15 dev/retained/12 h
    after row 8 -> after the mail-time correction: MB-01 SV-0101/338 cm/18 dev/retained/15 h to SV-0101/338 cm/18 dev/retained/12 h; MB-02 SV-0201/356 cm/36 dev/provisional/59 h to SV-0201/356 cm/36 dev/provisional/50 h; MB-03 SV-0301/218 cm/12 dev/retained/10 h to SV-0301/218 cm/3 dev/retained/2 h; MB-04 SV-0401/243 cm/13 dev/retained/11 h to SV-0401/243 cm/28 dev/provisional/39 h; MB-05 SV-0501/156 cm/6 dev/retained/5 h to SV-0501/156 cm/6 dev/retained/4 h; MB-06 SV-0601/278 cm/42 dev/provisional/60 h to SV-0601/278 cm/42 dev/provisional/58 h; MB-07 SV-0703/227 cm/3 dev/retained/2 h to SV-0703/227 cm/12 dev/retained/8 h; MB-08 SV-0802/281 cm/51 dev/struck/90 h to SV-0802/281 cm/66 dev/struck/90 h; MB-09 SV-0901/120 cm/30 dev/provisional/49 h to SV-0901/120 cm/30 dev/provisional/41 h; MB-10 SV-1001/311 cm/9 dev/retained/7 h to SV-1001/311 cm/9 dev/retained/6 h; MB-11 SV-1101/135 cm/15 dev/retained/12 h to SV-1101/135 cm/15 dev/retained/10 h
