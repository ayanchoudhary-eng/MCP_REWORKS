# Larkspur Rewards settlement register (partner settlement desk)

This paper names every table of the settlement base and every field, says which row governs where a table holds several,
and says when a settlement run is settled. It is the desk's reference for every monthly partner redemption settlement.

## The base

Base id `app_larkspur` ("Larkspur partner settlement"). Tables (address them by name or id):

| Table | Id | Fields |
|---|---|---|
| partners | tbl_partners | partner_id (PT-nn), partner_name, status (active or left), joined_on, left_on, recorded_at, note |
| members | tbl_members | member_id (LM-nnnnn), member_name, tier, points_expire_on, recorded_at, note |
| card_register | tbl_cards | card_no (16 digits), member_id, recorded_at, note |
| redemptions | tbl_redemptions | redemption_id (RD-nnnnn), member_id, partner_id (the partner where the points were redeemed), redeemed_on, points, category (voucher, travel, experience or merchandise), promo_code, status (completed or reversed), recorded_at, note |
| point_values | tbl_rates | partner_id, category, pence_per_point, effective_from, recorded_at, note |
| promotions | tbl_promos | promo_code, partner_id, partner_share_pct, valid_from, valid_to, recorded_at, note |
| settlement_funds | tbl_funds | partner_id, period (YYYY-MM), fund_amount, recorded_at, note |
| partner_contacts | tbl_contacts | partner_id, contact_name, email, recorded_at |
| settlement_lines | tbl_lines | redemption_id, partner_id, member_id, points, gross_value, partner_share, settlement_value, settled_now, deferred, fund_left, status, run |
| partner_statements | tbl_statements | partner_id, payable_lines, points, settlement_total, settled_now, deferred, fund_left, run |

partners, members, card_register, redemptions, point_values, promotions, settlement_funds and partner_contacts are the
source registers and are read-only to a settlement run. settlement_lines and partner_statements are the run's own tables.
Money is in pounds to the penny; point values are in pence per point.

## Which row governs

Every register is append-only: a change is a new row, never an edit.

- partners, members, redemptions, promotions: the latest recorded row per partner_id, member_id, redemption_id and
  promo_code governs.
- card_register: the latest recorded row per card number gives the member who holds that card.
- point_values: see the PST-3 settlement notes (by effective date first, then by recorded time).
- settlement_funds: the latest recorded row per partner for the settlement month governs.
- partner_contacts: the latest recorded row per partner_id is the settlement contact on record.

The redemptions register holds more than one page of rows; read it to the end.

## Records arrive while a run is open

Partners' tills, member services, the point value committee and finance key records into the registers whenever they have
them, including while a run is being worked. A settlement run is settled on the records as they stand when its SET ticket
is closed: anything recorded, reversed or corrected in any register before the close counts. Until the close, a
settlement_lines or partner_statements row that has become wrong is corrected in place (update the row; a redemption or
partner never gets a second row). Nothing on the run changes after the ticket is closed.

## Run outputs

- settlement_lines: one row per redemption in the run, run = the run id (for September 2026, PRS-2609).
- partner_statements: one row per partner with at least one line in the run.
- The run's SET ticket carries the number of partners settled, the total settled now and the total deferred.
- Each partner settled gets one settlement advice from the settlement mailbox, to its settlement contact on record in
  partner_contacts, giving its partner id, settlement total, amount settled now and amount deferred.
