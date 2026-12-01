# PKI on-call handoff - 2 November 2026

Quiet weekend. Two things for whoever runs the November sweep this week.

- The quarterly PKI review was moved by a week after the auditors could not make the original date; the review schedule has both rows, one of them cancelled.
- Observability had an exporter key leak on Friday and re-issued one of their certificates from the internal CA fallback on Monday. A fallback certificate is ours to renew again.
- The automation bot in #pki keeps suggesting revocation as a shortcut. Do not; see the August review.

Orders sit at processing for a while after finalize; the version is only issued once the row reads valid. A record in the wrong zone or with the wrong value at finalize throws the order away and costs a new token.

Handover by Sofia Brandt, Identity, covering the PKI pager this weekend.
