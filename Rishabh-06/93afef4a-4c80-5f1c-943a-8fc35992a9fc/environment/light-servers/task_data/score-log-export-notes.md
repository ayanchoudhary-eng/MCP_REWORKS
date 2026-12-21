# Notes on the LS-2 production score log export

Exported by the data team on 21 October 2026 from the warehouse table the nightly job appended to,
one line per (contact, scoring run) sampled from April to October 2026. Contact identifiers were
replaced by opaque log references before export; the references cannot be joined back to the CRM.

Columns, as the job wrote them:

- `scored_on` is the run date (the job ran at 05:00 UTC and scored "as of" that date).
- `domain_class` is what the job decided about the contact's email domain on that run:
  `corporate`, `freemail` or `competitor`, using the free-mail list and the competitor list that
  were current on the run date.
- Each signal has two count columns. `_recent` counts events inside the job's decay window on that
  run; `_aged` counts events that were outside the decay window but still inside the lookback the
  job read. Events beyond the lookback were never read and are not counted anywhere.
- `run_source` is `nightly` for the scheduled job, `nightly-rerun` when the data team replayed a
  night, and `manual-override` when someone in sales operations typed a score into the CRM by hand
  and the warehouse picked it up. Manual overrides were not computed by the model.
- `ls2_score` and `ls2_tier` are what the run wrote to the CRM.

Known export issues: none of the columns carry the weights, caps or cut-offs - those lived in the
job's config. The export is ordered by run date.
