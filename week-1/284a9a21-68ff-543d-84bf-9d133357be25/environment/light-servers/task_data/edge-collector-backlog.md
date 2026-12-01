# Edge collector backlog

cart-api and checkout-api, the checkout tier, ship their counters through the edge collector. The
collector buffers when the shared network link is busy: during an incident it can hold several minutes
of points and release them together later.

Released points are added to the minutes they belong to in the telemetry base. Until then, a held
minute shows only the points that got through, so its counts look lower than they will end up, and
nothing marks the minute as short. Do not fill a short minute with an estimate and do not treat a
minute as final because it has a value.

The collector team tracks backlog incidents separately; this page is only about what the per-minute
counts look like while points are held.

inventory-svc, payments-gw and search-api ship directly and are not affected by the backlog; their
minutes arrive within a minute.
