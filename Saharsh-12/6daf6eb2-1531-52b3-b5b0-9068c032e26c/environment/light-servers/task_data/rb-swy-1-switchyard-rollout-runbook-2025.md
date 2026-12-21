# RB-SWY-1 Switchyard configuration rollout runbook (2025 edition; SUPERSEDED on 2026-07-01 by RB-SWY-2)

1. Ship the head of the configuration repository's main branch; the newest tag is the release.
2. Roll every Switchyard service together so the fleet stays on one revision.
3. Sizes are written exactly as the revision states them; the store will cope.
4. If a queue is wedged during a rollout, scale the deployment to zero and back to one to drain it, then restore the replica count.
5. Notify the owners listed in the yearly service catalogue export.
6. The release notes page is the record of what went out.
