# Reading the per-minute counts

The observability team keeps two counters per service, one value per minute: requests (all requests)
and errors (requests that returned 5xx). They sit in the Per-minute counts table of the Storefront
telemetry base, one row per minute stamped with the start of the minute in UTC, with a request and an
error column for every storefront service. The metrics service's own query screen does not hold
these series.

A minute with no value means the collector has not delivered it yet, not that the minute was clean.

The war-room dashboard's five-minute rollup widget averages minutes together and hides single bad
minutes. It is fine for a glance during the call and not for a recovery decision.

Request counts vary from minute to minute, so the error rate has to be worked out per minute from the
two counters; a fixed denominator gives the wrong answer near the threshold.
