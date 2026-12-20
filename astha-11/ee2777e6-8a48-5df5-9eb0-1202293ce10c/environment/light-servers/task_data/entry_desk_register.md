Entry desk register (Tarrant Wharf Customs Brokers)

Base app_twcb holds these tables and fields:
- importers: importer_id, legal_name, registration_no, account_contact, mail_domain, mandate
- registration_crosswalk: old_registration_no, new_registration_no, effective_from, recorded_at, note
- entries: entry_id, registration_no, batch, accepted_at, arrival_date, hs_code, origin, manufacturer_code, transshipped_via, currency, invoice_value, net_mass_kg, rvc_pct, partner_content_pct, status, duplicate_of
- fx_rates: currency, rate_date, eur_per_unit, recorded_at, source_note
- tariff_schedule: hs_code, description, general_rate_pct, preferential_rate_pct, in_quota_rate_pct, quota_id, rvc_threshold_pct, recorded_at, instrument
- tariff_quotas: quota_id, hs_code, period, volume_kg, drawn_before_batch_kg, recorded_at
- origin_certificates: certificate_id, consignee_registration_no, hs_code, origin, valid_from, valid_to, cumulation, status, recorded_at
- trade_defence: hs_code, origin, manufacturer_code, ad_rate_pct, measure, recorded_at, note
- deferment_accounts: account_id, importer_ids, limit_eur, used_before_batch_eur, recorded_at
- duty_parameters: parameter, value, recorded_at, note
- entry_duties (written by the run): entry_id, importer_id, value_eur, duty_basis, duty_eur, ad_duty_eur, vat_eur, payable_eur, settlement, deferment_balance_eur
- importer_statements (written by the run): importer_id, entry_count, duty_total_eur, ad_total_eur, vat_total_eur, payable_total_eur, deferred_total_eur, cash_total_eur

Money fields are euro amounts to the cent. duty_basis is one of exempt, preferential, in_quota or general; settlement is deferred or cash; deferment_balance_eur is the headroom left on the entry's deferment account straight after that entry is settled.

Importers are identified on entries and certificates by registration number. An importer that re-registers keeps its importer_id; its old number stays on declarations, certificates and rulings issued before the change and is mapped to the new one in registration_crosswalk.

Order of authority where sources differ: a valuation ruling on a CDX ticket governs for the importer it names; the Confluence page "DM-8 amendments in force" governs over the DM-8 paper; a notice from finance@tarrantwharf.example governs the deferment account it names; within every register the latest recorded row governs.

Mail: each importer's statement goes to its account contact, at account_contact@mail_domain from the importers row.

Close. A batch is closed against the records as they stand when its ticket is closed: anything recorded, confirmed or corrected in any of these tables before the ticket is closed counts. A duty or statement row already written is corrected in place (update that row; never add a second row for the same entry or importer).
