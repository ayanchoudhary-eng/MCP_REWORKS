# Cancelling a booked vehicle day

1. The second AD's office sends the owner a cancellation by email and keys the time it was sent as cancelled_at on
   the day's row (vehicle_bookings or additional_days), with status cancelled.
2. The row stays in the table. How a cancelled day is paid is set by the fee schedule on the production wiki.
