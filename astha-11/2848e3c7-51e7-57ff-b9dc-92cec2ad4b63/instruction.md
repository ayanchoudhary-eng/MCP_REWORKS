<!-- instruction-canary 05d331f9-6ddf-483d-9df4-78c94f364f6b -->
# Tannerford Rail Freight: next week's wagon plan

This is Delphine Harrowby, head of planning at Tannerford Rail Freight. It is Friday 20 November 2026,
just after half past seven in the morning, and next week's wagon plan has to be made today: twenty
consignments on the booking list for the week commencing Monday 23 November, each to be given its
train paths and its wagons out of Hexley Yard, or held. I am at the customer review in Leeds until
late, so the plan is yours from start to finish.

What travels, on which path and in which wagons is decided by the wagon planning standard and the
papers it relies on: the conditions of carriage, the wagon examination instruction, the note on
engineering possessions and the customer portal's note on split requests. Nobody's wishes override
them, mine and the sales team's included, and the yard should be able to retrace every decision.

You will find the planning papers in the shared folders, current and superseded editions of the
standard among them, mixed in with a great deal else: earlier weeks' reports and plans, printouts and
extracts, a yard handover, rosters, directories and notices. The booking list, the fleet register, the train paths, the engineering possessions and the office's
registers and standing notes live in the freight planning base of the records system. The
terminals, the yard and the fleet desk use the team chat.

The plan goes on the allocations table of that base, one row for each of those twenty consignments;
the table already holds earlier weeks' plans, which stay as they are. Its fields are consignment_id; decision, either "Allocate" or "Hold"; paths, which for an
allocation is the path id, such as 6S04-TUE, or for a consignment travelling in parts every path it
uses, comma-separated, in path order; wagons, which for an allocation lists the numbers of the wagons
it takes, comma-separated; and hold_code, which for a hold is the code from the standard. Where the
standard calls for a split request, it goes on the portal requests table in the way the portal note
describes. Every other table in that base belongs to another team, so treat it as read-only.

Hexley Yard loads from one email. Send it from the planning office's own Outlook mailbox to
hexley.yard@tannerford-rail.example, with the subject "Hexley loading list, week commencing 23 November
2026" and one line for each consignment on each path it uses, in path order, reading exactly
"PATH CONSIGNMENT xN", where PATH is the path id, CONSIGNMENT the consignment number and N the number of
its wagons on that path. The yard starts marshalling from it at once, so it must carry the plan as it
finally stands, and only one email.

Beyond the allocation rows, any split request and that one email, change nothing and send nothing:
no other record, message or post anywhere.

I also want two files saved straight into your workspace folder, not into a subfolder of it. The first
is a self-contained HTML page that needs no network to display. Across its top, in big figures: how
many consignments are allocated, how many are held and how many wagons are planned. Below those, a
chart showing the wagons planned on each train path, then a table listing each of the twenty consignments in the plan with its consignment number, customer, decision, and its paths and wagon count or else
its hold code. The second is a CSV holding a line per consignment in the plan: consignment number, customer,
decision, paths, number of wagons, hold code. Any file names will do, provided the CSV's name includes
the word wagon. Once each file is saved, open it again and look over what it holds.

Finally, write me a note to have in front of me when the customers ring. The complete note belongs in
your last message to me, written out there in full rather than saved to a file or pointing back to
earlier messages. It should give the number of consignments allocated, the number held and the number
of wagons planned; every allocated consignment with its paths and number of wagons; and every held
consignment with its hold code and why it is held. Where you planned a consignment at a weight other
than its declared weight, give the weight you used and the paper that says so. List every wagon in the
fleet register you treated as unavailable and every path you treated as out of use, with the reason,
and any terminal limit you planned to. Tell me anything that turned out differently from your first version of the plan and what it did to
the plan, including any answer that came through the customer portal. Quote the
record ids the base assigned to the rows you created, and list the papers in the shared folders that
played no part in the plan.
