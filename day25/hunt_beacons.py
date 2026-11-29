#!/usr/bin/env python3
"""Usage: python3 hunt_beacons.py web_logs.csv [min_events] [max_cv]
Finds host->domain pairs that connect at regular intervals (beaconing)."""
import sys, csv, statistics
from collections import defaultdict
min_events = int(sys.argv[2]) if len(sys.argv) > 2 else 10
max_cv = float(sys.argv[3]) if len(sys.argv) > 3 else 0.25
ALLOW = {"updates.vendor.example"}              # known-good periodic traffic
pairs = defaultdict(list)
for r in csv.DictReader(open(sys.argv[1])):
    pairs[(r["host"], r["domain"])].append(int(r["time_seconds"]))
print(f"{'host':8} {'domain':32} {'events':>6} {'avg gap(s)':>10} {'CV':>5}")
for (host, domain), times in sorted(pairs.items()):
    if domain in ALLOW or len(times) < min_events: continue
    times.sort()
    gaps = [b - a for a, b in zip(times, times[1:]) if b - a > 0]
    if len(gaps) < min_events - 1: continue
    avg = statistics.mean(gaps)
    cv = statistics.pstdev(gaps) / avg          # coefficient of variation: low = very regular
    if cv <= max_cv:
        print(f"{host:8} {domain:32} {len(times):6d} {avg:10.1f} {cv:5.2f}   <-- possible beacon")
