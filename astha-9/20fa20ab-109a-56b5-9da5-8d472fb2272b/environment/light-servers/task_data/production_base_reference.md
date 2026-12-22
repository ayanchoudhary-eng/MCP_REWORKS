# The production base: picture vehicles

Saltglass Pictures, "The Lamplighter's Daughter". Base "Saltglass production base", kept by the production office.
Revised 21 September 2026 by Ines Carrow (production accountant).

| Table | One row per | Fields |
|---|---|---|
| owners | owner we hire picture vehicles from (OW-nn) | owner_id, name, email |
| vehicles | picture vehicle (PV-nnn) | vehicle_id, owner_id, description, day_rate (pounds per full day) |
| vehicle_bookings | day booked at the schedule lock | booking_id, vehicle_id, day, day_type, status, cancelled_at, standby |
| additional_days | day the unit added or changed after the schedule lock | add_id, vehicle_id, day, day_type, status, cancelled_at, standby, reason |
| vehicle_fees | vehicle's fee for one month | period, vehicle_id, full_days, half_days, fee, vat, commission |
| owner_remittances | owner's payment for one month | period, owner_id, amount, status (pending, paid), paid_on |

- day_type is shoot, prep or strike. status is booked or cancelled. cancelled_at is the time the cancellation was
  sent to the owner (UK local time, YYYY-MM-DDTHH:MM); empty when the day was not cancelled.
- standby is yes when the unit called the vehicle for the day, held it on standby and did not use it; empty
  otherwise. The unit's daily progress report records it.
- The schedule for each block is locked at the schedule meeting and keyed into vehicle_bookings. Pickups, extra prep
  and anything else the unit books later go into additional_days, keyed by the second AD's office.
