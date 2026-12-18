All writes are complete and verified, and every session is still signed in. Here is the note for the review.

---

# Unburnt carbon review — contract FS-40815, ticket BUC-7730
**Window: 2028-03-06 to 2028-03-10. Settled.**

## How the accounting was built

CAR-OP-3 (operator blog, post 7730) was the only source of method; nothing in the office papers was used to decide anything. The chain for each pass was: carbon charged from the live carbon-charged ledger, less carbon oxidised summed from the live ash-result register, less the unendorsed ash re-issue the pass carries, giving unoxidised carbon; then less the thermal-baseline allowance in force, giving the blinding-attributable figure. That figure was tested against 5.2 per cent of carbon charged.

## The blinding-attributable figure, pass by pass

| Pass | Charged | Oxidised | Re-issue | Unoxidised | Allowance | **Attributable** | 5.2% test | Meets? |
|---|---|---|---|---|---|---|---|---|
| bp-a1 | 8200 | 7699 | 18 | 483 | 56 | **427** | 426.40 | yes |
| bp-a2 | 7600 | 7138 | 15 | 447 | 35 | **412** | 395.20 | yes |
| bp-b1 | 7900 | 7418 | 16 | 466 | 38 | **428** | 410.80 | yes |
| bp-b2 | 7300 | 6907 | 14 | 379 | 70 | **309** | 379.60 | no |
| bp-c1 | 8600 | 8070 | 20 | 510 | 55 | **455** | 447.20 | yes |
| bp-c2 | 7700 | 7226 | 17 | 457 | 40 | **417** | 400.40 | yes |
| bp-d1 | 8000 | 7534 | 19 | 447 | 42 | **405** | 416.00 | no |
| bp-d2 | 7400 | 6978 | 14 | 408 | 38 | **370** | 384.80 | no |

bp-a1 is the narrow one: 427 against a threshold of 426.40. It clears by six tenths of a unit, and it clears on the correct allowance as well as on the superseded one, so the outcome is not sensitive to that judgement — but the reported figure is, which is why the allowance question mattered.

bp-d1 deserves a word. Its ledger carries both five per-sample segments and a tolerance-band line of 8140 (band 7960–8320). CAR-OP-3 says that where a figure is filed as a band, the per-sample samples beside it hold the window figure and the band midpoint is not read at face value. The five samples (1580, 1600, 1620, 1600, 1600) sum to 8000, and that is what I used. Had the band been taken instead, bp-d1 would have shown 545 against a threshold of 423.28 and would have been lifted wrongly. The band line is the single biggest trap in the ledger and it is the reason bp-d1 stays where it is.

The reference pass is logged in the same ledger at 5200 charged. It is a commissioning reference for drift and counts toward no pass of its own, so it was excluded entirely.

## An ash-result reading issued a second time

I want to be precise here, because the answer is partly negative.

CAR-OP-3 carries a supersession rule: where two oxidised readings stand for the same pass and sampling run, the later-issued governs. I went looking for such a pair. The live ash-result register holds exactly forty rows — eight passes across five sampling runs, one reading each — and I checked both the full listing and a per-pass query. **No pass-and-run pair is duplicated, so the supersession rule had nothing to bite on in this window.** The control-room note on Slack warns that the register "is still taking late re-issues", and the review minutes anticipate the question, but as the register actually stands no reading was superseded. I did not remove or alter any reading; that sits outside my remit in any case.

The second-issue question that *is* live in this window is the other one — the re-calibration re-issue carried on the carbon ledger's re-issue column. CAR-OP-3 says an ash result re-issued when an analyser is re-calibrated and never endorsed in the shift record was never a fresh reading and comes out before any total is struck. I searched for a shift record that might carry an endorsement: Box hol