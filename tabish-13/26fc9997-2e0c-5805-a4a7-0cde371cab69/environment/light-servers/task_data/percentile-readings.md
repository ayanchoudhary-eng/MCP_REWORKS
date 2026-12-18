# One profile, two percentile readings, and the distance between them

A bucketed profile can be read for a percentile in more than one defensible way,
and on profiles shaped like these the two readings can finish far enough apart to
carry a residence over a step boundary.

## By nearest rank

Walk the bucket counts in order, stop at the first bucket whose running total has
reached the rank you are after, and take that bucket's upper edge. The answer is
always an edge actually printed on the profile.

## By sliding within the bucket

Locate the bucket the rank falls inside, then slide from its lower edge toward its
upper edge in proportion to how far through the bucket the rank sits. The answer
is usually a value printed nowhere.

## Why the gap is not academic

These profiles crowd the bottom: nearly the whole sample piles into the first
bucket or two, and the buckets above them are wide and thinly occupied. A rank
judged to fall part way across one of those wide buckets lands well short of its
upper edge. Worked in centiseconds a quarter-second step is twenty-five of them,
and on the steeper profiles that shortfall clears a whole step, while on a pass
near its ceiling it decides whether the ceiling bites at all.

Which reading is in force is not settled on this page. The procedure settles it.
