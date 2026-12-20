# AF-3 Assurance file format

Owner: access office. Version 3, May 2026.

An access review is closed by an assurance file: one JSON object, saved as a .json file whose name includes the word assurance. The
auditors read it by machine, so the keys and the value types below are fixed.

| Key | Value |
|---|---|
| review | the project tree reviewed, as its root folder's title (for example "Aster Phase 1") |
| review_date | the review date, YYYY-MM-DD |
| scope_object_ids | every object in the review's scope (the root folder and everything beneath it), as an array of object ids sorted in ascending order |
| revoked_grant_ids | every grant the review revoked, as an array of grant ids sorted in ascending order (grants revoked before the review are not listed) |
| replacements | an array of objects, one per grant added under the standard: grant_id, replaces, object_id, principal, role |
| exceptions | an object mapping each object id on which a grant is kept under a valid signed exception to the account id of its holder |
| accounts_for_identity_desk | the account ids the review asked the identity desk to suspend, sorted in ascending order |

The file states the register as it finally stands after the review: a grant revoked and then restored is not listed as revoked.

## Example (a review of a fictional tree)

```json
{
  "review": "Example tree",
  "review_date": "2026-01-15",
  "scope_object_ids": ["DOC-9001", "DOC-9002", "FLD-900"],
  "revoked_grant_ids": ["G-9004", "G-9011"],
  "replacements": [{"grant_id": "G-9007R", "replaces": "G-9007", "object_id": "FLD-900", "principal": "example-panel@aster-coastal.example", "role": "Reader"}],
  "exceptions": {"DOC-9002": "AU-9001"},
  "accounts_for_identity_desk": ["AU-9003"]
}
```
