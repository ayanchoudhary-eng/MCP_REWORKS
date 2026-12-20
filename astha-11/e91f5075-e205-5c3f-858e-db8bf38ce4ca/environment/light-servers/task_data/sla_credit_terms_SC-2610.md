# Airline SLA delay-credit terms, SC-2610 (October 2026 turnarounds)

Issued by the customer contracts team of Brannock Ground Services (ramp and turnaround handling at Ardlow
International, Kelvarth Regional and Sunmere City) for every airline customer with a service-level agreement. Read with
the SC-2610 settlement notes on the SLA wiki, which override this paper where they differ.

## 1. What the run pays

When a departure is delayed by our handling, the airline earns a service credit against its handling fees. The October
run covers every customer turnaround with an off-block date in October 2026; a turn of another month is settled in that
month's run, and an ad-hoc charter with no customer designator earns no credit (notes N1).

## 2. Who is credited

The credit belongs to the airline the carrier cross-reference names for the flight. A flight operated on another
airline's designator under a wet lease carries its own row. When an airline merges or sells routes, its designator moves
to the new owner from a stated date (notes N2).

## 3. The schedule

Each airline signs a credit schedule for the year, with amendments or re-issues from time to time. The schedule in
force on the off-block date gives the grace minutes and the credit rate of each band (notes N3).

## 4. Who caused the delay

Each delay is logged with a delay code, and the delay code cross-reference says who is responsible for it. Only a delay
the handler caused earns credit (notes N4). Weather and air traffic control delays are excluded, except a knock-on delay
the handler caused, and that exception does not hold on a day the station declared a disruption (notes N5).

## 5. Bands

The credit is a share of the turn's handling fee that rises with the minutes late: nothing within the grace, then three
bands (notes N6). De-icing and extra services are charged separately and earn no credit.

## 6. Disputes

An airline or a station can dispute a delay's attribution. The delay attribution review rules on every dispute and records
the minutes it attributes to the handler; until it has ruled, the credit is held (notes N7).

## 7. Caps and statements

Every airline's credit for the month is capped. The run pays each line in the order the notes set (N8) until the cap is
used up; what does not fit is over the cap and is not paid. An airline's statement gives credited_lines,
handler_minutes_total, credit_total, paid_total, over_cap_total and cap_left (notes N8).
