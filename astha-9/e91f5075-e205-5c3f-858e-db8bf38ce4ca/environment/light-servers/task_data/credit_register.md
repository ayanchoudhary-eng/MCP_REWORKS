# Credit register (customer contracts, Brannock Ground Services)

This paper names every table of the SLA credit base and every field, says which row governs where a table holds
several, and says when a credit run is settled. It is the desk's reference for the October 2026 airline SLA
delay-credit run SC-2610.

## The base

Base id `app_brannock_sla` ("Brannock SLA credits"). Tables (address them by name or id):

| Table | Id | Fields |
|---|---|---|
| airlines | tbl_airlines | airline_code (AL-nn), airline_name, status, recorded_at, note |
| carrier_xref | tbl_carriers | xref_id, designator, flight_no (blank on a designator row), airline_code, effective_from, recorded_at, note |
| delay_code_xref | tbl_codes | code_row_id, delay_code, party (handler, airline, airport, weather or atc), effective_from, recorded_at, note |
| turnarounds | tbl_turns | turn_id (TR-nnnnn), flight_no, designator (blank for an ad-hoc charter), station, off_block_date, aircraft_type, delay_code, delay_minutes, knock_on_code (blank = none), handling_fee, deicing_charge, extra_services_charge, dispute_ref (DR-nnnn, blank = none), status (operated or disputed), recorded_at, note |
| station_disruptions | tbl_disruptions | station, date, declared (yes or no), recorded_at, note |
| sla_schedules | tbl_schedules | schedule_id, airline_code, version, grace_minutes, band1_pct, band2_pct, band3_pct, status (draft or signed), effective_from, recorded_at, note |
| credit_caps | tbl_caps | airline_code, cap_month, cap_amount, recorded_at, note |
| airline_contacts | tbl_contacts | airline_code, contact_name, email, recorded_at |
| credit_lines | tbl_lines | turn_id, airline_code, delay_minutes, credit_band, credit_pct, credit, paid, over_cap, cap_left, status, run |
| airline_statements | tbl_statements | airline_code, credited_lines, handler_minutes_total, credit_total, paid_total, over_cap_total, cap_left, run |

airlines, carrier_xref, delay_code_xref, turnarounds, station_disruptions, sla_schedules, credit_caps and airline_contacts
are the source registers and are read-only to a credit run. credit_lines and airline_statements are the run's own
tables. Money is in euros to the cent.

## Which row governs

Every register is append-only: a change is a new row, never an edit.

- airlines and turnarounds: the latest recorded row per airline_code and turn_id governs.
- carrier_xref, delay_code_xref and sla_schedules: dated by effective_from; see the SC-2610 settlement notes (N2 to N4).
- station_disruptions: the latest recorded row per station and date (notes N5).
- credit_caps: the latest recorded row per airline for the cap month (notes N8).
- airline_contacts: the latest recorded row per airline_code is the airline's contact on record.

The turnarounds register holds more than one page of rows; read it to the end.

## Records arrive while a run is open

The stations' block-time feed, the billing team, the contracts team and the delay attribution review key records into
the registers whenever they have them, including while a run is being worked. A credit run is settled on the records as
they stand when its GSL ticket is closed: anything recorded, re-assigned, re-issued or corrected in any register before
the close counts, and records keyed while the run is open count like any other. Until the close, a credit_lines or
airline_statements row that has become wrong is corrected in place (update the row; a turnaround or an airline never
gets a second row). Nothing on the run changes after the ticket is closed.

## Run outputs

- credit_lines: one row per turnaround in the run, run = the run id (SC-2610).
- airline_statements: one row per airline with at least one line in the run.
- The run's GSL ticket carries the number of airlines settled, the total credit paid and the total over the caps.
- Each airline gets one credit advice from the SLA credits mailbox, to its contact on record in airline_contacts,
  giving its airline code, credit total, amount paid and amount over the cap.
