# Training example: applying the planning standard

Tannerford Rail Freight, Planning Office. Prepared for new planners, November 2026. **The figures are invented for training. None of the
bookings, wagons or paths below exists; do not use them for a real plan.**

The example follows edition 4 of the wagon planning standard, step by step, for one invented destination served by one invented wagon
class.

## The invented week
- Wagon class "Q": payload 50.0 t. Twelve Q wagons on the fleet register, numbered Q01 to Q12, all at Hexley and in service on the
  register. The exam log has a "Stopped" entry for Q03 made this morning, and no later entry for it.
- Two paths to the destination: Path A on Monday at 06:00 and Path B on Wednesday at 06:00. Both take 5 wagons and both are Active. No
  possession affects them.
- Five bookings:

| Booking | Priority | Booked | Weight (t) | Window |
|---|---|---|---|---|
| Booking 1 | 1 | Monday 2 Nov, 09:00 | 150.0 | Mon to Wed |
| Booking 2 | 2 | Sunday 1 Nov, 11:30 | 120.0 | Mon only |
| Booking 3 | 1 | Tuesday 3 Nov, 14:00 | 200.0 | Mon to Wed |
| Booking 4 | 2 | Wednesday 4 Nov, 10:15 | 150.0 | Mon to Wed |
| Booking 5 | 3 | Thursday 5 Nov, 16:45 | 50.0 | Mon to Wed |

## Step 1: the order
Priority first, then the time of booking. The order is Booking 1, Booking 3 (both priority 1, Booking 1 booked earlier), then Booking 2
and Booking 4 (priority 2, Booking 2 booked earlier), then Booking 5. Booking 2 was booked before anyone else, but that does not put it
ahead of a priority 1 booking.

## Step 2: wagons needed
Weight divided by payload, rounded up to a whole wagon: Booking 1 needs 3 (150.0 / 50.0), Booking 2 needs 3 (2.4 rounds up to 3),
Booking 3 needs 4, Booking 4 needs 3 and Booking 5 needs 1.

## Step 3: serviceable wagons
Q03 is stopped by the exam log entry, whatever the register says, so the serviceable wagons are Q01, Q02 and Q04 to Q12: eleven in all.

## Step 4: allocating
- **Booking 1** (3 wagons): Path A has room for 5, so it travels whole on Path A with Q01, Q02 and Q04. Path A now has room for 2.
- **Booking 3** (4 wagons): Path A has room for 2 only; Path B has room for 5. It travels whole on Path B with Q05 to Q08. Path B now has
  room for 1.
- **Booking 2** (3 wagons, Monday only): the only path it may use is Path A, with room for 2. It cannot travel whole. It can be split
  only if its customer agrees and the room on its paths covers all its wagons; the room is 2, so even an agreed split would not help.
  It is held PATH-FULL.
- **Booking 4** (3 wagons): neither path has room for 3. On the first pass it is held PATH-FULL and, being priority 2, its customer is
  asked through the portal whether it may travel split. In this example the customer agrees. Applied at its own place in the order, it
  travels in parts: 2 wagons on Path A (Q09 and Q10, the lowest of its wagons, on the first part) and 1 on Path B (Q11). Both paths are
  now full.
- **Booking 5** (1 wagon, spot): no path has room, and a spot booking is never split. It is held PATH-FULL.

## The result
| Booking | Decision | Paths | Wagons | Hold code |
|---|---|---|---|---|
| Booking 1 | Allocate | Path A | Q01, Q02, Q04 | |
| Booking 2 | Hold | | | PATH-FULL |
| Booking 3 | Allocate | Path B | Q05, Q06, Q07, Q08 | |
| Booking 4 | Allocate | Path A, Path B | Q09, Q10, Q11 | |
| Booking 5 | Hold | | | PATH-FULL |

One wagon, Q12, is left over.

## Two codes the example does not show
- **NO-WAGONS**: had only two Q wagons been left when Booking 4's split was applied, it would have had path room but not enough
  wagons.
- **NO-PATH**: a booking whose window holds no usable path at all, for instance a Tuesday-only booking here, since neither path runs on
  Tuesday.
- A withdrawn booking is held WITHDRAWN before any of this is worked out, and takes neither room nor wagons.

## Things trainees often get wrong
- Taking bookings in booking order regardless of priority. That was edition 3.
- Splitting a spot booking.
- Using a stopped wagon because the register has not caught up yet.
- Giving a wagon to two bookings.
