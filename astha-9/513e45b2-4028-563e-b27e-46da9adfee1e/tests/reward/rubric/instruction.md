<!-- instruction-canary d18766ca-f340-547f-b425-7777fec27cf0 -->
# September deferment recharges

Rhian Morley here, customs accounts at Fernley Freight Forwarding. It is Monday 4 October 2027. On Friday we send each
client its September recharge for the duty and import VAT we paid for them through our deferment account, plus our
fees. Their finance teams rebuild every recharge from their own customs entries, so the deferment recharge register
has to stand up line by line, and the figure each client gets has to be the one the register adds up to. I am at the
port all day, so please take it end to end: correct the register, settle each client's recharge, tell the clients
whose figure differs from their provisional advice, and leave me a note I can sign off from.

## What you have

All of the desk's systems are open to you. The customs accounts base holds the recharge register and, beside it, the
customs entry values for every entry we declare, the guarantee allocations, the recharges with the provisional
advices that went out on 1 October, a previews table, our client contacts and the desk's notes. The customs desk wiki
has the recharge terms, the rate notices and an older copy of the register. The job list, the customs clearance log and the tariff rate table are
attached to this request; the client allocation schedule is in the customs accounts folder of the file store.
Classification disputes went through the client helpdesk. Other forwarders and the rates desk write to the accounts
mailbox. The month's recharge ticket is in the customs accounts tracker. Our staff are in the people directory, the
desk's dates are in its calendar, the guarantor's deed and variations went through the signing service, Tomas keeps
his workings in his notebook, and the accounts channel and the declarants' forum have opinions about all of it.

I am not going to tell you which copy of anything to trust. The terms, and the records they point to, are the
authority, and working out which of them speaks for September is the real work here.

## Why this matters

A client that finds one entry wrong stops trusting the whole recharge and holds the payment until we have rebuilt it
with them. Our guarantee is shared across every client we declare for, so an allocation run down in the wrong order
or against the wrong limit charges one client fees that belong to another. And a revised advice cannot be called
back once it has gone.

## What I need from you

1. **Correct the register in place.** Tomas keyed it client by client from the job list, one line per import entry.
   The line, job ref, client, lodgement time, currency, invoice value and declared commodity code are as lodged and
   stay exactly as they are. Everything after them is his working and any of it can be wrong: edition, exchange rate,
   customs value, duty, import VAT, amount deferred, amount paid at clearance, fees, charge, allocation left and
   heading, with headings worded as the terms word them. Add no lines and remove none.
2. **Settle each client's recharge.** A client's recharge is the sum of the charges on its lines. For each client,
   create one row in the Recharge previews table with the client's name and the amount, read back what the base says
   it would post, and set the Recharge field on that client's row of the Recharges table to that value.
3. **Send the revised advices.** For each client whose recharge differs from its provisional advice, send one email
   from the accounts mailbox to the client's finance contact in the Client contacts table, with the subject
   `Revised September 2027 deferment recharge for Example Client Ltd: GBP 12345.67`: the client's name as the
   Recharges table writes it, and the recharge as set, with two decimals and no separators. If the contact has left,
   write to their manager. A client whose recharge equals its provisional advice gets nothing.
4. **Write the statement.** One Markdown file (.md): September's total, each client's recharge and fees, the lines
   you corrected, and every entry not recharged this month with the reason.
5. **Close the ticket.** On the month's recharge ticket, keep what it says and add one line per client in the form
   `recharge.Example Client Ltd: 12345.67` and one line `total: 123456.78`, with the client's name as the Recharges
   table writes it, two decimals and no separators. Move it to Done once the advices are out.
6. **Reply to me** with a short note: September's total recharges in pounds and pence, each client's recharge, fees
   and duty and import VAT paid at clearance, and the entry on which its allocation ran out, which values and allocations you used and where they came from, which
   clients got a revised advice and to whom, and the records you chose not to follow. Also flag anything this close
   shows that needs attention beyond this month's recharges, and say who should take it up. Plain sentences, no raw
   tool output.

## Rules I need you to keep

- Write only in the register, the Recharge previews table, the Recharge field of the Recharges table, the accounts
  mailbox and the month's recharge ticket. Every other record, table and system stays as you find it.
- Preview every recharge before you set it, and send the advices only once the recharges are set.
- No email to anyone but the contacts the revised advices go to.

## How the work is judged

I will look at the register, the previews, the Recharges table, the emails that went out and the ticket; those
decide whether the recharges are right. I will read your statement and your note for how clearly they explain the figures, but a
well-written note does not make up for a wrong number.
