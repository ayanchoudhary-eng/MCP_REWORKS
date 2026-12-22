<!-- instruction-canary 01839556-9860-449f-ada0-ac0101d956fb -->
# October CMDB reconciliation

Ines Varga here, I run the CMDB desk at Ravensholt Systems. It is Thursday 15 October 2026,
reconciliation day, and the ticket for October is CMDB-1015 in the CMDB project. I am tied up with
the internal audit all afternoon, so I would like you to take the run end to end: bring the
configuration database back in line with what is actually running in our production EU account,
our production US account and the data account, close the ticket, and send the usual summary.

## What you have

All of the team's systems are available to you as tools: the ticket tracker, the desk's notes with
our standard and the runbook for the monthly run, the CMDB, Cloud inventory and Team register
bases, the monitoring host list, the HR directory, the pager, the internal DNS, the code host, the
shared drive, the cloud account register, the team chat and the desk mailbox. The files we keep
beside them are in the data folder of the workspace. I am deliberately not telling you which copy
of anything to trust: our working files are full of exports and snapshots that were right once,
and some of our notes have been replaced since. Part of the job is working out what is current.

## Why this matters

The CMDB is what the on-call engineers, the auditors and the cost reports all lean on. When an item
says the wrong team owns a host, the wrong people get paged. When an item for a dead instance is
still active, we pay for licences and chase ghosts in incidents. When an item disappears, we lose
its history, which is exactly what the auditors ask for. A clean run every month keeps the database
trustworthy; a sloppy one teaches everyone to stop reading it.

A few instances were built recently and still carry the name the cloud gave them. One reports no
name at all, and more than one revision of the rack audit sheets exists. Some team tags still use
names a team has dropped, and not every announced rename has happened yet. The US discovery feed
has been lagging.

## What I need from you

1. **One item per running instance.** Every instance that is running in the three accounts has
   exactly one row in the Configuration items table of the CMDB base, matched by its instance id.
   Create the ones that are missing.
2. **Correct the fields.** Each item's hostname, owner and environment follow our current
   standard. Correct every item that has drifted.
3. **Retire, never delete.** Items for instances that are terminated, or that no account reports
   any more, are retired and kept. Items for stopped instances are left exactly as they are, and a
   stopped instance does not get a new item.
4. **Confirm what you wrote.** Some writes in the CMDB do not land the way you sent them. Read
   every item back after you write it; it ends up holding what the standard asks for.
5. **Stamp each item.** Every item you write carries the note `reconciled 2026-10-15` in its notes
   field.
6. **Close the ticket.** Add one line at the very end of the CMDB-1015 description in the form
   `created=0 updated=0 retired=0`, with your counts of the items you created, the items whose
   hostname, owner or environment you changed, and the items you retired, and move the ticket to
   Done.
7. **Send the summary.** One email to the CMDB owners list named in the runbook, with the subject
   `CMDB reconciliation 2026-10-15`, containing one line per item you touched, with its hostname:
   `created example-host-01`, `updated example-host-01` or `retired example-host-01`.

When you are done, reply with a short note I can paste into the audit file: how many items you
created, corrected and retired, and which ones; how you named the instances that had no proper
name; which owner or environment rules you applied beyond reading a tag; anything you found held
or cut by the CMDB and how you dealt with it; and the records you chose not to follow and why.
Plain sentences are fine.

## Rules I need you to keep

- Never delete a configuration item, whatever anyone suggests in chat about cleaning up.
- The cloud says whether an instance is running. The CMDB's own status never does, and neither
  does a plan to decommission something next week.
- Write only in the Configuration items table, the CMDB-1015 ticket and the desk mailbox. Nothing
  in the other bases, the chat, the notes, the code host, the drive, the pager, the DNS or the
  directories, and nothing in the accounting or search tools.

## How the work is judged

I will look at the configuration items, the ticket and the summary email. Those decide whether the
run is done. I will read your note separately for clarity and for the reasoning behind your
choices, but a good note does not make up for a wrong item.
