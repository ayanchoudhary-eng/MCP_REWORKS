DM-8 Duty assessment method (in force from 1 October 2026; replaces DM-7)

Amendments to this method are published on the Confluence page "DM-8 amendments in force"; anti-dumping is set out on the page "Trade defence measures".

1. Scope. A batch covers the entries carrying its batch code whose status is lodged and whose duplicate_of is empty, for importers that hold an active mandate.

2. Importer. Match the entry's registration_no to importers.registration_no. A number that is no longer on an importers row is read through registration_crosswalk (old_registration_no to new_registration_no). A number found in neither is not ours to assess.

3. Fixing. Use the fx_rates row for the entry's currency with the latest rate_date on or before the arrival_date (weekend arrivals take the Friday fixing); among rows for the same rate_date the latest recorded_at governs.

4. Euro value. value_eur = invoice_value x fixing, rounded once to the cent, half up, unless a valuation ruling for the importer adds an uplift.

5. De-minimis. An entry whose value_eur is at or below de_minimis_eur (duty_parameters) is exempt from customs duty: duty_basis exempt, duty 0.00. Import VAT is still charged on it. An exempt entry does not draw on a tariff quota.

6. Preference. The preferential rate applies when a certificate in origin_certificates (its latest recorded row confirmed) names the entry's importer (by registration, as in step 2), its hs_code and its origin, is valid on the arrival_date (valid_from to valid_to, both days included), and the entry's regional value content rvc_pct is at least the rvc_threshold_pct of its tariff row. A preferential entry does not draw on a tariff quota. Nothing is granted on an importer's word.

7. Quota. Entries of a heading with a quota_id that are neither exempt nor preferential draw on that quota in accepted_at order. The opening balance is volume_kg - drawn_before_batch_kg of the quota's latest row. An entry whose whole net_mass_kg fits in the balance pays in_quota_rate_pct and the balance falls by its mass; an entry that does not fit pays the general rate and leaves the balance untouched, so a later, smaller entry may still fit. Every other entry pays general_rate_pct. The tariff row of an HS code is its latest recorded row.

8. Money. duty_eur = value_eur x rate / 100; vat_eur = (value_eur + duty_eur + ad_duty_eur) x vat_rate_pct / 100; payable_eur = duty_eur + ad_duty_eur + vat_eur. Each amount is rounded to the cent, half up.

9. Deferment. Each importer settles through the deferment account that lists it in deferment_accounts; several importers can share one account. Entries are settled in accepted_at order across the whole account. The opening headroom is limit_eur - used_before_batch_eur. An entry whose payable_eur fits in the headroom is deferred and the headroom falls by it; one that does not fit settles cash and leaves the headroom untouched, so a later, smaller entry may still defer.

10. Statements. Each importer's statement totals its assessed entries: entry_count, duty, anti-dumping, VAT and payable totals, and the payable split into deferred_total_eur and cash_total_eur, each the sum of the per-entry cent amounts.
