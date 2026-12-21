> Exported from the team wiki on 2026-07-02. The wiki holds the current edition of the specification.

# Configuration store specification, edition 3 (current, effective 2026-05-04; replaces edition 2)

1. Scope. The configuration store holds one live entry per Switchyard service (the configuration the service reads at start) and one preview slot per service.

2. Live entries. Fields: service, revision, image, queue_buffer_mib, unit, last_change. Writers change revision, image and queue_buffer_mib only.

3. Kept sizes. Sizes are kept in whole MiB. A requested size is rounded to the nearest whole MiB; an exact half is rounded up. The store never keeps a fraction, so any read-back of a size must be compared with the kept whole number, not with the requested figure. Examples from past writes: 26.5 is kept as 27, 18.25 as 18, 7.5 as 8, 127.6 as 128.

4. Preview slots. A preview slot has the fields service, candidate_revision, requested_mib, kept_mib and status. A slot is filled with the candidate revision, the size as requested, the size the store will keep under section 3, and the status previewed. An empty slot has status empty. Slots are reset by the platform team after each rollout window.

5. History entries record past writes with the requested and kept size side by side.
