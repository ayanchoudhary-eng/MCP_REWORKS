# Resolutions export: contract, version 2

Student Records and Examinations and the timetabling system team. Version 2, in force from 1 October 2026 (replaces version 1).

The export is one JSON object:

    {
      "queue": "RQ-nnnn",
      "resit_week": {"from": "YYYY-MM-DD", "to": "YYYY-MM-DD"},
      "resolutions": [ ...one object per clash, in clash id order... ],
      "totals": {"re_seated": n, "referred": n, "void": n}
    }

Each resolution object has exactly these keys:

| key | value |
|---|---|
| clash_id | the clash id, e.g. "RQ-1131-04" |
| student_id | the student id |
| moved_paper | the code of the paper that moves |
| kept_paper | the code of the paper that stays at its main sitting |
| outcome | "Re-seated", "Referred" or "Void" |
| sitting_id | the alternative sitting id, or null |
| room | the room code, or null |
| date | "YYYY-MM-DD", or null |
| start | "HH:MM" (24-hour), or null |
| end | "HH:MM", the end of the candidate's own sitting, extra time included, or null |

For a Referred or Void clash, sitting_id, room, date, start and end are null; moved_paper and kept_paper are still given. The totals
count the resolutions by outcome and add up to the number of clashes. The timetabling system rejects a file with other keys, other
outcome words or times in another form.
