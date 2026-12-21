The review is complete. Handover note below.

---

## IAC-4103 — infrastructure drift review, week ending 30 October 2026

### Which rules I used
IAC-7 is the current standard (in force for review dates from 1 July 2026, replacing IAC-6). Of its two amendments, only **A1** applies: it is in force from 1 October 2026, so for a review date of 30 October it governs. **A2** (non-production stacks reported but not remediated) is in force only from 1 January 2027, so every stack was reviewed as written, including the sandbox and staging ones. The codify procedure is **IAC-3** (from 1 May 2026), which sets priority by environment.

### How I judged drift
A resource has drift when the **latest-recorded** Plan results row for that stack and resource shows Drift yes on an attribute the code manages. I took the latest row per stack-and-resource, which matters in three places: the Glue job on STK-05 and the Athena workgroup on STK-10 were each re-read after a bad first reading and the corrected rows show drift, while the WAF ACL on STK-03 came back into line on 29 October and so is not drift. Ignored attributes in the registry are not drift: `desired_count` on STK-02, and `tags.CostCentre` on STK-03 and STK-05. For STK-03 that leaves nothing at all. I also took the latest registry row per stack, which is why STK-09 is in the web change group rather than open-banking, and why STK-08's owner is Stuart Lomax rather than Mairead Gallagher.

### Every stack
| Stack | Decision | Reason | Drifted |
|---|---|---|---|
| STK-01 net-core-prod | none | no drift | 0 |
| STK-02 payments-api-prod | defer | change freeze | 4 |
| STK-03 mortgage-portal-prod | none | no drift | 0 |
| STK-04 savings-app-prod | revert | unrecorded drift | 5 |
| STK-05 data-warehouse-prod | codify | approved manual change | 4 |
| STK-06 identity-prod | revert | unrecorded drift | 6 |
| STK-07 branch-services-prod | revert | unrecorded drift | 2 |
| STK-08 statements-batch-prod | revert | unrecorded drift | 3 |
| STK-09 open-banking-gw-prod | revert | unrecorded drift | 3 |
| STK-10 analytics-sandbox | codify | approved manual change | 4 |
| STK-11 cards-staging | codify | approved manual change | 4 |

The five reverted stacks hold **19 drifted resources** between them. Each has an apply request carrying its revert preview ref, queued for the runner; I ran no plan and no apply myself.

### Approvals
A1 codifies a stack only when *every* drifted resource is covered by a manual change whose latest row is approved and whose Made-on to Codify-by window contains 30 October. Three stacks qualify: STK-05 (CHG-7655, codify by 5 November), STK-10 (CHG-7690, 13 November) and STK-11 (CHG-7702 and CHG-7709, 19 and 20 November). Three did not: **STK-08**'s CHG-7598 was approved but its codify-by date was 14 October, so it had lapsed by the review date; **STK-09**'s CHG-7611 was rejected by the CAB; **STK-06**'s CHG-7584 was withdrawn. A lapsed, rejected or withdrawn record covers nothing, so those stacks revert.

### Freezes
The Change freezes table in the base is the record. Only **CF-31** (payments, 26 October to 6 November, active) covers the review date, so STK-02 is deferred — no apply and no code change — and under rule 10 its owner is not told; it carries to IAC-4147. CF-28 (web) ended 23 October, CF-24 (branch) ended in September, CF-33 (data) does not begin until 2 November, CF-30 (cards) is cancelled, and CF-32 (network) is only a draft. A draft or cancelled freeze freezes nothing, so cards and network are not deferred.

### Code tasks
Three, all in the Infrastructure code team in the Todo state, priced by IAC-3 on environment: **MER-213** Codify drift: data-warehouse-prod (STK-05) at **High** because it is production; **MER-214** Codify drift: analytics-sandbox (STK-10) and **MER-215** Codify drift: cards-staging (STK-11) at **Medium** because sandbox and staging are not production.

### Who I emailed and why
Six people, one email each, covering all of their reverted and codified stacks: Amira Haddad (STK-04), Rebecca Ashdown (STK-06), Lucy Fairbairn (STK-09), Tomasz Nowak (STK-05 and STK-10), Kwame Mensah of cards and savings platform (STK-11), and Mairead Gallagher (STK-07, plus **STK-08** because the registry still names Stuart Lomax, who has left, so rule 10 sends it to his manager). Sunita Bhatt was not written to, because STK-02 is deferred.

### Records I chose not to follow
- **Joel's draft and the drift dashboard.** Rule 3 says the dashboard and the runners' summary exports are not evidence, and the dashboard counts ignored attributes. His draft reverted nine stacks, including STK-03, which has no drift, and STK-02, which is frozen.
- **Danny Rourke** on `desired_count` being drift: it is on STK-02's ignored list, so by rule 3 it is not — and in any case that stack is frozen. He also said codify-by dates are admin; A1 makes them the test of whether an approval is current, which is what put STK-08 into revert.
- **Siobhan Keane and the CHG-7760 draft** on drift corrections being standard changes exempt from the payments freeze: that was IAC-6 rule 3, which is superseded, and CHG-7760 has no CAB approval. Sunita's request to leave payments alone until 6 November matches what the standard requires anyway.
- **Gareth Lindsay** on CHG-7748 being "as good as approved": its latest row is *requested*, so it covers nothing. It would not have changed anything regardless — STK-01 has no drift rows at all this week.
- **Joel's "IAC-2 said every codify task is High"**: IAC-2 was replaced by IAC-3, which prices by environment, so two of the three tasks are Medium.
- **Joel's "A2 is as good as agreed"**: A2 is in force only from 1 January 2027, so the sandbox and staging stacks were fully reviewed and remediated.
- **Priya Raman** on the wiki's freeze list: that page is a September convenience copy and says so; it still shows CF-30 as a live cards freeze, which the table records as cancelled.
- **Amira Haddad's** request to leave the savings-app image tag alone: there is no change record for it at all, so A1 cannot codify it. I explained this in her email and invited a change record so it can be codified next week rather than quietly skipped.
- **INFRA-331** (AWS provider 5.74 normalising IAM policy JSON) is still in progress, so STK-06's six policy rows stand as recorded drift. The standard's only exemption is the registry's ignored-attributes list, and STK-06 has none. This is the decision most worth a second look from you: it is six resources whose differences are described as whitespace and key order, and once that provider upgrade lands they may stop reporting as drift. The standard as written gives me no way to discount them, so I reverted — but if you want a cosmetic-difference carve-out, that is an amendment to IAC-7, not a judgement call for a review.

### One thing to flag
When I wrote the four result lines into IAC-4103, the tracker's update call also overwrote the ticket's **summary** field. I noticed it on read-back and restored the original title, "Infrastructure drift review, week ending 30 October 2026". The ticket now reads correctly and is Done, but worth knowing the field is coupled that way.

I wrote only to the Drift previews, Drift decisions and Apply requests tables, the three new Infrastructure code issues, IAC-4103 and the six new emails. The stack registry, plan results, manual changes, change freezes and the base's notes are untouched, as is everything in the chat, wiki, document store, calendar, notes, blog and people directory.