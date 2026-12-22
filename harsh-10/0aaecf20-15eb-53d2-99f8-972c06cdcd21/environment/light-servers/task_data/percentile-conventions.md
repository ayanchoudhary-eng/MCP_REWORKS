# Which percentile convention, and why it matters here

There is more than one way to read a percentile off a histogram, and on these
sieve sheets the readings differ by enough to change a granted rate.

## Nearest rank

Walk the buckets in order, accumulating counts, and take the upper edge of the
first bucket where the running count reaches the target rank. The answer is
always an edge that exists on the sheet.

## Linear interpolation

Find the bucket the target rank falls inside and interpolate between its lower
and upper edge. The answer is usually not an edge on the sheet.

## Why the difference is not academic

The sieve sheets here are coarse in the middle: the buckets around the
four-fifths mark are wide, so the two conventions can sit a hundred kilograms
apart. A reading taken one way and quantised can clear a whole sack that the
other way does not.

This paper does not say which convention applies. The procedure says.
