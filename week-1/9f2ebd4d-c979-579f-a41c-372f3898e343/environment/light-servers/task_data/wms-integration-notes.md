# Warehouse system integration

The warehouse system reads new rows of the Adjustments table and answers each one: posted with an
adjustment number, or rejected with a reason. It rejects a row whose bin and SKU have no stock row,
whose units are not a whole number, whose count is not a count of that bin and SKU, or that repeats
a count it already posted.
