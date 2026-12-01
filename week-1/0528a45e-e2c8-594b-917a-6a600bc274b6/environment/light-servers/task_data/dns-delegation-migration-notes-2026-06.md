# EU subzone delegation - migration notes (June 2026)

On 2026-06-04 Network Engineering delegated eu.ops.example to its own zone in the production DNS account. From that day the parent zone ops.example holds only the NS records for the subzone; records for names under eu.ops.example published in the parent are not served.

The certificate inventory carries a zone hint per entry. Those hints were written before the delegation and were not bulk-updated, so EU entries may still name the parent zone. The DNS provider's live zone list is the record of which zone answers for a name; pick the live zone with the longest matching suffix.

- Planned delegations in the register do not count until they are live.
- Wildcard names are matched without their leading label.
- OPS-2198 tracks the hint clean-up; it has not started.

Network Engineering owns the production DNS account and the delegation records. Ask in #dns before creating or removing anything other than short-lived challenge records.
