# Wagon planning standard, edition 3

SUPERSEDED. Edition 4 replaced this standard in full on 2 November 2026. Kept for audit only.

Tannerford Rail Freight, Planning Office. In force 6 January 2025 to 1 November 2026.

## Allocation
1. Consignments are allocated in booking order (earliest booked_at first), whatever the customer's priority.
2. A consignment takes the first path to its destination in its window with room; where none has room, it is split across paths in its window.
3. Wagons needed are the declared weight divided by the class payload, rounded to the nearest whole wagon.
4. Wagons may be taken from any depot; a wagon is available unless its status says otherwise.

## Hold codes
HOLD-PATH (no path room), HOLD-WAG (no wagons), CXL (cancelled).
