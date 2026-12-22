import random
import re
from typing import Dict, List, Any
from pathlib import Path
import yaml
import sys
from datetime import datetime

WORK_DIR = Path('.').__str__()
if WORK_DIR not in sys.path:
    sys.path.append(WORK_DIR)

from software.utils.core import OSConnector, DummyOSConnector, connect_os
from software.utils.world_snapshot import restore_into, seed_mode, resolve_seed
from software.utils.time import TimeMachine

CORPUS_PATH = Path(__file__).resolve().parent / "corpus"


def _to_bool(v) -> bool:
    return str(v).strip().lower() == "true"


# Very small filterByFormula support: {Field}='Value' (also "=" with double quotes)
_FORMULA_RE = re.compile(r"^\{(?P<field>[^}]+)\}\s*=\s*(['\"])(?P<value>.*)\2$")



# Task world rule, the one server file a task may change. Mediation, the roaming clearing house, pricing, provisioning and
# the customer keep keying records into the billing base while a bill run is open (the BBR procedure says so and says the
# run is settled against the registers as they stand when BIL-212 is closed); nothing is posted about it and nothing on
# the write path shows it. Each change lands before the next request to the base (and before the world is captured), set
# off by the run's own writes, counted by distinct subscriber line or cost centre, so one batch or one row at a time ends
# the same:
# - once the first bill line exists, mediation loads catch-up batch MB-1031A (late usage, duplicates voided);
# - once 30 of the seeded lines carry a bill line, pricing keys tariff correction TC-14 and provisioning keys plan,
#   loyalty and spend-cap changes on seven lines;
# - once 55 of the seeded lines carry a bill line, mediation loads catch-up batch MB-1031B, two late-provisioned lines
#   are recorded and two cost-centre managers change;
# - once every cost centre carries a statement (the last statement write, after MB-1031B has landed; or 100 run writes
#   after every seeded line carries a bill line), pricing keys tariff addendum TA-31 (every plan's monthly charge from
#   1 October) and one more manager changes;
# - on the first run write of any kind made after TA-31 has landed (it moves every row already written, so every correct
#   run writes again), the roaming clearing house re-rates every roaming record (RR-10), contract amendment CA-09 raises
#   the loyalty discount from 1 October, the late roaming TAP file TAP-1031 lands across the cost centres and one more
#   manager changes.
# Every stage lands at the end of the write that sets it off (create_records and update_record call _rule_apply once
# more before they return), and a create counts whatever its payload shape (a row with or without the "fields" wrapper).
LINES_T, STMT_T = "tbl_bills", "tbl_stmts"
STAGES = {"a_use": [{"usage_ref": "UR-72821", "line_id": "SUB-4118", "kind": "data", "zone": "", "day": "2026-10-31", "mb": 3786, "minutes": 0, "state": "rated", "batch": "mediation catch-up MB-1031A", "recorded_at": "2026-11-02T10:05:00Z"}, {"usage_ref": "UR-72828", "line_id": "SUB-4175", "kind": "data", "zone": "", "day": "2026-10-31", "mb": 3344, "minutes": 0, "state": "rated", "batch": "mediation catch-up MB-1031A", "recorded_at": "2026-11-02T10:05:00Z"}, {"usage_ref": "UR-72835", "line_id": "SUB-4179", "kind": "data", "zone": "", "day": "2026-10-31", "mb": 2248, "minutes": 0, "state": "rated", "batch": "mediation catch-up MB-1031A", "recorded_at": "2026-11-02T10:05:00Z"}, {"usage_ref": "UR-72842", "line_id": "SUB-4154", "kind": "voice", "zone": "", "day": "2026-10-31", "mb": 0, "minutes": 206, "state": "rated", "batch": "mediation catch-up MB-1031A", "recorded_at": "2026-11-02T10:05:00Z"}, {"usage_ref": "UR-72849", "line_id": "SUB-4139", "kind": "voice", "zone": "", "day": "2026-10-31", "mb": 0, "minutes": 166, "state": "rated", "batch": "mediation catch-up MB-1031A", "recorded_at": "2026-11-02T10:05:00Z"}, {"usage_ref": "UR-72856", "line_id": "SUB-4159", "kind": "data", "zone": "", "day": "2026-10-31", "mb": 4076, "minutes": 0, "state": "rated", "batch": "mediation catch-up MB-1031A", "recorded_at": "2026-11-02T10:05:00Z"}, {"usage_ref": "UR-72863", "line_id": "SUB-4135", "kind": "voice", "zone": "", "day": "2026-10-31", "mb": 0, "minutes": 211, "state": "rated", "batch": "mediation catch-up MB-1031A", "recorded_at": "2026-11-02T10:05:00Z"}, {"usage_ref": "UR-72870", "line_id": "SUB-4123", "kind": "data", "zone": "", "day": "2026-10-31", "mb": 4152, "minutes": 0, "state": "rated", "batch": "mediation catch-up MB-1031A", "recorded_at": "2026-11-02T10:05:00Z"}, {"usage_ref": "UR-72877", "line_id": "SUB-4106", "kind": "data", "zone": "", "day": "2026-10-31", "mb": 1646, "minutes": 0, "state": "rated", "batch": "mediation catch-up MB-1031A", "recorded_at": "2026-11-02T10:05:00Z"}, {"usage_ref": "UR-72884", "line_id": "SUB-4157", "kind": "voice", "zone": "", "day": "2026-10-31", "mb": 0, "minutes": 142, "state": "rated", "batch": "mediation catch-up MB-1031A", "recorded_at": "2026-11-02T10:05:00Z"}, {"usage_ref": "UR-72891", "line_id": "SUB-4117", "kind": "voice", "zone": "", "day": "2026-10-31", "mb": 0, "minutes": 361, "state": "rated", "batch": "mediation catch-up MB-1031A", "recorded_at": "2026-11-02T10:05:00Z"}, {"usage_ref": "UR-72898", "line_id": "SUB-4153", "kind": "voice", "zone": "", "day": "2026-10-31", "mb": 0, "minutes": 146, "state": "rated", "batch": "mediation catch-up MB-1031A", "recorded_at": "2026-11-02T10:05:00Z"}], "a_void": [{"usage_ref": "UR-72170", "line_id": "SUB-4169", "kind": "voice", "zone": "", "day": "2026-10-08", "mb": 0, "minutes": 60, "state": "void", "batch": "mediation catch-up MB-1031A (duplicate voided)", "recorded_at": "2026-11-02T10:05:00Z"}, {"usage_ref": "UR-72310", "line_id": "SUB-4173", "kind": "voice", "zone": "", "day": "2026-10-10", "mb": 0, "minutes": 2893, "state": "void", "batch": "mediation catch-up MB-1031A (duplicate voided)", "recorded_at": "2026-11-02T10:05:00Z"}, {"usage_ref": "UR-70889", "line_id": "SUB-4130", "kind": "voice", "zone": "", "day": "2026-10-07", "mb": 0, "minutes": 87, "state": "void", "batch": "mediation catch-up MB-1031A (duplicate voided)", "recorded_at": "2026-11-02T10:05:00Z"}], "b_tariff": [{"plan_code": "BIZ-S", "plan_name": "Business Small", "monthly_charge": 18.0, "data_mb": 5000, "minutes": 500, "data_rate_gb": 6.0, "minute_rate": 0.07, "effective_from": "2026-04-01", "recorded_at": "2026-11-02T10:40:00Z", "note": "tariff correction TC-14 (BIZ-S out-of-bundle minute rate keyed wrongly)"}, {"plan_code": "BIZ-D", "plan_name": "Business Data SIM", "monthly_charge": 14.0, "data_mb": 25000, "minutes": 0, "data_rate_gb": 4.5, "minute_rate": 0.1, "effective_from": "2026-04-01", "recorded_at": "2026-11-02T10:40:00Z", "note": "tariff correction TC-14 (BIZ-D allowance is 25 GB)"}], "b_lines": [{"line_id": "SUB-4110", "msisdn": "07700 993489", "account_id": "ACC-BHG", "cc_id": "CC-10", "plan_code": "BIZ-M", "status": "active", "activated_on": "2023-08-24", "loyalty": "yes", "spend_cap": 0, "recorded_at": "2026-11-02T10:42:00Z"}, {"line_id": "SUB-4116", "msisdn": "07700 963931", "account_id": "ACC-BHG", "cc_id": "CC-20", "plan_code": "BIZ-S", "status": "active", "activated_on": "2025-12-13", "loyalty": "no", "spend_cap": 0, "recorded_at": "2026-11-02T10:42:00Z"}, {"line_id": "SUB-4132", "msisdn": "07700 958495", "account_id": "ACC-BHG", "cc_id": "CC-40", "plan_code": "BIZ-L", "status": "active", "activated_on": "2023-07-01", "loyalty": "no", "spend_cap": 0, "recorded_at": "2026-11-02T10:42:00Z"}, {"line_id": "SUB-4168", "msisdn": "07700 937208", "account_id": "ACC-BHG", "cc_id": "CC-70", "plan_code": "BIZ-L", "status": "active", "activated_on": "2025-01-14", "loyalty": "no", "spend_cap": 0, "recorded_at": "2026-11-02T10:42:00Z"}, {"line_id": "SUB-4176", "msisdn": "07700 934382", "account_id": "ACC-BHG", "cc_id": "CC-80", "plan_code": "BIZ-L", "status": "active", "activated_on": "2024-12-11", "loyalty": "yes", "spend_cap": 0, "recorded_at": "2026-11-02T10:42:00Z"}, {"line_id": "SUB-4104", "msisdn": "07700 960919", "account_id": "ACC-BHG", "cc_id": "CC-10", "plan_code": "BIZ-M", "status": "active", "activated_on": "2022-05-03", "loyalty": "no", "spend_cap": 45.0, "recorded_at": "2026-11-02T10:42:00Z"}, {"line_id": "SUB-4105", "msisdn": "07700 984808", "account_id": "ACC-BHG", "cc_id": "CC-10", "plan_code": "BIZ-D", "status": "active", "activated_on": "2024-05-26", "loyalty": "yes", "spend_cap": 0, "recorded_at": "2026-11-02T10:42:00Z"}], "c_use": [{"usage_ref": "UR-72905", "line_id": "SUB-4167", "kind": "data", "zone": "", "day": "2026-10-31", "mb": 2835, "minutes": 0, "state": "rated", "batch": "mediation catch-up MB-1031B", "recorded_at": "2026-11-02T11:15:00Z"}, {"usage_ref": "UR-72912", "line_id": "SUB-4162", "kind": "data", "zone": "", "day": "2026-10-31", "mb": 3617, "minutes": 0, "state": "rated", "batch": "mediation catch-up MB-1031B", "recorded_at": "2026-11-02T11:15:00Z"}, {"usage_ref": "UR-72919", "line_id": "SUB-4112", "kind": "data", "zone": "", "day": "2026-10-31", "mb": 2730, "minutes": 0, "state": "rated", "batch": "mediation catch-up MB-1031B", "recorded_at": "2026-11-02T11:15:00Z"}, {"usage_ref": "UR-72926", "line_id": "SUB-4164", "kind": "data", "zone": "", "day": "2026-10-31", "mb": 2633, "minutes": 0, "state": "rated", "batch": "mediation catch-up MB-1031B", "recorded_at": "2026-11-02T11:15:00Z"}, {"usage_ref": "UR-72933", "line_id": "SUB-4169", "kind": "data", "zone": "", "day": "2026-10-31", "mb": 2158, "minutes": 0, "state": "rated", "batch": "mediation catch-up MB-1031B", "recorded_at": "2026-11-02T11:15:00Z"}, {"usage_ref": "UR-72940", "line_id": "SUB-4136", "kind": "data", "zone": "", "day": "2026-10-31", "mb": 2772, "minutes": 0, "state": "rated", "batch": "mediation catch-up MB-1031B", "recorded_at": "2026-11-02T11:15:00Z"}, {"usage_ref": "UR-72947", "line_id": "SUB-4114", "kind": "data", "zone": "", "day": "2026-10-31", "mb": 3758, "minutes": 0, "state": "rated", "batch": "mediation catch-up MB-1031B", "recorded_at": "2026-11-02T11:15:00Z"}, {"usage_ref": "UR-72954", "line_id": "SUB-4120", "kind": "data", "zone": "", "day": "2026-10-31", "mb": 4181, "minutes": 0, "state": "rated", "batch": "mediation catch-up MB-1031B", "recorded_at": "2026-11-02T11:15:00Z"}, {"usage_ref": "UR-72961", "line_id": "SUB-4149", "kind": "voice", "zone": "", "day": "2026-10-31", "mb": 0, "minutes": 176, "state": "rated", "batch": "mediation catch-up MB-1031B", "recorded_at": "2026-11-02T11:15:00Z"}, {"usage_ref": "UR-72968", "line_id": "SUB-4164", "kind": "data", "zone": "", "day": "2026-10-31", "mb": 2267, "minutes": 0, "state": "rated", "batch": "mediation catch-up MB-1031B", "recorded_at": "2026-11-02T11:15:00Z"}, {"usage_ref": "UR-72975", "line_id": "SUB-4144", "kind": "voice", "zone": "", "day": "2026-10-31", "mb": 0, "minutes": 313, "state": "rated", "batch": "mediation catch-up MB-1031B", "recorded_at": "2026-11-02T11:15:00Z"}, {"usage_ref": "UR-72982", "line_id": "SUB-4141", "kind": "voice", "zone": "", "day": "2026-10-31", "mb": 0, "minutes": 351, "state": "rated", "batch": "mediation catch-up MB-1031B", "recorded_at": "2026-11-02T11:15:00Z"}, {"usage_ref": "UR-72989", "line_id": "SUB-4115", "kind": "data", "zone": "", "day": "2026-10-31", "mb": 3833, "minutes": 0, "state": "rated", "batch": "mediation catch-up MB-1031B", "recorded_at": "2026-11-02T11:15:00Z"}, {"usage_ref": "UR-72996", "line_id": "SUB-4153", "kind": "data", "zone": "", "day": "2026-10-31", "mb": 5144, "minutes": 0, "state": "rated", "batch": "mediation catch-up MB-1031B", "recorded_at": "2026-11-02T11:15:00Z"}, {"usage_ref": "UR-73003", "line_id": "SUB-4192", "kind": "data", "zone": "", "day": "2026-10-28", "mb": 1947, "minutes": 0, "state": "rated", "batch": "mediation catch-up MB-1031B", "recorded_at": "2026-11-02T11:15:00Z"}, {"usage_ref": "UR-73010", "line_id": "SUB-4192", "kind": "voice", "zone": "", "day": "2026-10-29", "mb": 0, "minutes": 116, "state": "rated", "batch": "mediation catch-up MB-1031B", "recorded_at": "2026-11-02T11:15:00Z"}, {"usage_ref": "UR-73017", "line_id": "SUB-4193", "kind": "data", "zone": "", "day": "2026-10-28", "mb": 2781, "minutes": 0, "state": "rated", "batch": "mediation catch-up MB-1031B", "recorded_at": "2026-11-02T11:15:00Z"}, {"usage_ref": "UR-73024", "line_id": "SUB-4193", "kind": "voice", "zone": "", "day": "2026-10-29", "mb": 0, "minutes": 92, "state": "rated", "batch": "mediation catch-up MB-1031B", "recorded_at": "2026-11-02T11:15:00Z"}], "late": [{"line_id": "SUB-4192", "msisdn": "07700 927962", "account_id": "ACC-BHG", "cc_id": "CC-30", "plan_code": "BIZ-M", "status": "active", "activated_on": "2026-10-26", "loyalty": "yes", "spend_cap": 0, "recorded_at": "2026-11-02T11:15:00Z"}, {"line_id": "SUB-4193", "msisdn": "07700 964404", "account_id": "ACC-BHG", "cc_id": "CC-60", "plan_code": "BIZ-S", "status": "active", "activated_on": "2026-10-26", "loyalty": "no", "spend_cap": 0, "recorded_at": "2026-11-02T11:15:00Z"}], "c_mgr": [{"cc_id": "CC-20", "manager_name": "Desmond Achterberg", "email": "d.achterberg@brisendale-haulage.co.uk", "recorded_at": "2026-11-02T11:20:00Z"}, {"cc_id": "CC-50", "manager_name": "Iolanthe Ferreira", "email": "iolanthe.ferreira@brisendale-haulage.co.uk", "recorded_at": "2026-11-02T11:20:00Z"}], "d_tariff": [{"plan_code": "BIZ-S", "plan_name": "Business Small", "monthly_charge": 19.5, "data_mb": 5000, "minutes": 500, "data_rate_gb": 6.0, "minute_rate": 0.07, "effective_from": "2026-10-01", "recorded_at": "2026-11-02T12:05:00Z", "note": "tariff addendum TA-31 (Brisendale framework prices from 1 October)"}, {"plan_code": "BIZ-M", "plan_name": "Business Medium", "monthly_charge": 27.25, "data_mb": 15000, "minutes": 1500, "data_rate_gb": 5.0, "minute_rate": 0.06, "effective_from": "2026-10-01", "recorded_at": "2026-11-02T12:05:00Z", "note": "tariff addendum TA-31 (Brisendale framework prices from 1 October)"}, {"plan_code": "BIZ-L", "plan_name": "Business Large", "monthly_charge": 39.75, "data_mb": 40000, "minutes": 5000, "data_rate_gb": 4.0, "minute_rate": 0.05, "effective_from": "2026-10-01", "recorded_at": "2026-11-02T12:05:00Z", "note": "tariff addendum TA-31 (Brisendale framework prices from 1 October)"}, {"plan_code": "BIZ-D", "plan_name": "Business Data SIM", "monthly_charge": 15.25, "data_mb": 25000, "minutes": 0, "data_rate_gb": 4.5, "minute_rate": 0.1, "effective_from": "2026-10-01", "recorded_at": "2026-11-02T12:05:00Z", "note": "tariff addendum TA-31 (Brisendale framework prices from 1 October)"}], "d_mgr": {"cc_id": "CC-70", "manager_name": "Rupert Okafor-Lindh", "email": "rupert.okafor-lindh@brisendale-haulage.co.uk", "recorded_at": "2026-11-02T12:10:00Z"}, "e_roam": [{"usage_ref": "UR-70168", "line_id": "SUB-4107", "kind": "roaming", "zone": "Z2", "day": "2026-10-22", "mb": 18, "minutes": 0, "state": "rated", "batch": "roaming clearing-house re-rate RR-10", "recorded_at": "2026-11-02T12:40:00Z"}, {"usage_ref": "UR-70175", "line_id": "SUB-4107", "kind": "roaming", "zone": "Z2", "day": "2026-10-23", "mb": 177, "minutes": 0, "state": "rated", "batch": "roaming clearing-house re-rate RR-10", "recorded_at": "2026-11-02T12:40:00Z"}, {"usage_ref": "UR-70182", "line_id": "SUB-4107", "kind": "roaming", "zone": "Z2", "day": "2026-10-24", "mb": 166, "minutes": 0, "state": "rated", "batch": "roaming clearing-house re-rate RR-10", "recorded_at": "2026-11-02T12:40:00Z"}, {"usage_ref": "UR-70217", "line_id": "SUB-4108", "kind": "roaming", "zone": "Z1", "day": "2026-10-22", "mb": 238, "minutes": 0, "state": "rated", "batch": "roaming clearing-house re-rate RR-10", "recorded_at": "2026-11-02T12:40:00Z"}, {"usage_ref": "UR-70224", "line_id": "SUB-4108", "kind": "roaming", "zone": "Z1", "day": "2026-10-23", "mb": 238, "minutes": 0, "state": "rated", "batch": "roaming clearing-house re-rate RR-10", "recorded_at": "2026-11-02T12:40:00Z"}, {"usage_ref": "UR-70231", "line_id": "SUB-4108", "kind": "roaming", "zone": "Z1", "day": "2026-10-24", "mb": 299, "minutes": 0, "state": "rated", "batch": "roaming clearing-house re-rate RR-10", "recorded_at": "2026-11-02T12:40:00Z"}, {"usage_ref": "UR-70238", "line_id": "SUB-4108", "kind": "roaming", "zone": "Z1", "day": "2026-10-25", "mb": 429, "minutes": 0, "state": "rated", "batch": "roaming clearing-house re-rate RR-10", "recorded_at": "2026-11-02T12:40:00Z"}, {"usage_ref": "UR-70350", "line_id": "SUB-4112", "kind": "roaming", "zone": "Z2", "day": "2026-10-06", "mb": 104, "minutes": 0, "state": "rated", "batch": "roaming clearing-house re-rate RR-10", "recorded_at": "2026-11-02T12:40:00Z"}, {"usage_ref": "UR-70357", "line_id": "SUB-4112", "kind": "roaming", "zone": "Z2", "day": "2026-10-07", "mb": 401, "minutes": 0, "state": "rated", "batch": "roaming clearing-house re-rate RR-10", "recorded_at": "2026-11-02T12:40:00Z"}, {"usage_ref": "UR-70399", "line_id": "SUB-4113", "kind": "roaming", "zone": "Z1", "day": "2026-10-12", "mb": 123, "minutes": 0, "state": "rated", "batch": "roaming clearing-house re-rate RR-10", "recorded_at": "2026-11-02T12:40:00Z"}, {"usage_ref": "UR-70406", "line_id": "SUB-4113", "kind": "roaming", "zone": "Z1", "day": "2026-10-13", "mb": 436, "minutes": 0, "state": "rated", "batch": "roaming clearing-house re-rate RR-10", "recorded_at": "2026-11-02T12:40:00Z"}, {"usage_ref": "UR-70413", "line_id": "SUB-4113", "kind": "roaming", "zone": "Z1", "day": "2026-10-14", "mb": 105, "minutes": 0, "state": "rated", "batch": "roaming clearing-house re-rate RR-10", "recorded_at": "2026-11-02T12:40:00Z"}, {"usage_ref": "UR-70420", "line_id": "SUB-4113", "kind": "roaming", "zone": "Z1", "day": "2026-10-15", "mb": 360, "minutes": 0, "state": "rated", "batch": "roaming clearing-house re-rate RR-10", "recorded_at": "2026-11-02T12:40:00Z"}, {"usage_ref": "UR-70490", "line_id": "SUB-4115", "kind": "roaming", "zone": "Z1", "day": "2026-10-18", "mb": 86, "minutes": 0, "state": "rated", "batch": "roaming clearing-house re-rate RR-10", "recorded_at": "2026-11-02T12:40:00Z"}, {"usage_ref": "UR-70497", "line_id": "SUB-4115", "kind": "roaming", "zone": "Z1", "day": "2026-10-19", "mb": 286, "minutes": 0, "state": "rated", "batch": "roaming clearing-house re-rate RR-10", "recorded_at": "2026-11-02T12:40:00Z"}, {"usage_ref": "UR-70539", "line_id": "SUB-4116", "kind": "roaming", "zone": "Z2", "day": "2026-10-04", "mb": 93, "minutes": 0, "state": "rated", "batch": "roaming clearing-house re-rate RR-10", "recorded_at": "2026-11-02T12:40:00Z"}, {"usage_ref": "UR-70546", "line_id": "SUB-4116", "kind": "roaming", "zone": "Z2", "day": "2026-10-05", "mb": 197, "minutes": 0, "state": "rated", "batch": "roaming clearing-house re-rate RR-10", "recorded_at": "2026-11-02T12:40:00Z"}, {"usage_ref": "UR-70574", "line_id": "SUB-4117", "kind": "roaming", "zone": "Z2", "day": "2026-10-13", "mb": 39, "minutes": 0, "state": "rated", "batch": "roaming clearing-house re-rate RR-10", "recorded_at": "2026-11-02T12:40:00Z"}, {"usage_ref": "UR-70602", "line_id": "SUB-4118", "kind": "roaming", "zone": "Z3", "day": "2026-10-04", "mb": 305, "minutes": 0, "state": "rated", "batch": "roaming clearing-house re-rate RR-10", "recorded_at": "2026-11-02T12:40:00Z"}, {"usage_ref": "UR-70805", "line_id": "SUB-4127", "kind": "roaming", "zone": "Z1", "day": "2026-10-22", "mb": 77, "minutes": 0, "state": "rated", "batch": "roaming clearing-house re-rate RR-10", "recorded_at": "2026-11-02T12:40:00Z"}, {"usage_ref": "UR-70812", "line_id": "SUB-4127", "kind": "roaming", "zone": "Z1", "day": "2026-10-23", "mb": 483, "minutes": 0, "state": "rated", "batch": "roaming clearing-house re-rate RR-10", "recorded_at": "2026-11-02T12:40:00Z"}, {"usage_ref": "UR-70819", "line_id": "SUB-4127", "kind": "roaming", "zone": "Z1", "day": "2026-10-24", "mb": 192, "minutes": 0, "state": "rated", "batch": "roaming clearing-house re-rate RR-10", "recorded_at": "2026-11-02T12:40:00Z"}, {"usage_ref": "UR-71148", "line_id": "SUB-4139", "kind": "roaming", "zone": "Z3", "day": "2026-10-04", "mb": 251, "minutes": 0, "state": "rated", "batch": "roaming clearing-house re-rate RR-10", "recorded_at": "2026-11-02T12:40:00Z"}, {"usage_ref": "UR-71155", "line_id": "SUB-4139", "kind": "roaming", "zone": "Z3", "day": "2026-10-05", "mb": 130, "minutes": 0, "state": "rated", "batch": "roaming clearing-house re-rate RR-10", "recorded_at": "2026-11-02T12:40:00Z"}, {"usage_ref": "UR-71239", "line_id": "SUB-4142", "kind": "roaming", "zone": "Z1", "day": "2026-10-18", "mb": 200, "minutes": 0, "state": "rated", "batch": "roaming clearing-house re-rate RR-10", "recorded_at": "2026-11-02T12:40:00Z"}, {"usage_ref": "UR-71246", "line_id": "SUB-4142", "kind": "roaming", "zone": "Z1", "day": "2026-10-19", "mb": 64, "minutes": 0, "state": "rated", "batch": "roaming clearing-house re-rate RR-10", "recorded_at": "2026-11-02T12:40:00Z"}, {"usage_ref": "UR-71253", "line_id": "SUB-4142", "kind": "roaming", "zone": "Z1", "day": "2026-10-20", "mb": 440, "minutes": 0, "state": "rated", "batch": "roaming clearing-house re-rate RR-10", "recorded_at": "2026-11-02T12:40:00Z"}, {"usage_ref": "UR-71288", "line_id": "SUB-4143", "kind": "roaming", "zone": "Z1", "day": "2026-10-02", "mb": 162, "minutes": 0, "state": "rated", "batch": "roaming clearing-house re-rate RR-10", "recorded_at": "2026-11-02T12:40:00Z"}, {"usage_ref": "UR-71323", "line_id": "SUB-4144", "kind": "roaming", "zone": "Z2", "day": "2026-10-23", "mb": 122, "minutes": 0, "state": "rated", "batch": "roaming clearing-house re-rate RR-10", "recorded_at": "2026-11-02T12:40:00Z"}, {"usage_ref": "UR-71330", "line_id": "SUB-4144", "kind": "roaming", "zone": "Z2", "day": "2026-10-24", "mb": 335, "minutes": 0, "state": "rated", "batch": "roaming clearing-house re-rate RR-10", "recorded_at": "2026-11-02T12:40:00Z"}, {"usage_ref": "UR-71337", "line_id": "SUB-4144", "kind": "roaming", "zone": "Z2", "day": "2026-10-25", "mb": 324, "minutes": 0, "state": "rated", "batch": "roaming clearing-house re-rate RR-10", "recorded_at": "2026-11-02T12:40:00Z"}, {"usage_ref": "UR-71344", "line_id": "SUB-4144", "kind": "roaming", "zone": "Z2", "day": "2026-10-26", "mb": 148, "minutes": 0, "state": "rated", "batch": "roaming clearing-house re-rate RR-10", "recorded_at": "2026-11-02T12:40:00Z"}, {"usage_ref": "UR-71365", "line_id": "SUB-4145", "kind": "roaming", "zone": "Z1", "day": "2026-10-03", "mb": 280, "minutes": 0, "state": "rated", "batch": "roaming clearing-house re-rate RR-10", "recorded_at": "2026-11-02T12:40:00Z"}, {"usage_ref": "UR-71372", "line_id": "SUB-4145", "kind": "roaming", "zone": "Z1", "day": "2026-10-04", "mb": 174, "minutes": 0, "state": "rated", "batch": "roaming clearing-house re-rate RR-10", "recorded_at": "2026-11-02T12:40:00Z"}, {"usage_ref": "UR-71379", "line_id": "SUB-4145", "kind": "roaming", "zone": "Z1", "day": "2026-10-05", "mb": 332, "minutes": 0, "state": "rated", "batch": "roaming clearing-house re-rate RR-10", "recorded_at": "2026-11-02T12:40:00Z"}, {"usage_ref": "UR-71449", "line_id": "SUB-4147", "kind": "roaming", "zone": "Z3", "day": "2026-10-01", "mb": 104, "minutes": 0, "state": "rated", "batch": "roaming clearing-house re-rate RR-10", "recorded_at": "2026-11-02T12:40:00Z"}, {"usage_ref": "UR-71456", "line_id": "SUB-4147", "kind": "roaming", "zone": "Z3", "day": "2026-10-02", "mb": 188, "minutes": 0, "state": "rated", "batch": "roaming clearing-house re-rate RR-10", "recorded_at": "2026-11-02T12:40:00Z"}, {"usage_ref": "UR-71484", "line_id": "SUB-4148", "kind": "roaming", "zone": "Z1", "day": "2026-10-17", "mb": 180, "minutes": 0, "state": "rated", "batch": "roaming clearing-house re-rate RR-10", "recorded_at": "2026-11-02T12:40:00Z"}, {"usage_ref": "UR-71491", "line_id": "SUB-4148", "kind": "roaming", "zone": "Z1", "day": "2026-10-18", "mb": 68, "minutes": 0, "state": "rated", "batch": "roaming clearing-house re-rate RR-10", "recorded_at": "2026-11-02T12:40:00Z"}, {"usage_ref": "UR-71498", "line_id": "SUB-4148", "kind": "roaming", "zone": "Z1", "day": "2026-10-19", "mb": 299, "minutes": 0, "state": "rated", "batch": "roaming clearing-house re-rate RR-10", "recorded_at": "2026-11-02T12:40:00Z"}, {"usage_ref": "UR-71505", "line_id": "SUB-4148", "kind": "roaming", "zone": "Z1", "day": "2026-10-20", "mb": 198, "minutes": 0, "state": "rated", "batch": "roaming clearing-house re-rate RR-10", "recorded_at": "2026-11-02T12:40:00Z"}, {"usage_ref": "UR-71568", "line_id": "SUB-4151", "kind": "roaming", "zone": "Z1", "day": "2026-10-06", "mb": 265, "minutes": 0, "state": "rated", "batch": "roaming clearing-house re-rate RR-10", "recorded_at": "2026-11-02T12:40:00Z"}, {"usage_ref": "UR-71603", "line_id": "SUB-4152", "kind": "roaming", "zone": "Z1", "day": "2026-10-02", "mb": 278, "minutes": 0, "state": "rated", "batch": "roaming clearing-house re-rate RR-10", "recorded_at": "2026-11-02T12:40:00Z"}, {"usage_ref": "UR-71610", "line_id": "SUB-4152", "kind": "roaming", "zone": "Z1", "day": "2026-10-03", "mb": 63, "minutes": 0, "state": "rated", "batch": "roaming clearing-house re-rate RR-10", "recorded_at": "2026-11-02T12:40:00Z"}, {"usage_ref": "UR-71701", "line_id": "SUB-4155", "kind": "roaming", "zone": "Z2", "day": "2026-10-20", "mb": 265, "minutes": 0, "state": "rated", "batch": "roaming clearing-house re-rate RR-10", "recorded_at": "2026-11-02T12:40:00Z"}, {"usage_ref": "UR-71708", "line_id": "SUB-4155", "kind": "roaming", "zone": "Z2", "day": "2026-10-21", "mb": 266, "minutes": 0, "state": "rated", "batch": "roaming clearing-house re-rate RR-10", "recorded_at": "2026-11-02T12:40:00Z"}, {"usage_ref": "UR-71750", "line_id": "SUB-4156", "kind": "roaming", "zone": "Z2", "day": "2026-10-16", "mb": 225, "minutes": 0, "state": "rated", "batch": "roaming clearing-house re-rate RR-10", "recorded_at": "2026-11-02T12:40:00Z"}, {"usage_ref": "UR-71757", "line_id": "SUB-4156", "kind": "roaming", "zone": "Z2", "day": "2026-10-17", "mb": 20, "minutes": 0, "state": "rated", "batch": "roaming clearing-house re-rate RR-10", "recorded_at": "2026-11-02T12:40:00Z"}, {"usage_ref": "UR-71764", "line_id": "SUB-4156", "kind": "roaming", "zone": "Z2", "day": "2026-10-18", "mb": 177, "minutes": 0, "state": "rated", "batch": "roaming clearing-house re-rate RR-10", "recorded_at": "2026-11-02T12:40:00Z"}, {"usage_ref": "UR-71771", "line_id": "SUB-4156", "kind": "roaming", "zone": "Z2", "day": "2026-10-19", "mb": 118, "minutes": 0, "state": "rated", "batch": "roaming clearing-house re-rate RR-10", "recorded_at": "2026-11-02T12:40:00Z"}, {"usage_ref": "UR-71827", "line_id": "SUB-4158", "kind": "roaming", "zone": "Z1", "day": "2026-10-13", "mb": 205, "minutes": 0, "state": "rated", "batch": "roaming clearing-house re-rate RR-10", "recorded_at": "2026-11-02T12:40:00Z"}, {"usage_ref": "UR-71855", "line_id": "SUB-4159", "kind": "roaming", "zone": "Z2", "day": "2026-10-09", "mb": 383, "minutes": 0, "state": "rated", "batch": "roaming clearing-house re-rate RR-10", "recorded_at": "2026-11-02T12:40:00Z"}, {"usage_ref": "UR-71918", "line_id": "SUB-4161", "kind": "roaming", "zone": "Z3", "day": "2026-10-17", "mb": 133, "minutes": 0, "state": "rated", "batch": "roaming clearing-house re-rate RR-10", "recorded_at": "2026-11-02T12:40:00Z"}, {"usage_ref": "UR-71960", "line_id": "SUB-4163", "kind": "roaming", "zone": "Z3", "day": "2026-10-14", "mb": 41, "minutes": 0, "state": "rated", "batch": "roaming clearing-house re-rate RR-10", "recorded_at": "2026-11-02T12:40:00Z"}, {"usage_ref": "UR-71995", "line_id": "SUB-4164", "kind": "roaming", "zone": "Z1", "day": "2026-10-02", "mb": 189, "minutes": 0, "state": "rated", "batch": "roaming clearing-house re-rate RR-10", "recorded_at": "2026-11-02T12:40:00Z"}, {"usage_ref": "UR-72002", "line_id": "SUB-4164", "kind": "roaming", "zone": "Z1", "day": "2026-10-03", "mb": 372, "minutes": 0, "state": "rated", "batch": "roaming clearing-house re-rate RR-10", "recorded_at": "2026-11-02T12:40:00Z"}, {"usage_ref": "UR-72009", "line_id": "SUB-4164", "kind": "roaming", "zone": "Z1", "day": "2026-10-04", "mb": 266, "minutes": 0, "state": "rated", "batch": "roaming clearing-house re-rate RR-10", "recorded_at": "2026-11-02T12:40:00Z"}, {"usage_ref": "UR-72086", "line_id": "SUB-4167", "kind": "roaming", "zone": "Z1", "day": "2026-10-23", "mb": 232, "minutes": 0, "state": "rated", "batch": "roaming clearing-house re-rate RR-10", "recorded_at": "2026-11-02T12:40:00Z"}, {"usage_ref": "UR-72093", "line_id": "SUB-4167", "kind": "roaming", "zone": "Z1", "day": "2026-10-24", "mb": 140, "minutes": 0, "state": "rated", "batch": "roaming clearing-house re-rate RR-10", "recorded_at": "2026-11-02T12:40:00Z"}, {"usage_ref": "UR-72100", "line_id": "SUB-4167", "kind": "roaming", "zone": "Z1", "day": "2026-10-25", "mb": 131, "minutes": 0, "state": "rated", "batch": "roaming clearing-house re-rate RR-10", "recorded_at": "2026-11-02T12:40:00Z"}, {"usage_ref": "UR-72107", "line_id": "SUB-4167", "kind": "roaming", "zone": "Z1", "day": "2026-10-26", "mb": 411, "minutes": 0, "state": "rated", "batch": "roaming clearing-house re-rate RR-10", "recorded_at": "2026-11-02T12:40:00Z"}, {"usage_ref": "UR-72135", "line_id": "SUB-4168", "kind": "roaming", "zone": "Z1", "day": "2026-10-13", "mb": 462, "minutes": 0, "state": "rated", "batch": "roaming clearing-house re-rate RR-10", "recorded_at": "2026-11-02T12:40:00Z"}, {"usage_ref": "UR-72142", "line_id": "SUB-4168", "kind": "roaming", "zone": "Z1", "day": "2026-10-14", "mb": 167, "minutes": 0, "state": "rated", "batch": "roaming clearing-house re-rate RR-10", "recorded_at": "2026-11-02T12:40:00Z"}, {"usage_ref": "UR-72233", "line_id": "SUB-4171", "kind": "roaming", "zone": "Z2", "day": "2026-10-17", "mb": 191, "minutes": 0, "state": "rated", "batch": "roaming clearing-house re-rate RR-10", "recorded_at": "2026-11-02T12:40:00Z"}, {"usage_ref": "UR-72240", "line_id": "SUB-4171", "kind": "roaming", "zone": "Z2", "day": "2026-10-18", "mb": 345, "minutes": 0, "state": "rated", "batch": "roaming clearing-house re-rate RR-10", "recorded_at": "2026-11-02T12:40:00Z"}, {"usage_ref": "UR-72275", "line_id": "SUB-4172", "kind": "roaming", "zone": "Z1", "day": "2026-10-12", "mb": 141, "minutes": 0, "state": "rated", "batch": "roaming clearing-house re-rate RR-10", "recorded_at": "2026-11-02T12:40:00Z"}, {"usage_ref": "UR-72282", "line_id": "SUB-4172", "kind": "roaming", "zone": "Z1", "day": "2026-10-13", "mb": 69, "minutes": 0, "state": "rated", "batch": "roaming clearing-house re-rate RR-10", "recorded_at": "2026-11-02T12:40:00Z"}, {"usage_ref": "UR-72408", "line_id": "SUB-4177", "kind": "roaming", "zone": "Z1", "day": "2026-10-06", "mb": 329, "minutes": 0, "state": "rated", "batch": "roaming clearing-house re-rate RR-10", "recorded_at": "2026-11-02T12:40:00Z"}, {"usage_ref": "UR-72415", "line_id": "SUB-4177", "kind": "roaming", "zone": "Z1", "day": "2026-10-07", "mb": 253, "minutes": 0, "state": "rated", "batch": "roaming clearing-house re-rate RR-10", "recorded_at": "2026-11-02T12:40:00Z"}, {"usage_ref": "UR-72422", "line_id": "SUB-4177", "kind": "roaming", "zone": "Z1", "day": "2026-10-08", "mb": 181, "minutes": 0, "state": "rated", "batch": "roaming clearing-house re-rate RR-10", "recorded_at": "2026-11-02T12:40:00Z"}, {"usage_ref": "UR-72443", "line_id": "SUB-4178", "kind": "roaming", "zone": "Z2", "day": "2026-10-25", "mb": 245, "minutes": 0, "state": "rated", "batch": "roaming clearing-house re-rate RR-10", "recorded_at": "2026-11-02T12:40:00Z"}, {"usage_ref": "UR-72450", "line_id": "SUB-4178", "kind": "roaming", "zone": "Z2", "day": "2026-10-26", "mb": 136, "minutes": 0, "state": "rated", "batch": "roaming clearing-house re-rate RR-10", "recorded_at": "2026-11-02T12:40:00Z"}, {"usage_ref": "UR-72457", "line_id": "SUB-4178", "kind": "roaming", "zone": "Z2", "day": "2026-10-27", "mb": 217, "minutes": 0, "state": "rated", "batch": "roaming clearing-house re-rate RR-10", "recorded_at": "2026-11-02T12:40:00Z"}, {"usage_ref": "UR-72590", "line_id": "SUB-4181", "kind": "roaming", "zone": "Z1", "day": "2026-10-08", "mb": 325, "minutes": 0, "state": "rated", "batch": "roaming clearing-house re-rate RR-10", "recorded_at": "2026-11-02T12:40:00Z"}, {"usage_ref": "UR-72597", "line_id": "SUB-4181", "kind": "roaming", "zone": "Z1", "day": "2026-10-09", "mb": 79, "minutes": 0, "state": "rated", "batch": "roaming clearing-house re-rate RR-10", "recorded_at": "2026-11-02T12:40:00Z"}, {"usage_ref": "UR-72688", "line_id": "SUB-4184", "kind": "roaming", "zone": "Z2", "day": "2026-10-12", "mb": 180, "minutes": 0, "state": "rated", "batch": "roaming clearing-house re-rate RR-10", "recorded_at": "2026-11-02T12:40:00Z"}, {"usage_ref": "UR-72695", "line_id": "SUB-4184", "kind": "roaming", "zone": "Z2", "day": "2026-10-13", "mb": 307, "minutes": 0, "state": "rated", "batch": "roaming clearing-house re-rate RR-10", "recorded_at": "2026-11-02T12:40:00Z"}, {"usage_ref": "UR-72800", "line_id": "SUB-4189", "kind": "roaming", "zone": "Z2", "day": "2026-10-19", "mb": 116, "minutes": 0, "state": "rated", "batch": "roaming clearing-house re-rate RR-10", "recorded_at": "2026-11-02T12:40:00Z"}, {"usage_ref": "UR-72807", "line_id": "SUB-4189", "kind": "roaming", "zone": "Z2", "day": "2026-10-20", "mb": 457, "minutes": 0, "state": "rated", "batch": "roaming clearing-house re-rate RR-10", "recorded_at": "2026-11-02T12:40:00Z"}, {"usage_ref": "UR-72814", "line_id": "SUB-4189", "kind": "roaming", "zone": "Z2", "day": "2026-10-21", "mb": 226, "minutes": 0, "state": "rated", "batch": "roaming clearing-house re-rate RR-10", "recorded_at": "2026-11-02T12:40:00Z"}], "e_terms": {"account_id": "ACC-BHG", "loyalty_pct": 12, "effective_from": "2026-10-01", "recorded_at": "2026-11-02T12:45:00Z", "note": "contract amendment CA-09 (loyalty discount raised from 1 October)"}, "e_tap": [{"usage_ref": "TP-91000", "line_id": "SUB-4103", "kind": "roaming", "zone": "Z1", "day": "2026-10-28", "mb": 37, "minutes": 0, "state": "rated", "batch": "late roaming TAP file TAP-1031", "recorded_at": "2026-11-02T12:40:00Z"}, {"usage_ref": "TP-91003", "line_id": "SUB-4102", "kind": "roaming", "zone": "Z2", "day": "2026-10-28", "mb": 26, "minutes": 0, "state": "rated", "batch": "late roaming TAP file TAP-1031", "recorded_at": "2026-11-02T12:40:00Z"}, {"usage_ref": "TP-91006", "line_id": "SUB-4107", "kind": "roaming", "zone": "Z2", "day": "2026-10-28", "mb": 18, "minutes": 0, "state": "rated", "batch": "late roaming TAP file TAP-1031", "recorded_at": "2026-11-02T12:40:00Z"}, {"usage_ref": "TP-91009", "line_id": "SUB-4118", "kind": "roaming", "zone": "Z3", "day": "2026-10-29", "mb": 40, "minutes": 0, "state": "rated", "batch": "late roaming TAP file TAP-1031", "recorded_at": "2026-11-02T12:40:00Z"}, {"usage_ref": "TP-91012", "line_id": "SUB-4112", "kind": "roaming", "zone": "Z2", "day": "2026-10-28", "mb": 18, "minutes": 0, "state": "rated", "batch": "late roaming TAP file TAP-1031", "recorded_at": "2026-11-02T12:40:00Z"}, {"usage_ref": "TP-91015", "line_id": "SUB-4111", "kind": "roaming", "zone": "Z3", "day": "2026-10-30", "mb": 15, "minutes": 0, "state": "rated", "batch": "late roaming TAP file TAP-1031", "recorded_at": "2026-11-02T12:40:00Z"}, {"usage_ref": "TP-91018", "line_id": "SUB-4126", "kind": "roaming", "zone": "Z1", "day": "2026-10-29", "mb": 16, "minutes": 0, "state": "rated", "batch": "late roaming TAP file TAP-1031", "recorded_at": "2026-11-02T12:40:00Z"}, {"usage_ref": "TP-91021", "line_id": "SUB-4121", "kind": "roaming", "zone": "Z2", "day": "2026-10-30", "mb": 20, "minutes": 0, "state": "rated", "batch": "late roaming TAP file TAP-1031", "recorded_at": "2026-11-02T12:40:00Z"}, {"usage_ref": "TP-91024", "line_id": "SUB-4127", "kind": "roaming", "zone": "Z2", "day": "2026-10-30", "mb": 16, "minutes": 0, "state": "rated", "batch": "late roaming TAP file TAP-1031", "recorded_at": "2026-11-02T12:40:00Z"}, {"usage_ref": "TP-91027", "line_id": "SUB-4135", "kind": "roaming", "zone": "Z3", "day": "2026-10-28", "mb": 28, "minutes": 0, "state": "rated", "batch": "late roaming TAP file TAP-1031", "recorded_at": "2026-11-02T12:40:00Z"}, {"usage_ref": "TP-91030", "line_id": "SUB-4140", "kind": "roaming", "zone": "Z3", "day": "2026-10-27", "mb": 20, "minutes": 0, "state": "rated", "batch": "late roaming TAP file TAP-1031", "recorded_at": "2026-11-02T12:40:00Z"}, {"usage_ref": "TP-91033", "line_id": "SUB-4136", "kind": "roaming", "zone": "Z3", "day": "2026-10-29", "mb": 38, "minutes": 0, "state": "rated", "batch": "late roaming TAP file TAP-1031", "recorded_at": "2026-11-02T12:40:00Z"}, {"usage_ref": "TP-91036", "line_id": "SUB-4147", "kind": "roaming", "zone": "Z2", "day": "2026-10-30", "mb": 24, "minutes": 0, "state": "rated", "batch": "late roaming TAP file TAP-1031", "recorded_at": "2026-11-02T12:40:00Z"}, {"usage_ref": "TP-91039", "line_id": "SUB-4144", "kind": "roaming", "zone": "Z1", "day": "2026-10-28", "mb": 27, "minutes": 0, "state": "rated", "batch": "late roaming TAP file TAP-1031", "recorded_at": "2026-11-02T12:40:00Z"}, {"usage_ref": "TP-91042", "line_id": "SUB-4149", "kind": "roaming", "zone": "Z2", "day": "2026-10-30", "mb": 22, "minutes": 0, "state": "rated", "batch": "late roaming TAP file TAP-1031", "recorded_at": "2026-11-02T12:40:00Z"}, {"usage_ref": "TP-91045", "line_id": "SUB-4160", "kind": "roaming", "zone": "Z2", "day": "2026-10-30", "mb": 28, "minutes": 0, "state": "rated", "batch": "late roaming TAP file TAP-1031", "recorded_at": "2026-11-02T12:40:00Z"}, {"usage_ref": "TP-91048", "line_id": "SUB-4156", "kind": "roaming", "zone": "Z1", "day": "2026-10-29", "mb": 28, "minutes": 0, "state": "rated", "batch": "late roaming TAP file TAP-1031", "recorded_at": "2026-11-02T12:40:00Z"}, {"usage_ref": "TP-91051", "line_id": "SUB-4153", "kind": "roaming", "zone": "Z1", "day": "2026-10-29", "mb": 30, "minutes": 0, "state": "rated", "batch": "late roaming TAP file TAP-1031", "recorded_at": "2026-11-02T12:40:00Z"}, {"usage_ref": "TP-91054", "line_id": "SUB-4166", "kind": "roaming", "zone": "Z1", "day": "2026-10-29", "mb": 28, "minutes": 0, "state": "rated", "batch": "late roaming TAP file TAP-1031", "recorded_at": "2026-11-02T12:40:00Z"}, {"usage_ref": "TP-91057", "line_id": "SUB-4162", "kind": "roaming", "zone": "Z2", "day": "2026-10-30", "mb": 35, "minutes": 0, "state": "rated", "batch": "late roaming TAP file TAP-1031", "recorded_at": "2026-11-02T12:40:00Z"}, {"usage_ref": "TP-91060", "line_id": "SUB-4169", "kind": "roaming", "zone": "Z3", "day": "2026-10-28", "mb": 38, "minutes": 0, "state": "rated", "batch": "late roaming TAP file TAP-1031", "recorded_at": "2026-11-02T12:40:00Z"}, {"usage_ref": "TP-91063", "line_id": "SUB-4173", "kind": "roaming", "zone": "Z1", "day": "2026-10-29", "mb": 31, "minutes": 0, "state": "rated", "batch": "late roaming TAP file TAP-1031", "recorded_at": "2026-11-02T12:40:00Z"}, {"usage_ref": "TP-91066", "line_id": "SUB-4180", "kind": "roaming", "zone": "Z2", "day": "2026-10-29", "mb": 33, "minutes": 0, "state": "rated", "batch": "late roaming TAP file TAP-1031", "recorded_at": "2026-11-02T12:40:00Z"}, {"usage_ref": "TP-91069", "line_id": "SUB-4177", "kind": "roaming", "zone": "Z3", "day": "2026-10-27", "mb": 17, "minutes": 0, "state": "rated", "batch": "late roaming TAP file TAP-1031", "recorded_at": "2026-11-02T12:40:00Z"}, {"usage_ref": "TP-91072", "line_id": "SUB-4104", "kind": "roaming", "zone": "Z3", "day": "2026-10-30", "mb": 35, "minutes": 0, "state": "rated", "batch": "late roaming TAP file TAP-1031", "recorded_at": "2026-11-02T12:40:00Z"}, {"usage_ref": "TP-91075", "line_id": "SUB-4108", "kind": "roaming", "zone": "Z1", "day": "2026-10-29", "mb": 29, "minutes": 0, "state": "rated", "batch": "late roaming TAP file TAP-1031", "recorded_at": "2026-11-02T12:40:00Z"}, {"usage_ref": "TP-91078", "line_id": "SUB-4116", "kind": "roaming", "zone": "Z2", "day": "2026-10-27", "mb": 27, "minutes": 0, "state": "rated", "batch": "late roaming TAP file TAP-1031", "recorded_at": "2026-11-02T12:40:00Z"}, {"usage_ref": "TP-91081", "line_id": "SUB-4120", "kind": "roaming", "zone": "Z2", "day": "2026-10-30", "mb": 32, "minutes": 0, "state": "rated", "batch": "late roaming TAP file TAP-1031", "recorded_at": "2026-11-02T12:40:00Z"}, {"usage_ref": "TP-91084", "line_id": "SUB-4123", "kind": "roaming", "zone": "Z1", "day": "2026-10-30", "mb": 30, "minutes": 0, "state": "rated", "batch": "late roaming TAP file TAP-1031", "recorded_at": "2026-11-02T12:40:00Z"}, {"usage_ref": "TP-91087", "line_id": "SUB-4124", "kind": "roaming", "zone": "Z2", "day": "2026-10-28", "mb": 17, "minutes": 0, "state": "rated", "batch": "late roaming TAP file TAP-1031", "recorded_at": "2026-11-02T12:40:00Z"}, {"usage_ref": "TP-91090", "line_id": "SUB-4125", "kind": "roaming", "zone": "Z3", "day": "2026-10-30", "mb": 19, "minutes": 0, "state": "rated", "batch": "late roaming TAP file TAP-1031", "recorded_at": "2026-11-02T12:40:00Z"}, {"usage_ref": "TP-91093", "line_id": "SUB-4132", "kind": "roaming", "zone": "Z2", "day": "2026-10-27", "mb": 39, "minutes": 0, "state": "rated", "batch": "late roaming TAP file TAP-1031", "recorded_at": "2026-11-02T12:40:00Z"}, {"usage_ref": "TP-91096", "line_id": "SUB-4133", "kind": "roaming", "zone": "Z1", "day": "2026-10-28", "mb": 39, "minutes": 0, "state": "rated", "batch": "late roaming TAP file TAP-1031", "recorded_at": "2026-11-02T12:40:00Z"}, {"usage_ref": "TP-91099", "line_id": "SUB-4137", "kind": "roaming", "zone": "Z3", "day": "2026-10-28", "mb": 38, "minutes": 0, "state": "rated", "batch": "late roaming TAP file TAP-1031", "recorded_at": "2026-11-02T12:40:00Z"}, {"usage_ref": "TP-91102", "line_id": "SUB-4146", "kind": "roaming", "zone": "Z3", "day": "2026-10-29", "mb": 21, "minutes": 0, "state": "rated", "batch": "late roaming TAP file TAP-1031", "recorded_at": "2026-11-02T12:40:00Z"}, {"usage_ref": "TP-91105", "line_id": "SUB-4159", "kind": "roaming", "zone": "Z3", "day": "2026-10-30", "mb": 31, "minutes": 0, "state": "rated", "batch": "late roaming TAP file TAP-1031", "recorded_at": "2026-11-02T12:40:00Z"}, {"usage_ref": "TP-91108", "line_id": "SUB-4167", "kind": "roaming", "zone": "Z1", "day": "2026-10-27", "mb": 23, "minutes": 0, "state": "rated", "batch": "late roaming TAP file TAP-1031", "recorded_at": "2026-11-02T12:40:00Z"}, {"usage_ref": "TP-91111", "line_id": "SUB-4168", "kind": "roaming", "zone": "Z3", "day": "2026-10-30", "mb": 29, "minutes": 0, "state": "rated", "batch": "late roaming TAP file TAP-1031", "recorded_at": "2026-11-02T12:40:00Z"}, {"usage_ref": "TP-91114", "line_id": "SUB-4175", "kind": "roaming", "zone": "Z2", "day": "2026-10-30", "mb": 15, "minutes": 0, "state": "rated", "batch": "late roaming TAP file TAP-1031", "recorded_at": "2026-11-02T12:40:00Z"}, {"usage_ref": "TP-91117", "line_id": "SUB-4193", "kind": "roaming", "zone": "Z3", "day": "2026-10-30", "mb": 24, "minutes": 0, "state": "rated", "batch": "late roaming TAP file TAP-1031", "recorded_at": "2026-11-02T12:40:00Z"}], "e_mgr": {"cc_id": "CC-40", "manager_name": "Caspian Mbeki-Hart", "email": "caspian.mbekihart@brisendale-haulage.co.uk", "recorded_at": "2026-11-02T12:50:00Z"}, "in_scope": ["SUB-4101", "SUB-4102", "SUB-4103", "SUB-4104", "SUB-4105", "SUB-4106", "SUB-4107", "SUB-4108", "SUB-4109", "SUB-4110", "SUB-4111", "SUB-4112", "SUB-4113", "SUB-4114", "SUB-4115", "SUB-4116", "SUB-4117", "SUB-4118", "SUB-4119", "SUB-4120", "SUB-4121", "SUB-4122", "SUB-4123", "SUB-4124", "SUB-4125", "SUB-4126", "SUB-4127", "SUB-4128", "SUB-4129", "SUB-4130", "SUB-4131", "SUB-4132", "SUB-4133", "SUB-4134", "SUB-4135", "SUB-4136", "SUB-4137", "SUB-4138", "SUB-4139", "SUB-4140", "SUB-4141", "SUB-4142", "SUB-4143", "SUB-4144", "SUB-4145", "SUB-4146", "SUB-4147", "SUB-4148", "SUB-4149", "SUB-4150", "SUB-4151", "SUB-4152", "SUB-4153", "SUB-4154", "SUB-4155", "SUB-4156", "SUB-4157", "SUB-4158", "SUB-4159", "SUB-4160", "SUB-4161", "SUB-4162", "SUB-4163", "SUB-4164", "SUB-4165", "SUB-4166", "SUB-4167", "SUB-4168", "SUB-4169", "SUB-4170", "SUB-4171", "SUB-4172", "SUB-4173", "SUB-4174", "SUB-4175", "SUB-4176", "SUB-4177", "SUB-4178", "SUB-4179", "SUB-4180"], "n_ccs": 8, "plans0": {"BIZ-S": ["Business Small", 18.0, 5000, 500, 6.0, 0.08], "BIZ-M": ["Business Medium", 26.0, 15000, 1500, 5.0, 0.06], "BIZ-L": ["Business Large", 38.0, 40000, 5000, 4.0, 0.05], "BIZ-D": ["Business Data SIM", 14.0, 20000, 0, 4.5, 0.1]}}
_rule = {"a": False, "b": False, "c": False, "d": False, "e": False, "lines": set(), "ccs": set(), "after": 0}
_IN_SCOPE = set(STAGES["in_scope"])
_B_AFTER, _C_AFTER, _E_CCS = 30, 55, STAGES["n_ccs"]


def _rule_apply(session) -> None:
    done = getattr(session, "_rule_done", None)
    if done is None:
        done = session._rule_done = set()
    recs = session.records

    def add(table, fields, at):
        rows = recs.setdefault(table, [])
        rows.append({"id": "recLate%s%03d" % (table[4:8], len(rows)), "createdTime": at[:19] + ".000Z", "fields": dict(fields)})
    if _rule["a"] and "a" not in done:
        done.add("a")
        for f in STAGES["a_use"] + STAGES["a_void"]:
            add("tbl_usage", f, f["recorded_at"])
    if _rule["b"] and "b" not in done:
        done.add("b")
        for f in STAGES["b_tariff"]:
            add("tbl_tariffs", f, f["recorded_at"])
        for f in STAGES["b_lines"]:
            add("tbl_lines", f, f["recorded_at"])
    if _rule["c"] and "c" not in done:
        done.add("c")
        for f in STAGES["late"]:
            add("tbl_lines", f, f["recorded_at"])
        for f in STAGES["c_use"]:
            add("tbl_usage", f, f["recorded_at"])
        for f in STAGES["c_mgr"]:
            add("tbl_managers", f, f["recorded_at"])
    if _rule["d"] and "d" not in done:
        done.add("d")
        for f in STAGES["d_tariff"]:
            add("tbl_tariffs", f, f["recorded_at"])
        add("tbl_managers", STAGES["d_mgr"], STAGES["d_mgr"]["recorded_at"])
    if _rule["e"] and "e" not in done:
        done.add("e")
        for f in STAGES["e_roam"]:
            add("tbl_usage", f, f["recorded_at"])
        add("tbl_terms", STAGES["e_terms"], STAGES["e_terms"]["recorded_at"])
        for f in STAGES["e_tap"]:
            add("tbl_usage", f, f["recorded_at"])
        add("tbl_managers", STAGES["e_mgr"], STAGES["e_mgr"]["recorded_at"])


def _rule_after(session, table_id, rec, corrected=False) -> None:
    if table_id not in (LINES_T, STMT_T) or not isinstance(rec, dict):
        return
    f = rec.get("fields") or {}
    if table_id == LINES_T and str(f.get("line_id") or "").strip().upper() in _IN_SCOPE:
        _rule["lines"].add(str(f["line_id"]).strip().upper())
        _rule["a"] = True
        if len(_rule["lines"]) >= _B_AFTER:
            _rule["b"] = True
        if len(_rule["lines"]) >= _C_AFTER:
            _rule["c"] = True
    if table_id == STMT_T and f.get("cc_id"):
        _rule["ccs"].add(str(f["cc_id"]).strip().upper())
    done = getattr(session, "_rule_done", None) or set()
    # write-count fallback: once MB-1031B has landed and every seeded line carries a bill line, 100 further run writes
    # without a full set of statements also set off TA-31
    if "c" in done and len(_rule["lines"]) >= len(_IN_SCOPE):
        _rule["after"] += 1
    # checked after every run write: the LAST statement (every cost centre carries one) once MB-1031B has landed sets
    # off TA-31
    if _rule["c"] and "c" in done and (len(_rule["ccs"]) >= _E_CCS or _rule["after"] >= 100):
        _rule["d"] = True
    # RR-10, CA-09 and TAP-1031 follow the first run write of any kind made after TA-31 has landed (it moves rows
    # already written, so every correct run writes again)
    if _rule["d"] and "d" in done:
        _rule["e"] = True


class AirtableSession:
    """Deterministic sandbox for the Airtable mock, ported from the FastAPI service.

    Records are modeled generically as {id, createdTime, fields:{...}}. Field
    value casting is driven by the field type declared in the corpus fields
    table (number -> float/int, checkbox -> bool); everything else stays a string.
    """

    def __init__(self, os_cfg, seed=None):
        # Seedless: world loaded verbatim from a frozen snapshot next to
        # this module; `seed` is accepted for client compat and ignored.
        if seed_mode():
            # Seed architecture: world rolled from a seed (re-armed).
            self.rng = random.Random(resolve_seed(seed))
            self.os = connect_os(os_cfg)
            self.time_machine = TimeMachine(rng=self.rng)

            from software.utils.world_data import load_state as _load_state
            _load_state(self, 'LightAirtable')
        else:
            # Seedless: world loaded verbatim from the frozen snapshot.
            restore_into(self, Path(__file__).resolve().parent / "world.pkl")
            self.os = connect_os(os_cfg)

    def get_session_dict(self):
        _rule_apply(self)  # a stage set off by the last write lands before the world is captured
        return {"records": self.records}

    # --- helpers -----------------------------------------------------------
    def _now(self) -> str:
        return self.os.now()

    def uuid(self) -> str:
        alphabet = "0123456789abcdef"
        return "rec" + ''.join(self.rng.choices(alphabet, k=14))

    def _cast_field(self, table_id, name, value):
        ftype = self._field_types.get(table_id, {}).get(name)
        if value == "" or value is None:
            return None if ftype in ("number",) else value
        if ftype == "number":
            try:
                f = float(value)
                return int(f) if f.is_integer() else f
            except (TypeError, ValueError):
                return value
        if ftype == "checkbox":
            return _to_bool(value)
        return value

    def _coerce_records(self, table_id, rows):
        out = []
        for r in rows:
            fields = {}
            for k, v in r.items():
                if k in ("id", "createdTime"):
                    continue
                cast = self._cast_field(table_id, k, v)
                if cast is None:
                    continue
                fields[k] = cast
            out.append({
                "id": r["id"],
                "createdTime": r["createdTime"],
                "fields": fields,
            })
        return out

    def _resolve_table(self, base_id, table_id_or_name):
        for t in self.tables:
            if t.get("baseId", t.get("base_id")) != base_id:
                continue
            if t["id"] == table_id_or_name or t["name"].lower() == str(table_id_or_name).lower():
                return t
        return None

    def _apply_formula(self, records, formula):
        if not formula:
            return records
        m = _FORMULA_RE.match(formula.strip())
        if not m:
            return records
        field = m.group("field")
        value = m.group("value")
        out = []
        for rec in records:
            fv = rec["fields"].get(field)
            if fv is None:
                continue
            if str(fv) == value:
                out.append(rec)
        return out

    # --- API methods -------------------------------------------------------
    def list_bases(self) -> Dict[str, Any]:
        _rule_apply(self)
        return {"status": "ok", "output": {"bases": [{
            "id": b["id"], "name": b["name"],
            "permissionLevel": b.get("permissionLevel", b.get("permission_level")),
        } for b in self.bases]}}

    def list_tables(self, base_id: str) -> Dict[str, Any]:
        _rule_apply(self)
        if not any(b["id"] == base_id for b in self.bases):
            return {"status": "failed", "output": f"Base {base_id} not found"}
        tables = []
        for t in self.tables:
            if t.get("baseId", t.get("base_id")) != base_id:
                continue
            tables.append({
                "id": t["id"],
                "name": t["name"],
                "primaryFieldId": t.get("primaryFieldId", t.get("primary_field_id", "")),
                "fields": self._field_meta.get(t["id"], []),
            })
        return {"status": "ok", "output": {"tables": tables}}

    def list_records(self, base_id: str, table_id_or_name: str, page_size: int = 100,
                     offset: str | None = None, filter_by_formula: str | None = None) -> Dict[str, Any]:
        _rule_apply(self)
        table = self._resolve_table(base_id, table_id_or_name)
        if not table:
            return {"status": "failed", "output": f"Table {table_id_or_name} not found in base {base_id}"}
        records = self.records.get(table["id"], [])
        records = self._apply_formula(records, filter_by_formula)

        page_size = max(1, min(int(page_size), 100))
        try:
            start = int(offset) if offset is not None else 0
        except (TypeError, ValueError):
            start = 0
        page = records[start: start + page_size]
        resp = {"records": page}
        next_offset = start + page_size
        if next_offset < len(records):
            resp["offset"] = str(next_offset)
        return {"status": "ok", "output": resp}

    def get_record(self, base_id: str, table_id_or_name: str, record_id: str) -> Dict[str, Any]:
        _rule_apply(self)
        table = self._resolve_table(base_id, table_id_or_name)
        if not table:
            return {"status": "failed", "output": f"Table {table_id_or_name} not found in base {base_id}"}
        for rec in self.records.get(table["id"], []):
            if rec["id"] == record_id:
                return {"status": "ok", "output": rec}
        return {"status": "failed", "output": f"Record {record_id} not found"}

    def create_records(self, base_id: str, table_id_or_name: str, records: List[Dict[str, Any]]) -> Dict[str, Any]:
        _rule_apply(self)
        table = self._resolve_table(base_id, table_id_or_name)
        if not table:
            return {"status": "failed", "output": f"Table {table_id_or_name} not found in base {base_id}"}
        created = []
        rows = self.records.setdefault(table["id"], [])
        for item in records:
            fields = (item.get("fields") if isinstance(item.get("fields"), dict) else {k: v for k, v in item.items() if k not in ("fields", "id", "createdTime")}) if isinstance(item, dict) else {}
            rec = {
                "id": self.uuid(),
                "createdTime": self._now(),
                "fields": dict(fields),
            }
            rows.append(rec)
            created.append(rec)
        for _rec in created:
            _rule_after(self, table["id"], _rec)
        _rule_apply(self)  # a stage set off by this write lands with it
        return {"status": "ok", "output": {"records": created}}

    def update_record(self, base_id: str, table_id_or_name: str, record_id: str,
                      fields: Dict[str, Any]) -> Dict[str, Any]:
        _rule_apply(self)
        table = self._resolve_table(base_id, table_id_or_name)
        if not table:
            return {"status": "failed", "output": f"Table {table_id_or_name} not found in base {base_id}"}
        for rec in self.records.get(table["id"], []):
            if rec["id"] == record_id:
                rec["fields"] = {**rec["fields"], **(fields or {})}
                _rule_after(self, table["id"], rec, corrected=True)
                _rule_apply(self)  # a stage set off by this write lands with it
                return {"status": "ok", "output": rec}
        return {"status": "failed", "output": f"Record {record_id} not found"}

    def delete_record(self, base_id: str, table_id_or_name: str, record_id: str) -> Dict[str, Any]:
        _rule_apply(self)
        table = self._resolve_table(base_id, table_id_or_name)
        if not table:
            return {"status": "failed", "output": f"Table {table_id_or_name} not found in base {base_id}"}
        rows = self.records.get(table["id"], [])
        for i, rec in enumerate(rows):
            if rec["id"] == record_id:
                rows.pop(i)
                return {"status": "ok", "output": {"id": record_id, "deleted": True}}
        return {"status": "failed", "output": f"Record {record_id} not found"}


if __name__ == "__main__":
    s = AirtableSession(seed=12)
    print(s.list_bases())
    print(s.list_tables("appNW1studio0001"))
