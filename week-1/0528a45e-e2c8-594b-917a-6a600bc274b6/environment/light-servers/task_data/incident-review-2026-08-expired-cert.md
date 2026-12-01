# Post-incident review: expired certificate on edge-fra-api-old (August 2026)

On 2026-08-14 a renewed certificate sat unused for six hours because the listener still served the old version. The renewal itself was fine: the order was valid and the new version was in the inventory. The core POPs board had been updated, but the listener sat on the EU POPs board, which nobody rebound.

## What we changed

- Rebind the listeners of a renewed certificate on both edge boards.
- Never revoke the old certificate to force the edge to pick up a new one; revocation broke two partner integrations in 2025.
- Keep exactly one challenge record per name; a leftover record from an earlier attempt confused the CA once.
- Remove challenge records only after the order reads valid, not when it reads processing.

Owner of the follow-ups: PKI desk. Reviewed with Edge Delivery and Site Reliability.
