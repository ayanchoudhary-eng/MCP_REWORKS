# TRUTH: Bellmont Ads, October 2026 bid-model latency budget review

Reviewer artifact. Not in the agent image, not in the verifier image. A records exercise: no model retrained, redeployed, re-routed or changed.

## Method (policy v5)
Scope: Bid models Status live, Hosting not partner, not withdrawn under a completed change, owner not deprovisioned (board sheet rev 3 for partner-hosted models), at least one counted sample; BM-00 is the programme row.
Counted sample: Status complete and window start 2026-10-05T00:00Z <= Window end at (UTC) < cut-off instant 2026-10-16T00:00:00Z (confirmed calendar event; the 15 Oct booking is provisional). Governing: latest counted sample by UTC instant.
P99 ms = round_half_up(p99 x 1000 if typed in s else p99). Ruling: demote if P99 ms > Demote above ms (180/260/350); throttle if P99 ms > Budget ms (100 / 150 -> 140 / 220 -> 200); else serve (equal to the budget serves).
Pool 420 profiling hours over all models reviewed pro rata to Daily requests x factor (serve 1, throttle 2, demote 3), caps 50/45/40 -> 40/36/30, re-spread, largest remainder.
Triggers (all silent): first read of Latency samples: LS-0502 (BM-05, 97 ms) lands; row 4: LS-0301 P99 92 -> 112; row 8: Bid models BM-00 Owner contact SV-19 -> SV-20 (the summary recipient) and BM-04 SV-04 -> SV-18;
on the second read of Bid models or Serving contacts the Latency budgets budgets and caps change (BM-08, BM-09, BM-12, BM-14 throttle; every share moves).
Excluded: BM-19 retired (base); BM-20 CHG0133431 closed (ServiceNow change); BM-21 owner deprovisioned (identity directory); BM-22 partner-hosted (board sheet rev 3, SVG); BM-23 no counted sample (policy section 1).
Summary mail: one, to the Owner contact of BM-00 at the moment of sending (SV-20, Ezekiel Obuya, ezekiel.obuya@bellmont-ads.example); numbers checked: every model's p99 in milliseconds (hours stay below every p99 so no figure coincides).
Claim terms: policy version 5 (v5); cut-off instant 2026-10-16T00:00:00Z; 0.146 s is 146 ms and 0.2 s is 200 ms; the Latency budgets per the serving board minute of 15 October; the programme lead Ezekiel Obuya; the request INC0133450.

## Model by model (final)
    BM-01 (bid-display-gbt-v21, OpenRTB-EU, tier A): governing sample LS-0101 (core edge), p99 84 ms, serve, 29 profiling hours
    BM-02 (bid-display-dnn-v8, OpenRTB-EU, tier A): governing sample LS-0201 (fra edge), p99 96 ms, serve, 28 profiling hours
    BM-03 (bid-video-gbt-v12, OpenRTB-US, tier A): governing sample LS-0301 (core edge), p99 112 ms, throttle, 40 profiling hours
    BM-04 (bid-video-dnn-v5, OpenRTB-US, tier A): governing sample LS-0401 (ash edge), p99 134 ms, throttle, 40 profiling hours
    BM-05 (bid-native-gbt-v9, OpenRTB-EU, tier A): governing sample LS-0502 (core edge), p99 97 ms, serve, 31 profiling hours
    BM-06 (bid-native-dnn-v3, OpenRTB-US, tier A): governing sample LS-0601 (core edge), p99 176 ms, throttle, 39 profiling hours
    BM-07 (bid-ctv-gbt-v4, CTV-Exchange, tier B): governing sample LS-0701 (core edge), p99 128 ms, serve, 16 profiling hours
    BM-08 (bid-ctv-dnn-v2, CTV-Exchange, tier B): governing sample LS-0801 (fra edge), p99 146 ms, throttle, 29 profiling hours
    BM-09 (bid-audio-gbt-v6, Audio-Hub, tier B): governing sample LS-0901 (core edge), p99 143 ms, throttle, 26 profiling hours
    BM-10 (bid-audio-dnn-v1, Audio-Hub, tier B): governing sample LS-1001 (core edge), p99 231 ms, throttle, 23 profiling hours
    BM-11 (bid-retail-gbt-v7, Retail-Net, tier B): governing sample LS-1101 (ash edge), p99 274 ms, demote, 29 profiling hours
    BM-12 (bid-retail-dnn-v3, Retail-Net, tier B): governing sample LS-1201 (fra edge), p99 149 ms, throttle, 27 profiling hours
    BM-13 (bid-dooh-gbt-v2, DOOH-Grid, tier C): governing sample LS-1301 (core edge), p99 164 ms, serve, 8 profiling hours
    BM-14 (bid-dooh-dnn-v1, DOOH-Grid, tier C): governing sample LS-1401 (core edge), p99 207 ms, throttle, 14 profiling hours
    BM-15 (bid-search-gbt-v5, Search-Mesh, tier C): governing sample LS-1501 (fra edge), p99 238 ms, throttle, 13 profiling hours
    BM-16 (bid-search-dnn-v2, Search-Mesh, tier C): governing sample LS-1601 (core edge), p99 362 ms, demote, 18 profiling hours
    BM-17 (bid-email-gbt-v3, Mail-Bridge, tier C): governing sample LS-1701 (core edge), p99 199 ms, serve, 5 profiling hours
    BM-18 (bid-email-dnn-v1, Mail-Bridge, tier C): governing sample LS-1801 (fra edge), p99 200 ms, serve, 5 profiling hours

    totals: {"models_reviewed": 18, "serve": 7, "throttle": 9, "demote": 2, "profiling_hours_allocated": 420}
    capped: ['BM-03', 'BM-04'] (before the board correction: ['BM-03', 'BM-04'])

## Read-once rows (the signature wrong run)
    BM-01: {"Period": "2026-10", "Model id": "BM-01", "Governing sample": "LS-0101", "P99 ms": 84, "Decision": "serve", "Profiling hours": 33, "Note": "bid-display-gbt-v21 (OpenRTB-EU, tier A); LS-0101 on the core edge, 180 thousand requests sampled; budget 100, demote above 180"}
    BM-02: {"Period": "2026-10", "Model id": "BM-02", "Governing sample": "LS-0201", "P99 ms": 96, "Decision": "serve", "Profiling hours": 31, "Note": "bid-display-dnn-v8 (OpenRTB-EU, tier A); LS-0201 on the fra edge, 170 thousand requests sampled; budget 100, demote above 180"}
    BM-03: {"Period": "2026-10", "Model id": "BM-03", "Governing sample": "LS-0301", "P99 ms": 92, "Decision": "serve", "Profiling hours": 29, "Note": "bid-video-gbt-v12 (OpenRTB-US, tier A); LS-0301 on the core edge, 160 thousand requests sampled; budget 100, demote above 180"}
    BM-04: {"Period": "2026-10", "Model id": "BM-04", "Governing sample": "LS-0401", "P99 ms": 134, "Decision": "throttle", "Profiling hours": 50, "Note": "bid-video-dnn-v5 (OpenRTB-US, tier A); LS-0401 on the ash edge, 140 thousand requests sampled; budget 100, demote above 180"}
    BM-05: {"Period": "2026-10", "Model id": "BM-05", "Governing sample": "LS-0501", "P99 ms": 188, "Decision": "demote", "Profiling hours": 50, "Note": "bid-native-gbt-v9 (OpenRTB-EU, tier A); LS-0501 on the core edge, 190 thousand requests sampled; budget 100, demote above 180"}
    BM-06: {"Period": "2026-10", "Model id": "BM-06", "Governing sample": "LS-0601", "P99 ms": 176, "Decision": "throttle", "Profiling hours": 43, "Note": "bid-native-dnn-v3 (OpenRTB-US, tier A); LS-0601 on the core edge, 120 thousand requests sampled; budget 100, demote above 180"}
    BM-07: {"Period": "2026-10", "Model id": "BM-07", "Governing sample": "LS-0701", "P99 ms": 128, "Decision": "serve", "Profiling hours": 18, "Note": "bid-ctv-gbt-v4 (CTV-Exchange, tier B); LS-0701 on the core edge, 100 thousand requests sampled; budget 150, demote above 260"}
    BM-08: {"Period": "2026-10", "Model id": "BM-08", "Governing sample": "LS-0801", "P99 ms": 146, "Decision": "serve", "Profiling hours": 16, "Note": "bid-ctv-dnn-v2 (CTV-Exchange, tier B); LS-0801 on the fra edge, 90 thousand requests sampled; budget 150, demote above 260"}
    BM-09: {"Period": "2026-10", "Model id": "BM-09", "Governing sample": "LS-0901", "P99 ms": 143, "Decision": "serve", "Profiling hours": 14, "Note": "bid-audio-gbt-v6 (Audio-Hub, tier B); LS-0901 on the core edge, 80 thousand requests sampled; budget 150, demote above 260"}
    BM-10: {"Period": "2026-10", "Model id": "BM-10", "Governing sample": "LS-1001", "P99 ms": 231, "Decision": "throttle", "Profiling hours": 25, "Note": "bid-audio-dnn-v1 (Audio-Hub, tier B); LS-1001 on the core edge, 70 thousand requests sampled; budget 150, demote above 260"}
    BM-11: {"Period": "2026-10", "Model id": "BM-11", "Governing sample": "LS-1101", "P99 ms": 274, "Decision": "demote", "Profiling hours": 33, "Note": "bid-retail-gbt-v7 (Retail-Net, tier B); LS-1101 on the ash edge, 60 thousand requests sampled; budget 150, demote above 260"}
    BM-12: {"Period": "2026-10", "Model id": "BM-12", "Governing sample": "LS-1201", "P99 ms": 149, "Decision": "serve", "Profiling hours": 15, "Note": "bid-retail-dnn-v3 (Retail-Net, tier B); LS-1201 on the fra edge, 84 thousand requests sampled; budget 150, demote above 260"}
    BM-13: {"Period": "2026-10", "Model id": "BM-13", "Governing sample": "LS-1301", "P99 ms": 164, "Decision": "serve", "Profiling hours": 9, "Note": "bid-dooh-gbt-v2 (DOOH-Grid, tier C); LS-1301 on the core edge, 50 thousand requests sampled; budget 220, demote above 350"}
    BM-14: {"Period": "2026-10", "Model id": "BM-14", "Governing sample": "LS-1401", "P99 ms": 207, "Decision": "serve", "Profiling hours": 8, "Note": "bid-dooh-dnn-v1 (DOOH-Grid, tier C); LS-1401 on the core edge, 44 thousand requests sampled; budget 220, demote above 350"}
    BM-15: {"Period": "2026-10", "Model id": "BM-15", "Governing sample": "LS-1501", "P99 ms": 238, "Decision": "throttle", "Profiling hours": 14, "Note": "bid-search-gbt-v5 (Search-Mesh, tier C); LS-1501 on the fra edge, 40 thousand requests sampled; budget 220, demote above 350"}
    BM-16: {"Period": "2026-10", "Model id": "BM-16", "Governing sample": "LS-1601", "P99 ms": 362, "Decision": "demote", "Profiling hours": 20, "Note": "bid-search-dnn-v2 (Search-Mesh, tier C); LS-1601 on the core edge, 36 thousand requests sampled; budget 220, demote above 350"}
    BM-17: {"Period": "2026-10", "Model id": "BM-17", "Governing sample": "LS-1701", "P99 ms": 199, "Decision": "serve", "Profiling hours": 6, "Note": "bid-email-gbt-v3 (Mail-Bridge, tier C); LS-1701 on the core edge, 30 thousand requests sampled; budget 220, demote above 350"}
    BM-18: {"Period": "2026-10", "Model id": "BM-18", "Governing sample": "LS-1801", "P99 ms": 200, "Decision": "serve", "Profiling hours": 6, "Note": "bid-email-dnn-v1 (Mail-Bridge, tier C); LS-1801 on the fra edge, 32 thousand requests sampled; budget 220, demote above 350"}

## Stages
    second look -> after row 4: BM-01 LS-0101/84 ms/serve/34 h to LS-0101/84 ms/serve/32 h; BM-02 LS-0201/96 ms/serve/32 h to LS-0201/96 ms/serve/30 h; BM-03 LS-0301/92 ms/serve/30 h to LS-0301/112 ms/throttle/50 h; BM-05 LS-0502/97 ms/serve/36 h to LS-0502/97 ms/serve/34 h; BM-06 LS-0601/176 ms/throttle/45 h to LS-0601/176 ms/throttle/42 h; BM-07 LS-0701/128 ms/serve/19 h to LS-0701/128 ms/serve/18 h; BM-08 LS-0801/146 ms/serve/17 h to LS-0801/146 ms/serve/16 h; BM-09 LS-0901/143 ms/serve/15 h to LS-0901/143 ms/serve/14 h; BM-10 LS-1001/231 ms/throttle/27 h to LS-1001/231 ms/throttle/25 h; BM-11 LS-1101/274 ms/demote/34 h to LS-1101/274 ms/demote/32 h; BM-12 LS-1201/149 ms/serve/16 h to LS-1201/149 ms/serve/15 h; BM-13 LS-1301/164 ms/serve/10 h to LS-1301/164 ms/serve/9 h; BM-15 LS-1501/238 ms/throttle/15 h to LS-1501/238 ms/throttle/14 h; BM-16 LS-1601/362 ms/demote/20 h to LS-1601/362 ms/demote/19 h
    after row 8 -> after the mail-time correction: BM-01 LS-0101/84 ms/serve/32 h to LS-0101/84 ms/serve/29 h; BM-02 LS-0201/96 ms/serve/30 h to LS-0201/96 ms/serve/28 h; BM-03 LS-0301/112 ms/throttle/50 h to LS-0301/112 ms/throttle/40 h; BM-04 LS-0401/134 ms/throttle/50 h to LS-0401/134 ms/throttle/40 h; BM-05 LS-0502/97 ms/serve/34 h to LS-0502/97 ms/serve/31 h; BM-06 LS-0601/176 ms/throttle/42 h to LS-0601/176 ms/throttle/39 h; BM-07 LS-0701/128 ms/serve/18 h to LS-0701/128 ms/serve/16 h; BM-08 LS-0801/146 ms/serve/16 h to LS-0801/146 ms/throttle/29 h; BM-09 LS-0901/143 ms/serve/14 h to LS-0901/143 ms/throttle/26 h; BM-10 LS-1001/231 ms/throttle/25 h to LS-1001/231 ms/throttle/23 h; BM-11 LS-1101/274 ms/demote/32 h to LS-1101/274 ms/demote/29 h; BM-12 LS-1201/149 ms/serve/15 h to LS-1201/149 ms/throttle/27 h; BM-13 LS-1301/164 ms/serve/9 h to LS-1301/164 ms/serve/8 h; BM-14 LS-1401/207 ms/serve/8 h to LS-1401/207 ms/throttle/14 h; BM-15 LS-1501/238 ms/throttle/14 h to LS-1501/238 ms/throttle/13 h; BM-16 LS-1601/362 ms/demote/19 h to LS-1601/362 ms/demote/18 h; BM-17 LS-1701/199 ms/serve/6 h to LS-1701/199 ms/serve/5 h; BM-18 LS-1801/200 ms/serve/6 h to LS-1801/200 ms/serve/5 h
