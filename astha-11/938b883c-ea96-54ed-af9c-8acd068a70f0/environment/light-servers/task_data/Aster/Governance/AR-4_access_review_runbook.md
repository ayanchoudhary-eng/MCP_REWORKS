# AR-4 Access review runbook

Access office, version 6, August 2026. Use with the entitlement standard; where this runbook and the standard differ, the standard wins.

## Before you start
- Confirm the scope folder with the information owner. The scope is the folder and its whole tree, however deep.
- Read the current revision of the entitlement standard, the exception procedure and the assurance file format.
- Note the review date. Expiries and last working days are compared with it.

## Working the review
1. List the library objects and walk the tree from the scope folder down, following parent_id.
2. List every Active grant on every object in the tree, folders first.
3. For each user grant, find the directory account by email address. Then read that account's leaver entries, notes included.
4. For each group grant, read the group's row (kind and notes) and, where the standard asks, its members.
5. For each ineligible account, look for a case in the exception register that names the grant.
6. Record each revocation in the sharing register as the standard describes.
7. Add any replacement grant the standard calls for.
8. Enter each account that loses access in the revocations register and send its line manager the notice (RN-1).
9. Raise identity desk requests for accounts that the directory still shows Active.
10. Write the assurance file.

## Worked example: Woodland corridors hedgerow survey review, June 2026
The scope was FLD-410 and its documents. Eleven Active grants were found.
- A Reader grant to a contractor whose contract had ended in May and whose account was Suspended: revoked INELIGIBLE.
- A Commenter grant to "Larchfield Nurseries", kind Former supplier: revoked FORMER-SUPPLIER.
- A link grant on a planting schedule: revoked PUBLIC-LINK.
- An Editor grant to an address with a typing error that matched no account: revoked UNRESOLVED. The custodian later re-granted the
  intended person through the normal request route; the review itself added nothing.
- A grant to the Woodland team group: kept.
- Two grants to the same display name: one account Active (kept), the other a former intern's Deprovisioned account (revoked
  INELIGIBLE). Told apart by email address.
The assurance file listed the four revoked grants and the scope of 13 objects. No exception or replacement applied. Two accounts lost
access (the contractor and the former intern), so the revocations register took two entries and two line managers had a notice; the
supplier's group and the link needed none.
