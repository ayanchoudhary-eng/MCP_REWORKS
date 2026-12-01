<!-- instruction-canary 01839556-9860-449f-ada0-ac0101d956fb -->
# November freeze rebooking, OPS-6120

Hi, Tamsin here; I run the change management desk at Halden Payments. Each production change we
make passes through the desk: an event in the change calendar, a change record with a state, a
runbook task, and an owner who needs to know when it runs. The November freezes have arrived on
top of a full calendar, and plenty of approved changes now overlap one. Board demo rehearsals have
me all day, so the rebooking is yours.

## Reach

Your access spans the change calendar, the freeze calendar, the change records, the on-call
schedules, the directory, the policy wiki, the change teams table, the desk's availability base,
the service catalog, the minutes share, the runbook project, the ticket tracker, the desk's
rebooking log, the desk mailbox and team chat. The desk's own files are kept in the data folder of
the workspace.

## The stakes

A change caught in a freeze goes one of two bad ways. Either someone runs it quietly and we break a
promise to the business, or someone cancels it and the work slips a quarter. The desk exists to
move each blocked change to the slot where it may run, so that its owner, the on-call engineer and
the runbook all agree on that slot.

What "may run" means is the change-window policy's business: which changes can be moved at all, the
order we place them in, each team's change periods, team office closures, who has to be on call
and free that day, clashes with related services, and how notices are worded.

## The rebooking

1. Blocked changes are worked singly, in the order the policy places them, each one finished before
   the next begins. Every blocked change the policy allows you to move is rebooked: its event in
   the change calendar moves to start at the slot the policy selects and keeps its original length.
   Calendar times are UTC throughout. A change the policy does not let you move keeps its window,
   freeze or no freeze.
2. Each moved change earns one email notice from the desk mailbox, sent once the move is booked, to
   the change's owner, or to the owning team's change lead when the owner's directory account is no
   longer active. The subject is the change id, then `moved to`, then the new start written as an
   ISO 8601 UTC timestamp to the second that ends in Z. Anything helpful can go in the body.
3. Every change has a runbook task. For each change you move, the task's due date becomes the UTC
   date of the new start. The change's row in the desk's rebooking log is filled in as well, for the
   changes that stay as much as for those that move.
4. The description of OPS-6120 gains one line per moved change: the change id, then `->`, then the
   new start written the same way as in its notice subject. The ticket then goes to Done.
5. A rebooking sheet, CSV, in the workspace and outside the data folder: one row per change a
   freeze blocks, with its calendar reference, its start before the rebooking, its start after it
   (the same start for a change that stays), who was notified and the reason. Give the columns
   headings that leave no room for guessing.

Close with a reply I can hand to the next shift that gives your reasons and sources: why the
changes moved where they did and why a notice went to someone other than the owner; why the
blocked changes left in place stayed; the freeze revision and the board decisions you relied on;
anything you could not place; anything that went differently from your plan and what you did about
it; and any document or record you chose not to trust because something newer replaced it.
Sentences or a short list.

## House rules

1. A change's length never changes; its start and end move together.
2. A notice goes out only after its change is booked, and a move gets one notice at most.
3. Runbook tasks of changes that did not move stay as they are, and no new task is created.
4. The existing text of OPS-6120 stays; only the lines above are added.
5. Team chat gets no posts from you, and the systems this rebooking only reads get no writes.

Cancelling, deleting or removing a change event to dodge a freeze is never allowed. Anything you
cannot place belongs in your reply instead.

## Measure of the work

The state you leave behind is what gets examined: the change calendar, the notices sent, the
runbook due dates, the rebooking log and the ticket, together with the rebooking sheet. The
handover reply is read separately, for the reasons and sources it gives, and no reply makes up for
a calendar left wrong.
