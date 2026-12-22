# The room register: guide for timetablers

Estates and Student Records and Examinations. Revised August 2026.

## 1. Columns
- room_code, name, building: what the timetable prints.
- room_type: Exam hall, Teaching room or Access suite.
- capacity: the room's standing examination seating (alternate seats in tiered rooms; desks spaced for examinations in flat rooms).
- invigilators: the invigilators the room needs at full seating.
- estates_notes: Estates' notices and works history.

## 2. Examination seating for a date
2.1 A room's examination seating for a date is the capacity column, unless an Estates notice in the room's estates_notes changes the
seating for a period that includes the date. The notice then gives the seating for that period.
2.2 Estates enters notices in estates_notes when works are agreed, at any hour. A notice counts from the moment it is entered.
2.3 The capacity column is updated at the monthly register sync and is not changed for temporary works.

## 2A. Rooms out of use
2A.1 Planned works are entered in the Estates works register in the exam base: one row per job, with the rooms it takes, its planned
dates (planned_from, planned_to) and Estates' notes.
2A.2 A room is out of use for examinations on every date a works job covers. Where an entry in the job's estates_notes moves the
dates, the dates in the entry are the job's dates; the planned columns are corrected at the monthly works sync. No sitting is held in a
room on a date it is out of use. Where the room's Estates notice gives a reduced examination seating for those dates, the room stays in
use at that seating.
2A.3 The printed works programme in the Estates folder is issued once a term and is not kept up to date.

## 3. What timetablers do not do
3.1 Timetablers do not edit the room register. A wrong entry is reported to the Estates helpdesk.
3.2 Seats already given at an alternative sitting are in the alternative sittings table (seats_taken), kept by the timetabling team.
