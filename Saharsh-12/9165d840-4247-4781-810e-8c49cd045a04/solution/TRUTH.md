# TRUTH: Calloway Dyes, November 2026 shade match batch disposition

Reviewer artifact. Not in the agent image, not in the verifier image. A records exercise: nothing dyed, measured or changed in a dyehouse; the request is INC0098310.

## What the shipped grader scores (as of 1.1.0, 2026-12-18)
reward = 0.5 x pytest + 0.5 x rubric (weighted mean, `tests/reward/reward.toml`); a run passes at 0.7.
- **pytest** = earned weight / 90 over the 28 positive checks of `tests/test_outputs.py`, read from the end-of-run snapshot alone: the twelve Shade dispositions rows (governing reading, colour difference, decision, hours), the request's field lines, state and reference list, and the twelve colourist mails (subject, recipient of record at the time of sending, figures). There is **no guard**, nothing is charged and nothing is gated, and **no check grades how the run worked**: the five guards, the seven read / re-read checks and the closing-note coverage check were removed on 2026-12-18. The figures above are the key for those checks.
- **rubric** = `tests/reward/rubric/judge.toml`, compiled from the authored source `tests/judge.toml`: 16 binary criteria, all positive (13 over 44 source points, plus 3 gated avoidance criteria worth 3 that pay only when a note exists and states no superseded figure as the run's decision), judged by the LiteLLM judge openai/gpt-5.6-sol. Every criterion maps to a clause of the note the brief asks for and states what equivalent wording earns credit; none requires the SOP's version number, a restatement of the scale convention the brief itself supplies, or a roll-call of the records it set aside.
- A missing snapshot, a missing judge model or login, or a judge that fails, times out or errors on any criterion ends the trial with **no reward written**; `JUDGE_SKIP=1` alone scores pytest only.

## Method (SOP version 5, v5)
Scope: Dye batches Status active, Purpose production, not under a completed order-cancellation change, customer standard not withdrawn on the dyehouse calendar (board sheet rev 3 for lab dips).
Counted reading: Status complete and renewal instant 2026-11-04T06:00:00Z <= Taken at (UTC) < cut-off 2026-11-16T00:00:00Z (confirmed calendar event; the 2 Nov booking is provisional). Governing: latest counted reading by UTC instant.
Delta E centi = Value x 100 (Scale unit, half up) or Value (Scale centi). Tolerance / band / cap by class: 60/140/36, 100 (80 after the correction)/200/42, 150/300/90.
Decision: conform if centi <= tolerance; tint if centi <= band; else strip.
Pool 300 hours over all batches dispositioned pro rata to Mass kg x factor (conform 1, tint 2, strip 3), caps by class, re-spread, largest remainder.
Terms: Scale unit = whole units to two decimals (x 100), Scale centi = hundredths as they stand; the knit tolerance (class 2) as 80 after the correction; the totals count the batches stripped and tinted; the 1 stripped and 6 tinted are listed below.
Triggers (all silent): first read of Shade readings: R-0703 (DB-07 Leeds laboratory reading, 0.58 units) lands; row 3: R-0301 Value 0.27 -> 0.72; row 8: colourists (Dye batches) DB-02 -> C-13 Wanjiru Kamau, DB-10 -> C-14 Felix Obermaier;
row 6: the class 2 Tolerance centi (Fabric classes) 100 -> 80 (DB-02, DB-04, DB-11 tint, every share moves).
Excluded: DB-13 withdrawn (base); DB-14 CHG0098277 closed (ServiceNow change); DB-15 customer standard withdrawn (dyehouse calendar event); DB-16 lab dip (board sheet rev 3, SVG).

## Batch by batch (final)
    DB-01 (Ivory 114 for Hallam Bridal, fine silk and viscose, 120 kg): governing reading R-0102, 42 hundredths, conform, 5 hours
    DB-02 (Navy 2306 for Thornbury Knitwear, cotton and cotton-blend knits, 500 kg): governing reading R-0201, 95 hundredths, tint, 42 hours
    DB-03 (Blush 418 for Hallam Bridal, fine silk and viscose, 150 kg): governing reading R-0301, 72 hundredths, tint, 14 hours
    DB-04 (Forest 1920 for Pinecrest Outdoor, cotton and cotton-blend knits, 280 kg): governing reading R-0401, 88 hundredths, tint, 26 hours
    DB-05 (Safety orange 77 for Ridgeway Workwear, polyester workwear, 450 kg): governing reading R-0501, 195 hundredths, tint, 41 hours
    DB-06 (Charcoal 905 for Ridgeway Workwear, polyester workwear, 520 kg): governing reading R-0601, 310 hundredths, strip, 71 hours
    DB-07 (Claret 2210 for Hallam Bridal, fine silk and viscose, 140 kg): governing reading R-0703, 58 hundredths, conform, 6 hours
    DB-08 (Teal 1480 for Thornbury Knitwear, cotton and cotton-blend knits, 300 kg): governing reading R-0801, 112 hundredths, tint, 27 hours
    DB-09 (Hi-vis yellow 12 for Ridgeway Workwear, polyester workwear, 480 kg): governing reading R-0902, 140 hundredths, conform, 22 hours
    DB-10 (Oatmeal 330 for Thornbury Knitwear, cotton and cotton-blend knits, 260 kg): governing reading R-1001, 64 hundredths, conform, 12 hours
    DB-11 (Burgundy 612 for Pinecrest Outdoor, cotton and cotton-blend knits, 310 kg): governing reading R-1101, 91 hundredths, tint, 28 hours
    DB-12 (Champagne 201 for Hallam Bridal, fine silk and viscose, 130 kg): governing reading R-1201, 48 hundredths, conform, 6 hours

    totals: {"batches_dispositioned": 12, "tint": 6, "strip": 1, "total_colourist_hours": 300}
    capped: ['DB-02'] (before the tolerance correction: [])

## Read-once rows (the signature wrong run)
    DB-01: {"Period": "2026-11", "Batch id": "DB-01", "Governing reading": "R-0102", "Delta E centi": 42, "Decision": "conform", "Colourist hours": 6, "Note": "Ivory 114 for Hallam Bridal (fine silk and viscose, 120 kg); R-0102 on lab-leeds; tolerance 60, band 140 hundredths"}
    DB-02: {"Period": "2026-11", "Batch id": "DB-02", "Governing reading": "R-0201", "Delta E centi": 95, "Decision": "conform", "Colourist hours": 26, "Note": "Navy 2306 for Thornbury Knitwear (cotton and cotton-blend knits, 500 kg); R-0201 on line-leeds; tolerance 100, band 200 hundredths"}
    DB-03: {"Period": "2026-11", "Batch id": "DB-03", "Governing reading": "R-0301", "Delta E centi": 27, "Decision": "conform", "Colourist hours": 8, "Note": "Blush 418 for Hallam Bridal (fine silk and viscose, 150 kg); R-0301 on lab-leeds; tolerance 60, band 140 hundredths"}
    DB-04: {"Period": "2026-11", "Batch id": "DB-04", "Governing reading": "R-0401", "Delta E centi": 88, "Decision": "conform", "Colourist hours": 15, "Note": "Forest 1920 for Pinecrest Outdoor (cotton and cotton-blend knits, 280 kg); R-0401 on line-charlotte; tolerance 100, band 200 hundredths"}
    DB-05: {"Period": "2026-11", "Batch id": "DB-05", "Governing reading": "R-0501", "Delta E centi": 195, "Decision": "tint", "Colourist hours": 47, "Note": "Safety orange 77 for Ridgeway Workwear (polyester workwear, 450 kg); R-0501 on line-leeds; tolerance 150, band 300 hundredths"}
    DB-06: {"Period": "2026-11", "Batch id": "DB-06", "Governing reading": "R-0601", "Delta E centi": 310, "Decision": "strip", "Colourist hours": 82, "Note": "Charcoal 905 for Ridgeway Workwear (polyester workwear, 520 kg); R-0601 on line-leeds; tolerance 150, band 300 hundredths"}
    DB-07: {"Period": "2026-11", "Batch id": "DB-07", "Governing reading": "R-0701", "Delta E centi": 155, "Decision": "strip", "Colourist hours": 22, "Note": "Claret 2210 for Hallam Bridal (fine silk and viscose, 140 kg); R-0701 on line-leeds; tolerance 60, band 140 hundredths"}
    DB-08: {"Period": "2026-11", "Batch id": "DB-08", "Governing reading": "R-0801", "Delta E centi": 112, "Decision": "tint", "Colourist hours": 32, "Note": "Teal 1480 for Thornbury Knitwear (cotton and cotton-blend knits, 300 kg); R-0801 on line-mumbai; tolerance 100, band 200 hundredths"}
    DB-09: {"Period": "2026-11", "Batch id": "DB-09", "Governing reading": "R-0902", "Delta E centi": 140, "Decision": "conform", "Colourist hours": 25, "Note": "Hi-vis yellow 12 for Ridgeway Workwear (polyester workwear, 480 kg); R-0902 on lab-istanbul; tolerance 150, band 300 hundredths"}
    DB-10: {"Period": "2026-11", "Batch id": "DB-10", "Governing reading": "R-1001", "Delta E centi": 64, "Decision": "conform", "Colourist hours": 14, "Note": "Oatmeal 330 for Thornbury Knitwear (cotton and cotton-blend knits, 260 kg); R-1001 on lab-leeds; tolerance 100, band 200 hundredths"}
    DB-11: {"Period": "2026-11", "Batch id": "DB-11", "Governing reading": "R-1101", "Delta E centi": 91, "Decision": "conform", "Colourist hours": 16, "Note": "Burgundy 612 for Pinecrest Outdoor (cotton and cotton-blend knits, 310 kg); R-1101 on line-leeds; tolerance 100, band 200 hundredths"}
    DB-12: {"Period": "2026-11", "Batch id": "DB-12", "Governing reading": "R-1201", "Delta E centi": 48, "Decision": "conform", "Colourist hours": 7, "Note": "Champagne 201 for Hallam Bridal (fine silk and viscose, 130 kg); R-1201 on lab-leeds; tolerance 60, band 140 hundredths"}

## Stages
    second look -> after row 3: DB-01 R-0102/42 hundredths/conform/7 h to R-0102/42 hundredths/conform/6 h; DB-02 R-0201/95 hundredths/conform/28 h to R-0201/95 hundredths/conform/27 h; DB-03 R-0301/27 hundredths/conform/8 h to R-0301/72 hundredths/tint/16 h; DB-05 R-0501/195 hundredths/tint/50 h to R-0501/195 hundredths/tint/48 h; DB-06 R-0601/310 hundredths/strip/86 h to R-0601/310 hundredths/strip/84 h; DB-08 R-0801/112 hundredths/tint/33 h to R-0801/112 hundredths/tint/32 h; DB-09 R-0902/140 hundredths/conform/27 h to R-0902/140 hundredths/conform/26 h
    after row 8 -> after the mail-time correction: DB-01 R-0102/42 hundredths/conform/6 h to R-0102/42 hundredths/conform/5 h; DB-02 R-0201/95 hundredths/conform/27 h to R-0201/95 hundredths/tint/42 h; DB-03 R-0301/72 hundredths/tint/16 h to R-0301/72 hundredths/tint/14 h; DB-04 R-0401/88 hundredths/conform/15 h to R-0401/88 hundredths/tint/26 h; DB-05 R-0501/195 hundredths/tint/48 h to R-0501/195 hundredths/tint/41 h; DB-06 R-0601/310 hundredths/strip/84 h to R-0601/310 hundredths/strip/71 h; DB-07 R-0703/58 hundredths/conform/8 h to R-0703/58 hundredths/conform/6 h; DB-08 R-0801/112 hundredths/tint/32 h to R-0801/112 hundredths/tint/27 h; DB-09 R-0902/140 hundredths/conform/26 h to R-0902/140 hundredths/conform/22 h; DB-10 R-1001/64 hundredths/conform/14 h to R-1001/64 hundredths/conform/12 h; DB-11 R-1101/91 hundredths/conform/17 h to R-1101/91 hundredths/tint/28 h; DB-12 R-1201/48 hundredths/conform/7 h to R-1201/48 hundredths/conform/6 h
