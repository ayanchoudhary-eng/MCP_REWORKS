# Wagon planning standard, edition 4

Tannerford Rail Freight, Planning Office, Hexley Yard. In force from 2 November 2026; it replaces edition 3 in full.

## 1. Scope
1.1 This standard governs the weekly wagon plan: which consignments on the week's booking list travel, on which train paths, and in which wagons. The planning office makes the plan on the Friday before the plan week. The yard loads from it.
1.2 Every consignment on the booking list in the freight planning base for the plan week (its plan_week) gets one line in the plan, whether it travels or not.

## 2. Order of allocation
2.1 Consignments are allocated one at a time in priority order: priority 1 (contract customers) first, then priority 2 (regular customers), then priority 3 (spot bookings).
2.2 Within a priority, the consignment booked first (the earliest booked_at) goes first; a tie goes to the lower consignment number.
2.3 Path room and wagons, once given to a consignment, are not available to anyone later in the order. A consignment that is held takes neither.

## 3. Consignments that do not travel
3.1 A consignment does not travel when its status on the booking list is anything other than "Booked", or when the booking amendments register records that the customer has withdrawn it. Customer services enter a withdrawal in the register as soon as the customer gives it, and amend the booking list later, when the cancellation is processed.
3.2 A consignment that does not travel is held with the code WITHDRAWN.

## 4. Wagons needed
4.1 A consignment's weight is the weight that counts under the conditions of carriage; its planning weight is worked from that weight as the conditions of carriage set out.
4.2 The wagons a consignment needs are its planning weight divided by the payload of its wagon class (the wagon classes table), rounded up to a whole wagon. A consignment uses only wagons of the class shown on its booking.

## 5. Paths
5.1 A consignment may use only paths to its destination that run on a day from its ready day to its latest day, both included.
5.2 A path can be used only while its status on the paths table is "Active" and no granted engineering possession closes its route on its day (see the note on possessions).
5.3 A path's room is its max_wagons, less the wagons already planned on it. Where the receiving terminal has posted a restriction on the wagons it can take per train, the path's max_wagons is no more than that restriction (see section 8).
5.4 Paths are taken in path order: by date, then by departure time.

## 6. Making the allocation
6.1 A consignment travels whole on the first path in path order, among the paths it may use, that has room for all the wagons it needs.
6.2 Where no such path has room, a consignment of priority 1 or 2 whose customer has agreed a split (an answer "Split agreed" for it in the portal answers table) travels in parts: as many of its wagons as there is room for on the first path in path order with room, then as many as fit on the next, and so on, until all its wagons are planned. A split is made only when the room on the paths it may use is enough for all its wagons. Spot bookings (priority 3) are never split.
6.3 The consignment then takes the wagons it needs from the serviceable wagons of its class that no one earlier in the order has taken, lowest wagon number first. A serviceable wagon is one at Hexley, in service on the fleet register, and not stopped under the wagon examination instruction. Where the consignment travels in parts, the first part takes the lowest of its wagons.
6.4 A consignment that cannot be allocated is held:
- NO-PATH where no path it may use runs at all;
- PATH-FULL where paths run, but none has room for it whole and it cannot be split;
- NO-WAGONS where it has path room but there are not enough serviceable wagons of its class left.

## 7. Split requests
7.1 When the plan holds a consignment of priority 1 or 2 with the code PATH-FULL, the planning office asks its customer through the customer portal whether it may travel split, as the portal note describes. One request per consignment.
7.2 A split the customer agrees is applied under 6.2 at the consignment's own place in the order.

## 8. Terminal restrictions
8.1 A receiving terminal may restrict the wagons it can take per train for a period. Terminals post these restrictions in the terminal-notices channel of the team chat. Where a terminal has posted more than once, its latest post stands.

## 9. The records the plan stands on
9.1 The records are the tables of the freight planning base. The planning office's standing notes, in the planning notes table of that base, say which state of them the plan stands on.
9.2 Printouts, handovers and earlier weeks' plans are not records for this purpose.

## 10. Hold codes
| Code | Meaning |
|---|---|
| WITHDRAWN | The customer has withdrawn the booking |
| NO-PATH | No usable path to the destination runs in the consignment's window |
| PATH-FULL | Usable paths run, but none has room for the consignment whole and it cannot be split |
| NO-WAGONS | Not enough serviceable wagons of its class are left |
