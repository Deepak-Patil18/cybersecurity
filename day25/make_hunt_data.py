#!/usr/bin/env python3
"""Creates web_logs.csv: a fictional day of proxy logs for 6 hosts, with one hidden beacon."""
# Usage: python3 make_hunt_data.py
import csv, random
random.seed(25)
rows = []   # time_seconds, host, domain, user_agent, bytes_out
def t(h, m, s=0): return h * 3600 + m * 60 + s
normal_sites = ["news.example", "mail.company.example", "wiki.company.example", "shop.example", "video.example", "docs.company.example"]
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"
# normal human browsing for all hosts (irregular timing)
for host in ["WS-010", "WS-011", "WS-012", "WS-020", "WS-022", "WS-031"]:
    for _ in range(random.randint(60, 90)):
        rows.append((random.randint(t(8, 0), t(17, 30)), host, random.choice(normal_sites), UA, random.randint(200, 5000)))
# legitimate periodic software-update check: every 3600s from every host (looks regular but is benign)
for host in ["WS-010", "WS-011", "WS-012", "WS-020", "WS-022", "WS-031"]:
    for k in range(10):
        rows.append((t(8, 0) + k * 3600 + random.randint(0, 3), host, "updates.vendor.example", "VendorUpdater/4.2", 300))
# the hidden beacon: WS-031 -> cdn-metrics-sync.example about every 60s with small random jitter, tiny uploads
now = t(9, 12)
for _ in range(120):
    rows.append((now, "WS-031", "cdn-metrics-sync.example", "python-requests/2.31", random.randint(300, 340)))
    now += 60 + random.randint(-4, 4)
# a slower, jittery beacon (harder): WS-012 -> assets-delivery-net.example about every 300s +-40%
now = t(10, 3)
for _ in range(60):
    rows.append((now, "WS-012", "assets-delivery-net.example", "Mozilla/5.0 (Windows NT 10.0; Win64; x64)", random.randint(250, 400)))
    now += int(300 * random.uniform(0.6, 1.4))
# one rare user agent on WS-022 used once
rows.append((t(13, 41, 5), "WS-022", "files-update-center.example", "curl/7.81.0", 2000))
# DNS-like long random subdomain lookups from WS-020
for k in range(8):
    label = "".join(random.choice("abcdef0123456789") for _ in range(44))
    rows.append((t(14, 0) + k * 7, "WS-020", f"{label}.tunnel-c2.example", UA, 120))
rows.sort()
with open("web_logs.csv", "w", newline="") as f:
    w = csv.writer(f); w.writerow(["time_seconds", "host", "domain", "user_agent", "bytes_out"]); w.writerows(rows)
print(f"Created web_logs.csv with {len(rows)} rows")
