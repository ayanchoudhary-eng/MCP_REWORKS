# A note on the base's logs (UTM map, Order adjustments, Channel owners)

Nobody edits a row once it is in. A re-mapping, an exclusion, a void or a handover is a new row (or, for owners, a
change written into the channel's own row). Rows arrive in the order people get to them, which is not always the
order in which they take effect: a void can arrive after the row it cancels has already been read and keyed. What
is in force is decided by AS-2026 section 7, not by the order you happen to read the rows in.
