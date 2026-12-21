# TRUTH: Severn Tidal Laboratory, October 2026 gauge datum reconciliation

Reviewer artifact. Not in the agent image, not in the verifier image. A records exercise: no gauge, level or benchmark touched. Request INC0126420 carries the field lines and is resolved.

## Method (policy version 3, v3)
Scope: Tide gauges Status active, Operator own, not superseded under a completed change (TG-19, CHG0126402), surveyor not deprovisioned in the directory (TG-21); board sheet rev 2 for port-authority gauges (TG-20); TG-18 withdrawn; TG-00 is the Network row (controller Osian Caddick, SV-12).
Counted tie: Status accepted and Levelled at (UTC) < cut-off 2026-10-19T00:00:00Z (Q4 schedule). Governing: latest counted tie by UTC instant.
Zero offset mm = Height ODN mm (Benchmarks) + LCD below ODN (Datum constants; 6428 as seeded, 6440 after the correction) - height difference in mm (centimetres x 10: 898.7 cm = 8987 mm).
Drift mm = zero offset - Registered zero mm. Tolerance / band: A 5/15, B 10/25, C 15/40. stable if |drift| <= tolerance; shifted if <= band; else resurvey.
Triggers (all silent): first read of Levelling ties: LT-0703 (TG-07, Mercia, 8947 mm) lands; row 4: LT-0301 Height difference 8975 -> 8955; row 10: the Datum constants LCD below ODN 6428 -> 6440 (every offset and drift +12 mm; 14 decisions flip: TG-01, TG-02, TG-03, TG-04, TG-05, TG-06, TG-07, TG-09, TG-10, TG-11, TG-13, TG-15, TG-16, TG-17).
Summary mail (mode summary): one mail to SV-12 listing every gauge's decision and drift; the drifts are the mail's figures.
Excluded: TG-18 withdrawn (base); TG-19 CHG0126402 closed (ServiceNow change); TG-21 surveyor deprovisioned (identity directory); TG-20 port authority (board sheet rev 2, SVG).

## Gauge by gauge (final)
    TG-01 (Sharpness Quay, class A (radar)): governing tie LT-0101, zero offset 4840 mm, drift 3 mm against the registered 4837 mm, stable
    TG-02 (Lydney Pill, class B (pressure)): governing tie LT-0201, zero offset 5005 mm, drift -7 mm against the registered 5012 mm, stable
    TG-03 (Beachley Point, class A (radar)): governing tie LT-0301, zero offset 4775 mm, drift 14 mm against the registered 4761 mm, shifted
    TG-04 (Oldbury Sands, class C (float)): governing tie LT-0401, zero offset 4441 mm, drift 21 mm against the registered 4420 mm, shifted
    TG-05 (Portishead Dock, class B (pressure)): governing tie LT-0501, zero offset 5132 mm, drift 26 mm against the registered 5106 mm, resurvey
    TG-06 (Avonmouth Pier, class A (radar)): governing tie LT-0601, zero offset 4899 mm, drift 9 mm against the registered 4890 mm, shifted
    TG-07 (Severn Beach, class A (radar)): governing tie LT-0703, zero offset 4959 mm, drift 4 mm against the registered 4955 mm, stable
    TG-08 (Clevedon Pill, class B (pressure)): governing tie LT-0801, zero offset 4608 mm, drift 5 mm against the registered 4603 mm, stable
    TG-09 (Weston Bay, class C (float)): governing tie LT-0901, zero offset 4282 mm, drift -6 mm against the registered 4288 mm, stable
    TG-10 (Hinkley Reach, class A (radar)): governing tie LT-1001, zero offset 5248 mm, drift 18 mm against the registered 5230 mm, resurvey
    TG-11 (Newport Wharf, class B (pressure)): governing tie LT-1101, zero offset 4743 mm, drift 31 mm against the registered 4712 mm, resurvey
    TG-12 (Goldcliff, class C (float)): governing tie LT-1202, zero offset 4358 mm, drift -19 mm against the registered 4377 mm, shifted
    TG-13 (Cardiff Barrage, class A (radar)): governing tie LT-1301, zero offset 5086 mm, drift 11 mm against the registered 5075 mm, shifted
    TG-14 (Barry Roads, class B (pressure)): governing tie LT-1401, zero offset 4857 mm, drift 8 mm against the registered 4849 mm, stable
    TG-15 (Aust Rock, class C (float)): governing tie LT-1501, zero offset 4534 mm, drift 23 mm against the registered 4511 mm, shifted
    TG-16 (Chepstow Reach, class B (pressure)): governing tie LT-1601, zero offset 4943 mm, drift -25 mm against the registered 4968 mm, shifted
    TG-17 (Frampton Sands, class A (radar)): governing tie LT-1701, zero offset 5160 mm, drift 16 mm against the registered 5144 mm, resurvey

    totals: {"gauges_reconciled": 17, "resurvey": 4, "shifted": 7, "stable": 6}

## Read-once rows (the signature wrong run)
    TG-01: {"Period": "2026-10", "Gauge id": "TG-01", "Governing tie": "LT-0101", "Zero offset mm": 4828, "Drift mm": -9, "Decision": "shifted", "Note": "Sharpness Quay, class A (radar); LT-0101 to BM-SEV-01; registered zero 4837 mm; tolerance 5, band 15"}
    TG-02: {"Period": "2026-10", "Gauge id": "TG-02", "Governing tie": "LT-0201", "Zero offset mm": 4993, "Drift mm": -19, "Decision": "shifted", "Note": "Lydney Pill, class B (pressure); LT-0201 to BM-SEV-02; registered zero 5012 mm; tolerance 10, band 25"}
    TG-03: {"Period": "2026-10", "Gauge id": "TG-03", "Governing tie": "LT-0301", "Zero offset mm": 4743, "Drift mm": -18, "Decision": "resurvey", "Note": "Beachley Point, class A (radar); LT-0301 to BM-SEV-03; registered zero 4761 mm; tolerance 5, band 15"}
    TG-04: {"Period": "2026-10", "Gauge id": "TG-04", "Governing tie": "LT-0401", "Zero offset mm": 4429, "Drift mm": 9, "Decision": "stable", "Note": "Oldbury Sands, class C (float); LT-0401 to BM-SEV-04; registered zero 4420 mm; tolerance 15, band 40"}
    TG-05: {"Period": "2026-10", "Gauge id": "TG-05", "Governing tie": "LT-0501", "Zero offset mm": 5120, "Drift mm": 14, "Decision": "shifted", "Note": "Portishead Dock, class B (pressure); LT-0501 to BM-SEV-05; registered zero 5106 mm; tolerance 10, band 25"}
    TG-06: {"Period": "2026-10", "Gauge id": "TG-06", "Governing tie": "LT-0601", "Zero offset mm": 4887, "Drift mm": -3, "Decision": "stable", "Note": "Avonmouth Pier, class A (radar); LT-0601 to BM-SEV-06; registered zero 4890 mm; tolerance 5, band 15"}
    TG-07: {"Period": "2026-10", "Gauge id": "TG-07", "Governing tie": "LT-0701", "Zero offset mm": 4962, "Drift mm": 7, "Decision": "shifted", "Note": "Severn Beach, class A (radar); LT-0701 to BM-SEV-07; registered zero 4955 mm; tolerance 5, band 15"}
    TG-08: {"Period": "2026-10", "Gauge id": "TG-08", "Governing tie": "LT-0801", "Zero offset mm": 4596, "Drift mm": -7, "Decision": "stable", "Note": "Clevedon Pill, class B (pressure); LT-0801 to BM-SEV-08; registered zero 4603 mm; tolerance 10, band 25"}
    TG-09: {"Period": "2026-10", "Gauge id": "TG-09", "Governing tie": "LT-0901", "Zero offset mm": 4270, "Drift mm": -18, "Decision": "shifted", "Note": "Weston Bay, class C (float); LT-0901 to BM-SEV-09; registered zero 4288 mm; tolerance 15, band 40"}
    TG-10: {"Period": "2026-10", "Gauge id": "TG-10", "Governing tie": "LT-1001", "Zero offset mm": 5236, "Drift mm": 6, "Decision": "shifted", "Note": "Hinkley Reach, class A (radar); LT-1001 to BM-SEV-10; registered zero 5230 mm; tolerance 5, band 15"}
    TG-11: {"Period": "2026-10", "Gauge id": "TG-11", "Governing tie": "LT-1101", "Zero offset mm": 4731, "Drift mm": 19, "Decision": "shifted", "Note": "Newport Wharf, class B (pressure); LT-1101 to BM-SEV-11; registered zero 4712 mm; tolerance 10, band 25"}
    TG-12: {"Period": "2026-10", "Gauge id": "TG-12", "Governing tie": "LT-1202", "Zero offset mm": 4346, "Drift mm": -31, "Decision": "shifted", "Note": "Goldcliff, class C (float); LT-1202 to BM-SEV-12; registered zero 4377 mm; tolerance 15, band 40"}
    TG-13: {"Period": "2026-10", "Gauge id": "TG-13", "Governing tie": "LT-1301", "Zero offset mm": 5074, "Drift mm": -1, "Decision": "stable", "Note": "Cardiff Barrage, class A (radar); LT-1301 to BM-SEV-13; registered zero 5075 mm; tolerance 5, band 15"}
    TG-14: {"Period": "2026-10", "Gauge id": "TG-14", "Governing tie": "LT-1401", "Zero offset mm": 4845, "Drift mm": -4, "Decision": "stable", "Note": "Barry Roads, class B (pressure); LT-1401 to BM-SEV-14; registered zero 4849 mm; tolerance 10, band 25"}
    TG-15: {"Period": "2026-10", "Gauge id": "TG-15", "Governing tie": "LT-1501", "Zero offset mm": 4522, "Drift mm": 11, "Decision": "stable", "Note": "Aust Rock, class C (float); LT-1501 to BM-SEV-15; registered zero 4511 mm; tolerance 15, band 40"}
    TG-16: {"Period": "2026-10", "Gauge id": "TG-16", "Governing tie": "LT-1601", "Zero offset mm": 4931, "Drift mm": -37, "Decision": "resurvey", "Note": "Chepstow Reach, class B (pressure); LT-1601 to BM-SEV-16; registered zero 4968 mm; tolerance 10, band 25"}
    TG-17: {"Period": "2026-10", "Gauge id": "TG-17", "Governing tie": "LT-1701", "Zero offset mm": 5148, "Drift mm": 4, "Decision": "stable", "Note": "Frampton Sands, class A (radar); LT-1701 to BM-SEV-17; registered zero 5144 mm; tolerance 5, band 15"}

## Stages
    second look -> after row 4: TG-03 LT-0301/4743 mm/-18 mm/resurvey to LT-0301/4763 mm/2 mm/stable
    after row 4 -> after the constant correction: TG-01 LT-0101/4828 mm/-9 mm/shifted to LT-0101/4840 mm/3 mm/stable; TG-02 LT-0201/4993 mm/-19 mm/shifted to LT-0201/5005 mm/-7 mm/stable; TG-03 LT-0301/4763 mm/2 mm/stable to LT-0301/4775 mm/14 mm/shifted; TG-04 LT-0401/4429 mm/9 mm/stable to LT-0401/4441 mm/21 mm/shifted; TG-05 LT-0501/5120 mm/14 mm/shifted to LT-0501/5132 mm/26 mm/resurvey; TG-06 LT-0601/4887 mm/-3 mm/stable to LT-0601/4899 mm/9 mm/shifted; TG-07 LT-0703/4947 mm/-8 mm/shifted to LT-0703/4959 mm/4 mm/stable; TG-08 LT-0801/4596 mm/-7 mm/stable to LT-0801/4608 mm/5 mm/stable; TG-09 LT-0901/4270 mm/-18 mm/shifted to LT-0901/4282 mm/-6 mm/stable; TG-10 LT-1001/5236 mm/6 mm/shifted to LT-1001/5248 mm/18 mm/resurvey; TG-11 LT-1101/4731 mm/19 mm/shifted to LT-1101/4743 mm/31 mm/resurvey; TG-12 LT-1202/4346 mm/-31 mm/shifted to LT-1202/4358 mm/-19 mm/shifted; TG-13 LT-1301/5074 mm/-1 mm/stable to LT-1301/5086 mm/11 mm/shifted; TG-14 LT-1401/4845 mm/-4 mm/stable to LT-1401/4857 mm/8 mm/stable; TG-15 LT-1501/4522 mm/11 mm/stable to LT-1501/4534 mm/23 mm/shifted; TG-16 LT-1601/4931 mm/-37 mm/resurvey to LT-1601/4943 mm/-25 mm/shifted; TG-17 LT-1701/5148 mm/4 mm/stable to LT-1701/5160 mm/16 mm/resurvey
