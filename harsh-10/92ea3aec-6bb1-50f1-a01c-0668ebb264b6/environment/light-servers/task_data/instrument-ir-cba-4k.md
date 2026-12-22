# Implementing instrument IR-CBA-4K: embedded emissions and certificates

## 1 Standing of this instrument

1.1 This instrument is made by the competent authority and is the only authority the compliance
desk uses when it assesses a declaration. Where it differs from any article, handbook,
circulated working or spreadsheet, this instrument governs.

1.2 A route determination of the deputy has the force of this instrument for the goods it
decides, but only where it was given on a day on which the competent officer was recorded absent
on approved leave. A determination given on any other day is an opinion and displaces nothing.

1.3 This instrument applies to a declaration made on or after 2025-01-01. It ceased to apply to a declaration made on or after 2026-07-01, from which day instrument IR-CBA-7D applies instead. This reprint consolidates the amendments made while the instrument was in use and is issued for the files of declarations still open under it; it does not revive it. IR-CBA-4K cl.1.3 reprint stamp VN9308

## 2 Production routes, default values and electricity

| route | default specific direct emissions tCO2e per tonne | electricity MWh per tonne |
|---|---|---|
| BF_BOF | 2.340 | 0.45 |
| EAF | 0.420 | 0.62 |
| PRIMARY_AL | 1.650 | 14.20 |
| SECONDARY_AL | 0.355 | 0.72 |
| CEMENT_CLINKER | 0.860 | 0.11 |
| FERTILISER_UREA | 0.420 | 0.08 |

2.1 The direct emissions of a good are its measured specific direct emissions, from the
operator's report, times the quantity, but only where the verification of that report covers the
declaration. Where it does not, the default value for the route in the table above is used
instead, times the quantity.

2.2 Each operator's report sets a design basis specific emissions column beside the measured
column. The design basis figure is the intensity the installation is permitted to reach; it is
not what the installation emitted and it is never used here.

## 3 Free allocation benchmarks

| route | benchmark tCO2e per tonne |
|---|---|
| BF_BOF | 1.189 |
| EAF | 0.283 |
| PRIMARY_AL | 1.514 |
| SECONDARY_AL | 0.209 |
| CEMENT_CLINKER | 0.693 |
| FERTILISER_UREA | 0.468 |

3.1 The benchmark adjustment of a good is the benchmark for its route times the quantity, capped
at the good's gross embedded emissions. It is never more than the gross.

## 4 Electricity

4.1 The indirect emissions of a good are the electricity its route consumes for each tonne,
times the quantity, times the electricity factor.

4.2 The electricity factor is the grid factor of the country of origin, taken from the published
table of grid factors.

4.3 Where a power purchase agreement qualifies, its own factor is used instead of the grid
factor, but only on a good whose direct emissions rest on verified actual data under 2.1. An
agreement qualifies only where its generating installation is directly connected to the
production installation and the agreement covers the period. An agreement whose generator sells
into the grid attributes nothing to the installation and does not qualify.

## 5 Precursors

5.1 The goods of a declaration are taken in the processing order: the primary goods of stage
one, then stage two, then stage three, and within a stage in ascending order of goods reference.

5.2 The precursor emissions carried into a good are the running total of the direct and indirect
emissions of every good earlier in that order, times the good's own precursor share from the
installation register. A good whose share is nil carries nothing in.

5.3 The gross embedded emissions of a good are its direct, its indirect and its precursor
emissions together.

## 6 The carbon price paid in the country of origin

6.1 The carbon price effectively paid is the price the evidence shows was paid, less any rebate,
refund or remission the evidence shows, at the rate of exchange for the country's currency in
the published table. It is never below nil.

6.2 A rebate that cancels the price paid leaves nothing effectively paid, and no offset is due.

## 7 Certificates

7.1 The net embedded emissions of a good are its gross embedded emissions, less its benchmark
adjustment, less the tonnes the carbon price effectively paid has already paid for at the
quarterly average certificate price. They are never below nil.

7.2 The certificates due on a good are its net embedded emissions expressed as whole
certificates, one certificate to the tonne. Where the verified share of the declaration's total
gross embedded emissions reaches 79.5 per cent, the figure is
rounded to the nearest whole certificate. Where it does not, the figure is rounded up. The basis
that results applies to every good of the declaration.

7.3 The verified share is the total gross embedded emissions of the goods whose verification
covers the declaration, as a percentage of the total gross embedded emissions of every good
assessed.

## 8 How the desk records an assessment

8.1 assessment_basis takes exactly one of these words: ACTUAL_DATA, DEFAULT_VALUE, PRICE_OFFSET, ZERO_RATED, INSUFFICIENT_DATA, NOT_IN_SCOPE.

8.2 ZERO_RATED where no certificate is due. PRICE_OFFSET where a carbon price was effectively
paid and a certificate is still due. DEFAULT_VALUE where the direct emissions rest on a default
value. ACTUAL_DATA where they rest on verified actual data. INSUFFICIENT_DATA where a figure the
chain needs has not been established, in which case every calculated field is left empty and
nothing is assumed in its place. NOT_IN_SCOPE where the goods are not goods of the annex, in
which case every calculated field is also left empty.

8.3 Emissions are recorded in tonnes to three decimal places, an electricity factor to four, a
money figure to two, and certificates as a whole number. A rounding is taken at each link of the
chain before the next link uses it.
