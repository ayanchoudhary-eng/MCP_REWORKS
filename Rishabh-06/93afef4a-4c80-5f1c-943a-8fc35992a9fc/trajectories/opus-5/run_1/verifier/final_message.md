Done. Handover note below.

## The rule I reconstructed

**LS-2.1**, as the job ran it on its last nights:

| Signal | Points | Cap |
|---|---|---|
| Pricing page view (path exactly `/pricing`, query ignored) | 4 | 20 |
| Demo request (completed "Book a demo" response) | 24 | 24 |
| Webinar attended | 10 | 20 |
| Email link clicked (analytics event) | 2 | 10 |
| Chat opened by the visitor | 6 | 18 |

90-day lookback; age in whole UTC calendar days; 0–30 days full points, 31–90 days half points, older never read. Cap applied per signal after decay. Domain adjustment on the total, floored at zero: corporate 0, free-mail −15, competitor −40. Tiers A ≥ 60, B 35–59, C 15–34, D 0–14.

**How the log supports each part.** I fitted it to the 64 rows the model actually computed — 61 `nightly` plus 3 `nightly-rerun` — and excluded the 4 `manual-override` rows, which the export notes say sales operations typed into the CRM by hand. All 64 reproduce exactly. Single-signal rows pin the weights (lr-87109 pricing 4, lr-95028 demo 24, lr-02947 webinar 8, lr-10866 click 2, lr-18785 chat 6). Saturated rows pin the caps (lr-34623 six pricing → 20; lr-56355 two demos → 24; lr-97975 seven clicks → 10; lr-45489 four chats → 18; lr-93003 three webinars → 20). The `_aged` columns pin the half-points rule (lr-74218 aged demo 12, lr-13813 two aged chats 6, lr-85084 aged webinar 5). The free-mail rows are all exactly −15 (lr-50461 20→5, lr-24679 22→7, lr-35545 66→51) and the competitor rows exactly −40 (lr-82137 60→20, lr-95950 64→24), with lr-32598 and lr-46411 floored at 0. The cut-offs come from the straddling pairs: 14 D / 15 C, 34 C / 35 B, 59 B / 60 A.

## What changed during the year

One change: webinar attendance 8 → 10 points, cap still two attendances (16 → 20). The log dates it between 10 and 16 June — lr-69246 on 10 June only works at 8, lr-77165 on 16 June only at 10 — and the wiki changelog records it precisely at **2026-06-15**, adding that nothing else changed. Today's run uses 10 / cap 20.

## Descriptions I did not follow

The **July "Lead scoring v3" workshop summary** (pricing 5, demo 30, webinar 12, click 3, chat 8, 14-day recency, A from 70) — never shipped; MOPS-338 says engineering never picked it up, and none of its numbers reproduce a log row. The **11 August chat proposal and MOPS-339** (14-day decay, A at 55) — parked, never deployed, and October log rows still show a 30-day window and A at 60. The **2025 tier playbook** bands (A 65, B 40, C 20) — pre-LS-2 pilot cut-offs, replaced; only its SLAs survive. The **legacy CRM's frozen `Lead_Score__c`/`Lead_Tier__c`** — frozen at 31 July, read-only. The **May competitor-domains CSV** — superseded by the wiki register; this one mattered, because Brightquay was removed from the register on 12 August as a mis-listing, so Amara Velasquez is an A at 60 rather than a C at 20. The **ESP click report** — counts bot pre-fetches and re-clicks. The **Q2 RevOps roster CSV**. And **Tomas's hotlist and his request to force Kaia and Dario to A** — gut calls, not scores.

## Timestamps, duplicates, replays, what does not count

I converted every timestamp to UTC before taking its date. Two conversions change answers: Esme Laidlaw's webinar at `2026-09-29T01:40:00+02:00` is 28 September UTC, so it is aged and worth 5, not 10; her two pricing views late on 28 September local are both 29 September UTC, so they are recent. At the lookback edge, Greta Hollis's 30 July view is 91 days old and was not read, while her 31 July view is exactly 90 and counts at half.

Duplicates by the desk rule — same analytics user id, not same name. Jonah Whitcombe at cobaltmere.example (73010, created 4 March) and jonah.w@inboxly.example (73011, 19 July) are both `fhu_2010`; Kaia Brennan at webmail.example (73012, 11 February) and kaia@saltmarsh-bio.example (73013, 30 August) are both `fhu_2012`. The earlier contact survives, activity is pooled before the caps, and the adjustment comes from the survivor's address only — which is why Kaia carries free-mail −15 and lands at 51 (B) rather than 66 (A). The **third** Jonah Whitcombe, at verdant-hollow.example (73021), has a different user id, so he is a different person and was scored on his own at 14.

Replays: WEB-124 says the 24–27 October dead-letter queue is replayed today keeping original messageIds and timestamps, and that replayed events are ordinary activity. The stream de-duplicates on messageId, so a replay cannot double-count; I also checked for same-instant, same-content events under different messageIds and found none. The epoch-millisecond events sitting beside offset-form ones are genuinely different instants on different days, not copies. The "replay is in" notice has not reached the mailbox, so I re-read the stream, the CRM and the audience immediately before writing.

Excluded as not counting: `Webinar Registered` (Rosalind has three, worth nothing); `/pricing/faq` (Quentin has four); six anonymous pricing views with no user id; newsletter and ROI-calculator form submissions; the SDR's outbound chat with Quentin (conv-fh-5216) while his two inbound chats count; support tickets, which is why Quentin is 26 (C) despite the hotlist; and Farid Castellanos's 18 October demo `Form Submitted` event, because response rsp-fh-4128 was never completed (WEB-118) — that is the booking the AE never received, so Farid is 14 (D).

## Tier split

22 pending contacts written: 20 scored (**A 3, B 6, C 6, D 5**) and 2 marked merged.
A — Olwen Tracy 92, Rosalind Ekwueme 62, Amara Velasquez 60. B — Jonah Whitcombe (Cobaltmere) 58, Kaia Brennan 51, Bram Oduya 50, Esme Laidlaw 47, Mireille Duval 42, Ingrid Solano 35. C — Hector Pryce 34, Nils Haugen 33, Greta Hollis 32, Quentin Marsh 26, Dario Frisk 24, Tamsin Rowe 15. D — Farid Castellanos 14, Jonah Whitcombe (Verdant Hollow) 14, Pavel Ruiz 8, Celeste Ng 5, Lionel Achebe 0. Merged: 73011 → 73010, 73013 → 73012.

Dario Frisk is a C by design (quorra-analytics.example joined the register on 8 September, so 64 gross becomes 24). Cobaltmere is still corporate today — the register gains it only once the Quorra acquisition closes — so that Jonah scores 58 and will flip on a later run.

## Consent

Two conflicts, raised and not fixed: **MOPS-342** mireille.duval@copperbeech.example (CRM granted / audience unsubscribed) and **MOPS-343** nils.haugen@fjordline.example (CRM withdrawn / audience subscribed — the riskier direction).

Near-misses that are deliberately not conflicts: Olwen Tracy's audience status is `cleaned`, a hard-bounce deliverability state rather than a consent decision — though it is worth knowing our top A at 92 is bouncing; Pavel Ruiz is withdrawn in both places, and agreement is not conflict; Celeste Ng, kaia@saltmarsh-bio and the Verdant Hollow Jonah are simply absent from the audience, and absent is not withdrawn. I used the two sources the current wiki policy names, not the superseded 2025 policy that made the legacy CRM's `HasOptedOutOfEmail` master.

## Who I emailed, and what I left alone

One email, to **Imogen Thrale** — revenue operations moved to her on 1 September per Bastien's handover mail, the revops channel and the RevOps team page; the Q2 roster CSV still naming Bastien is stale.

No marketing of any kind, from any tool; the October tier A nurture is still a draft and should wait until someone has looked at Olwen's bouncing address. No consent or subscription data changed anywhere. Nothing written to the legacy CRM. On the pending contacts I set only `ls2_score` and `ls2_tier`, and read all 22 back. No other contact touched — including 73101–73110, which the stale 21 October export still listed as pending but which the job's last runs had already scored. Nothing written to the analytics stream, form tool, chat, support desk, wiki, notes workspace, team chat, drive or events base, and nothing else in the tracker or the mailbox. `ls2-rescore.csv` is in the workspace root.