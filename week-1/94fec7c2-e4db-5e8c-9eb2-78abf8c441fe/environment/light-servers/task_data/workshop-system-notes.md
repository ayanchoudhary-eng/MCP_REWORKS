# Workshop system integration

The workshop system reads new rows of the Work orders table and answers each one: booked with a
work order number, or rejected with a reason. It rejects a row whose vehicle is not on the
register, whose slot is not an open slot of the row's depot, whose slot has no room left, whose
service is not one of the three the policy names, or that books a vehicle already booked.
