# IPAM integration

The integration answers every new Allocations row. It rejects a malformed or misaligned prefix, a block that overlaps an allocated row and a second block for the same request. It does not check pools, reservations or request status.
