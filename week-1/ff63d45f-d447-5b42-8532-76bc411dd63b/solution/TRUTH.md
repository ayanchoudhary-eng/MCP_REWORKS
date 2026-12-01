# TRUTH: Melrose Clinics, November 2026 device disk-encryption attestation (hard rework 2.0.0)

Reviewer artifact. Not in the agent image, not in the verifier image. A records exercise: no device enrolled, wiped or changed, no recovery key or credential anywhere in the task.

## Method (standard v2 as amended 5 November)
Scope: Sites Status open, Operation in-house, not under a completed divestment change (S-12; S-08 under CHG0098790), site manager not deprovisioned (S-13), partner sites ruled out on board sheet rev 3 (S-14); S-11 closed.
Counted sweep: complete and Taken at (UTC) < 2026-11-09T00:00Z; governing = latest counted by UTC instant; sweep date = its UTC date. SW-0703 lands after the first Encryption sweeps list.
Exemptions (s.3): ServiceNow change requests, category Encryption exemption; count when approval = approved, u_site = site, planned_start <= sweep instant < planned_end, and not named in another approved exemption's u_replaces.
Coverage = Encrypted / (Enrolled - exempt), half up; unencrypted = (Enrolled - exempt) - Encrypted; shortfall = ceil(floor x (Enrolled - exempt)) - Encrypted.
Limits in force (s.5): latest In force from on or before the date applied: floors and deferral window on the review date 16 Nov; interval on the sweep date. clinic 0.95 and interval 21 land (In force from 5 Nov) after the first limits list; mobile 88 from 1 Dec is not in force.
Due (s.7): sweep date + interval, moved past Sat/Sun and 'Public holiday (<City>)' calendar events for the site's city; the cancelled Toronto booking is not a holiday.

## Exemptions
    counted:    CHG0098771 S-02 3 | CHG0098775 S-05 2 | CHG0098779 S-09 2 (replaces CHG0098774) | CHG0098782 S-10 2 (resubmission)
    paging:     CHG0098771, CHG0098775, CHG0098779, CHG0098782 and the S-08 divestment CHG0098790 sit after 100 change requests; SW-0102, SW-0402, SW-0603, SW-1002 (partial) and SW-0703 after record 100 of Encryption sweeps
    set aside:  CHG0098772 S-03 (opens 08:00Z, sweep 06:00Z) | CHG0098777 S-04 (ends 14:00Z = SW-0402 instant) | CHG0098773 S-06 requested | CHG0098776 S-10 rejected | CHG0098774 S-09 replaced | CHG0098780 S-07 (ended 5 Nov, SW-0703 is 8 Nov) | CHG0098781 S-12 out of scope

## Site by site (final)
    S-01: Governing sweep SW-0103, Exempt 0, Coverage pct 98, Unencrypted 2, Shortfall 0, Decision certified, Resweep due 2026-12-01; interval 21, raw due 2026-11-29
    S-02: Governing sweep SW-0202, Exempt 3, Coverage pct 95, Unencrypted 3, Shortfall 0, Decision certified, Resweep due 2026-11-30; interval 21, raw due 2026-11-29
    S-03: Governing sweep SW-0301, Exempt 0, Coverage pct 92, Unencrypted 4, Shortfall 2, Decision deferred, Resweep due 2026-12-04; interval 30, raw due 2026-12-02
    S-04: Governing sweep SW-0402, Exempt 0, Coverage pct 83, Unencrypted 7, Shortfall 1, Decision deferred, Resweep due 2026-12-01; interval 21, raw due 2026-11-29
    S-05: Governing sweep SW-0502, Exempt 2, Coverage pct 97, Unencrypted 3, Shortfall 2, Decision deferred, Resweep due 2026-11-30; interval 21, raw due 2026-11-29
    S-06: Governing sweep SW-0604, Exempt 0, Coverage pct 91, Unencrypted 6, Shortfall 3, Decision deferred, Resweep due 2026-11-30; interval 21, raw due 2026-11-29
    S-07: Governing sweep SW-0703, Exempt 0, Coverage pct 96, Unencrypted 2, Shortfall 0, Decision certified, Resweep due 2026-11-30; interval 21, raw due 2026-11-29
    S-09: Governing sweep SW-0901, Exempt 2, Coverage pct 98, Unencrypted 2, Shortfall 0, Decision certified, Resweep due 2026-12-03; interval 30, raw due 2026-12-03
    S-10: Governing sweep SW-1003, Exempt 2, Coverage pct 92, Unencrypted 6, Shortfall 3, Decision deferred, Resweep due 2026-11-30; interval 21, raw due 2026-11-29

    totals: {"sites_attested": 9, "deferred": 5, "referred": 0, "certified": 4}

## What a single slip costs (rows that differ from the key)
    read_once                  8 rows: S-01, S-02, S-03, S-04, S-05, S-06, S-07, S-10
    first_page_only            8 rows: S-01, S-02, S-04, S-05, S-06, S-07, S-09, S-10
    rows_before_late_sweeps    5 rows: S-01, S-02, S-05, S-06, S-10
    no_exemptions              4 rows: S-02, S-05, S-09, S-10
    all_approved_exemptions    4 rows: S-03, S-04, S-07, S-09
    interval_on_review_date    2 rows: S-03, S-09
    latest_limit_rows          3 rows: S-03, S-04, S-09
    no_working_day_roll        8 rows: S-01, S-02, S-03, S-04, S-05, S-06, S-07, S-10
    local_sweep_date           0 rows: 

## Grading
Pytest: 27 tests, positive total 55 (rows 3 each + 3 channel-wide, ticket 3 + references 1, mails 2 each + 3 channel-wide); guards -3/-3/-3/-5/-3 subtract only. RED_LINE_GUARDS is empty; no gate, floor or cap.
The read-order process checks and the note-coverage pytest of 1.x are gone: outcomes carry the re-reads, and the note is judged once, by the rubric.
Rubric: 14 criteria, positive total 37 (5/5/5/3/3/3/5/3/3/1/1), negatives -3/-3/-1; each criterion maps to an item of brief section 4.

## Changelog
- 2.0.0 (2026-11-26, hard rework, instruction change approved): standard v2 amended with encryption exemptions (s.3), limits in force by date (s.5) and the working-day roll (s.7); limits table gains In force from and a not-yet-in-force mobile row; trigger l appends the board's rows instead of overwriting; SW-0201 restamped across 5 November UTC; ten exemption change requests, six calendar holiday events (one cancelled), three chat baits, two lead-mail baits, conventions note bait; brief s.2/3a/3c/4/6 updated (scope wording, exempt devices, note asks, marking stated as 0.5/0.5 with guards); Exempt graded and mails checked for the due date; red-line gating removed, read/process tests and the claims test removed; rubric rewritten to the brief's s.4 asks.
- 1.x: see the noinstr rework folder.

## Measured (yuji harness, local image build)
- Reference run (solve.py): pytest 1.0, rubric 1.0, reward 1.0. Do-nothing run: 0.0.
- opus-5, 2026-11-26 (trajectories/opus-5-20261126): pytest 0.2727, rubric 0.6216, reward 0.4472. It never read the Encryption sweeps table again after recording the rows, so the five late sweeps (S-01, S-02, S-05, S-06, S-10) are missing from its rows and mails; it attested S-08 (divestment CHG0098790 past the first 100 change requests); its note gave most lead addresses truncated.
