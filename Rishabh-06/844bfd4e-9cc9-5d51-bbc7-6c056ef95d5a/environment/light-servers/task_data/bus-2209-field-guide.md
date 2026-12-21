# BUS-2209 field guide: school route cover

How the desk records a cover ticket. The Route Cover policy on the desk wiki decides who covers what; this page only
fixes the formats.

## Times

All times are UK time (GMT in November). Write them as HH:MM (24-hour) in rows, mails and ticket lines. Roster calendar
entries carry the date and time with the offset +00:00, for example 2026-11-05T07:55:00+00:00.

## Cover log (one row per open run)

| Field | What goes in it |
|---|---|
| Run | the run as the ticket names it, for example NF-07 AM |
| Decision | Cover or Merge |
| Driver | the cover driver's full name as on the Drivers table (blank for a merge) |
| Vehicle | the vehicle's fleet number (for a merge, the neighbouring run's vehicle) |
| Merged into | the neighbouring run (blank for a cover) |
| Start | the time the run leaves (for a merge, the time the merged run leaves) |
| End | the time the run finishes (for a merge, the time the merged run finishes) |
| Note | the reason, in one line |

A row is corrected in place when something changes; never delete one.

## Roster entry (one per open run)

On the roster calendar of the driver who does the work: the cover driver for a cover, from the run's start to its end;
the neighbouring run's driver for a merge, covering only the merge minutes (in the morning the minutes before the
neighbouring run's own start, in the afternoon the minutes after its own end). Summary: `<Run> cover (BUS-2209)` or
`<Run> merged into <neighbouring run> (BUS-2209)`. When a cover changes, delete the entry you made and make the new one.
Never change an entry the roster office made.

## Notice (one mail per open run)

From the desk mailbox to the school's transport contact (Schools table) and the run's family list (School runs table),
both in To. Subject: `BUS-2209 <Run> cover, Thursday 5 November`. The body gives, for a cover, the cover driver's full
name, the vehicle's fleet number and the run's start and end; for a merge, the word merged, the run it joins and the
merged run's start and end. A correction goes out under the same subject; the last mail for a run is the one that counts.

## Closing the ticket

Add one comment to ticket 2209 with these three lines, then your handover note, and set the ticket to Solved:

```
covered: <runs covered, comma-separated>
merged: <runs merged, comma-separated, or none>
drivers: <the cover drivers' full names, comma-separated>
```
