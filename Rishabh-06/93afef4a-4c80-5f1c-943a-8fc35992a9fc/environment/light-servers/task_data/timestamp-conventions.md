# Timestamp conventions across our systems

- Analytics stream: timestamps are stored as the client sent them. The web SDK sends ISO 8601 with
  the visitor's local UTC offset (for example `2026-01-01T09:00:00-05:00`) or with `Z`; the mobile
  SDK sends epoch milliseconds as a number. The same instant can therefore appear in three forms.
- Website chat: conversation and message times are epoch seconds (UTC).
- Form tool: landed and submitted times are ISO 8601 in UTC (`Z`).
- CRM: ISO 8601 in UTC.

For anything that is counted by day (decay windows, look-backs, SLAs), convert to UTC first and then
take the calendar date. Reading the date off a local-offset timestamp without converting moves events
across day boundaries.
