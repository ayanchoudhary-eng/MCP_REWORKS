# LS-2 nightly scoring job - runbook (last revised 2026-08-02)

Schedule: 05:00 UTC daily. Scores every contact with activity in the lookback, writes `ls2_score`
(an integer, never negative) and `ls2_tier` (one letter) to the CRM contact.

Reading activity:

1. The job reads 90 days of activity before the scoring date. Anything older is ignored entirely.
2. Ages are counted in whole UTC calendar days: an event's age is the scoring date minus the UTC
   date on which the event happened. Convert every timestamp to UTC before taking its date.
3. An event is inside the decay window when its age is 30 days or less; it then counts in full.
   Events aged 31 to 90 days count at half their points.
4. Points per event and the cap per signal are applied per signal, after the decay; a signal's
   points never exceed its cap. The domain adjustment is applied to the total, and the result is
   never below zero.
5. Tiers are fixed score bands A, B, C and D, highest first.

Identity: activity is attributed through the analytics stream's identify calls (user id to email);
duplicate CRM contacts are merged by the desk's merge rule before scoring.

Config: weights, caps, the domain adjustments and the tier cut-offs are in the job's config file in
the job repository (not on the wiki). On-call: marketing operations.
