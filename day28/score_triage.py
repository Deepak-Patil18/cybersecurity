#!/usr/bin/env python3
"""Usage: python3 score_triage.py my_triage.csv      (columns: id,verdict,priority)
verdict is TP (real threat), FP (benign / false positive) or MORE (needs more information); priority is P1-P4."""
import sys, csv, json, base64
KEY = json.loads(base64.b64decode("eyJRLTAxIjogWyJGUCIsICJQNCJdLCAiUS0wMiI6IFsiVFAiLCAiUDIiXSwgIlEtMDMiOiBbIkZQIiwgIlA0Il0sICJRLTA0IjogWyJUUCIsICJQMSJdLCAiUS0wNSI6IFsiVFAiLCAiUDEiXSwgIlEtMDYiOiBbIkZQIiwgIlA0Il0sICJRLTA3IjogWyJUUCIsICJQMyJdLCAiUS0wOCI6IFsiTU9SRSIsICJQMiJdLCAiUS0wOSI6IFsiRlAiLCAiUDQiXSwgIlEtMTAiOiBbIlRQIiwgIlAyIl0sICJRLTExIjogWyJUUCIsICJQMSJdLCAiUS0xMiI6IFsiRlAiLCAiUDQiXX0=").decode())
mine = {r["id"].strip(): (r["verdict"].strip().upper(), r["priority"].strip().upper()) for r in csv.DictReader(open(sys.argv[1]))}
score, critical = 0, []
for qid, (v, p) in KEY.items():
    mv, mp = mine.get(qid, ("-", "-"))
    pts = (2 if mv == v else 0) + (1 if mp == p else 0)
    score += pts
    mark = "OK " if pts == 3 else "-- "
    note = ""
    if v == "TP" and mv == "FP": critical.append(qid); note = "  MISSED A REAL THREAT"
    print(f"{mark}{qid}: you said {mv}/{mp}, expected {v}/{p}  ({pts}/3){note}")
print(f"\nScore: {score}/{3*len(KEY)}")
if critical: print("Critical misses (real threat marked benign):", ", ".join(critical))
