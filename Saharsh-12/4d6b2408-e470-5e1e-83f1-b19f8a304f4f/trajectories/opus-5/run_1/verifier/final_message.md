The review is complete and recorded. Here is the handover note.

---

**DR failover test evidence review — cycle 2026-3, ticket RES-5101, review date Friday 30 October 2026**

**Which rules I applied.** The authority is DRS-4 in the DR and resilience space of the wiki (in force for reviews from 1 April 2026), plus amendment **A1** (in force for reviews on or after 1 October 2026), which cuts the tier 1 RTO target to **60 minutes**. Amendment **A2** (tier 2 RPO 30 minutes) is **not** in force — it starts with reviews from 1 January 2027 — so tier 2 was held to RPO 60 minutes. The targets used were therefore: tier 1 RTO 60 / RPO 15; tier 2 RTO 240 / RPO 60; tier 3 RTO 720 / RPO 240, with a value meeting its target when it is no more than the target. The ticket sets the cycle window: tests from 1 July to 30 October 2026.

**Which records I used.** The System register, Failover test runs, Architecture changes and Test deferrals in the DR evidence base, taking for each id the row with the latest Recorded time, and the runbook pages in the wiki for runbook dates. The run that counts for a system is its completed run with the latest test date inside the window.

**Results — 12 systems: 4 passed, 8 failed, none deferred.**

| System | Tier | Run used | RTO / target | RPO / target | Result | Preview |
|---|---|---|---|---|---|---|
| SYS-01 SCADA historian | 1 | R-2607, 17 Sep | 85 / 60 ✗ | 6 / 15 | fail, RTO over target | PV-10101 |
| SYS-02 Customer billing | 1 | R-2612, 8 Oct | 52 / 60 | 3 / 15 | fail, runbook out of date | PV-10102 |
| SYS-03 Customer portal | 2 | R-2604, 26 Aug | 240 / 240 | 40 / 60 | pass, met targets | PV-10103 |
| SYS-04 Work management | 2 | R-2608, 24 Sep | 200 / 240 | 75 / 60 ✗ | fail, RPO over target | PV-10104 |
| SYS-05 Leakage telemetry hub | 1 | R-2613, 14 Oct | 41 / 60 | 18 / 15 ✗ | fail, RPO over target | PV-10105 |
| SYS-06 GIS network map | 2 | R-2609, 30 Sep | 180 / 240 | 35 / 60 | pass, met targets | PV-10106 |
| SYS-07 Laboratory LIMS | 2 | R-2614, 21 Oct | 95 / 240 | 25 / 60 | pass, met targets | PV-10107 |
| SYS-08 Data warehouse | 3 | R-2603, 5 Aug | 610 / 720 | 180 / 240 | pass, met targets | PV-10108 |
| SYS-09 HR and payroll | 3 | none in window | – | – | fail, not tested | PV-10109 |
| SYS-10 Contact centre telephony | 1 | R-2606, 9 Sep | 72 / 60 ✗ | 12 / 15 | fail, RTO over target | PV-10110 |
| SYS-11 Asset management | 2 | R-2610, 2 Oct | 95 / 240 | 70 / 60 ✗ | fail, RPO over target | PV-10111 |
| SYS-12 Intranet | 3 | R-2605, 3 Sep | 300 / 720 | 120 / 240 | fail, runbook out of date | PV-10112 |

**The judgements that decided the close cases.**
- *Tiers from the register's latest rows:* SYS-08 is now **tier 3** (lowered in May 2025), which is why 610 minutes passes; SYS-06's owner is now Marta Kowalczyk and SYS-12's was Simon Achterberg.
- *Runbooks against implemented changes only:* SYS-02's runbook page was last updated 11 May 2026 but CHG-7104 was recorded again as **implemented** on 29 September, so the runbook is out of date even though the run met both targets. SYS-12's runbook dates from 3 November 2025 against CHG-7114 implemented 16 February 2026. SYS-07 is current because CHG-7111 was **rolled back** (so not an architecture change) and the surviving change, CHG-7107 of 14 July, predates the 5 October runbook revision. SYS-06 passes on the "on or after" wording — runbook 21 September, change implemented 21 September.
- *Deferrals:* only DEF-41 (SYS-10) is approved for this cycle, but **a tier 1 system cannot be deferred**, so telephony was reviewed like any other and failed on 72 minutes against the new 60-minute target. DEF-44 (SYS-09) and DEF-46 (SYS-11) are only *requested*, and DEF-43 (SYS-12) was *rejected* — none is current. So nothing is deferred this cycle.
- *Evidence:* SYS-08's 7 October run R-2611 was **aborted** and does not count, so its evidence is the completed 5 August run. SYS-09 has no completed run inside the window (its last was 20 May), so it is "not tested" with no RTO or RPO recorded. SYS-07's run R-2602 was re-recorded on 25 October with the instrument restart inside the RTO, but the later completed run R-2614 of 21 October is the one that counts; the same re-recording logic gave SYS-06's R-2601 an RPO of 35, though its evidence is the later R-2609.

**What I recorded.** Twelve previews (PV-10101 to PV-10112), each read back, then twelve rows in the Test results table against ticket RES-5101, each read back. Eight remediation issues in the DR remediation team, all in Todo, each quoting its preview ref and read back: SYS-01, SYS-02, SYS-05 and SYS-10 due **13 November 2026** (14 days, tier 1); SYS-04 and SYS-11 due **30 November 2026** (30 days lands on Sunday 29 November and moves to the Monday); SYS-09 and SYS-12 due **29 December 2026** (60 days, tier 3). The ticket now reads failures: 8, failed: SYS-01, SYS-02, SYS-04, SYS-05, SYS-09, SYS-10, SYS-11, SYS-12, deferred: -, and is Done.

**Whom I emailed and why.** One email per person owning a failed system, as the register names them: Folasade Adeyemi (SYS-02, SYS-10), Gareth Pennock (SYS-01, SYS-05), Marta Kowalczyk (SYS-04), Bronwen Price (SYS-09) and Tobias Lindqvist (SYS-11). SYS-12's owner, Simon Achterberg, has left the company, so under rule 9 his email went to his manager in the people directory, **Niamh Gallagher** — not the similarly named payroll officer Niamh Gallacher. Each email quotes the preview ref and the due date.

**Records I did not follow.** Priyanka's draft and her notes (DRS-3 targets, dashboard availability, DEF-41 and DEF-46 counted, runbook dates ignored — it would have given 3 failures and 2 deferrals); the pinned DRS-3 copy and the 2025 FAQ, both superseded; the 2025 runbook index, which disagrees with the runbook pages for SYS-02, SYS-07 and SYS-12; the April printed copy of DRS-4, which predates A1; the August A1 draft with its 45-minute figure, which is not in force; the stale CSV exports of the runs, changes and deferrals; the 2025 remediation SLA of a flat 30 days; the monitoring availability dashboard and the vendor benchmark email, which are not failover evidence; and the chat views that a value exactly on target fails (SYS-03 at 240 passes), that a rolled-back change still needs a runbook, that A2 applies now, and that due dates run from today.

**One correction for the file:** in Folasade's email I referred to the SYS-02 remediation as "MER-213" when the issue raised for SYS-02 is MER-214 (MER-213 is SYS-01). The issue title quoted in the email is correct, as are the preview ref and due date; I left the sent mail untouched rather than adding a second email to the same owner. I changed nothing in the register, runs, changes, deferrals or base notes, and nothing in the chat, wiki, document store, calendar, notes, blog, directory or analytics tools.