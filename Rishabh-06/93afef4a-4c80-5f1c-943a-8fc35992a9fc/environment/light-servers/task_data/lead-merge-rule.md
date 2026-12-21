# Duplicate contact rule (agreed with RevOps, 2026-05)

Two CRM contacts are the same person only when the analytics stream's identify calls give both of
their email addresses the same user id. A shared first and last name is not evidence on its own:
we have unrelated people with the same name at different companies.

When two contacts are the same person:

- The contact created first in the CRM survives; the other is the duplicate.
- All activity of both addresses is pooled before the signal caps are applied.
- The domain adjustment is taken from the surviving contact's email address only.
- The surviving contact gets the score and tier; the duplicate is not scored on its own and is marked
  as merged into the survivor, with a score of zero.

Nobody deletes or edits the duplicate's other properties; the CRM admin merges records monthly.
