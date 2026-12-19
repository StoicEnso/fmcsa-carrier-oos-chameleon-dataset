"""Summarize state-level FMCSA cohort OOS rates and verdict-engine flags."""
import csv
from pathlib import Path

CSV_PATH = Path(__file__).resolve().parent.parent / "data" / "carrier-oos-chameleon.csv"

with CSV_PATH.open(newline="", encoding="utf-8") as f:
    rows = list(csv.DictReader(f))

carriers = sum(int(r["carrier_records"]) for r in rows)
v_insp = sum(int(r["vehicle_inspections_24m"]) for r in rows)
v_oos = sum(int(r["vehicle_oos_24m"]) for r in rows)
d_insp = sum(int(r["driver_inspections_24m"]) for r in rows)
d_oos = sum(int(r["driver_oos_24m"]) for r in rows)
auth = sum(int(r["authority_notice_carriers"]) for r in rows)
shared = sum(int(r["shared_contact_flag_carriers"]) for r in rows)

print(f"States: {len(rows)} | Carriers: {carriers}")
print(f"Vehicle OOS (24m): {v_oos:,} / {v_insp:,} ({100*v_oos/v_insp:.2f}%)")
print(f"Driver OOS (24m):  {d_oos:,} / {d_insp:,} ({100*d_oos/d_insp:.2f}%)")
print(f"Authority notice carriers: {auth} | Shared contact flag carriers: {shared}")
print()
print("Top 10 states by vehicle inspection denominator:")
top = sorted(rows, key=lambda r: -int(r["vehicle_inspections_24m"]))[:10]
for r in top:
    print(f"  {r['state_code']} ({r['state_name']}): {r['vehicle_oos_24m']}/{r['vehicle_inspections_24m']} ({r['vehicle_oos_pct']}%)")
