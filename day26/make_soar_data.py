#!/usr/bin/env python3
"""Creates alerts.json (6 fictional alerts) and ti.csv (a small local threat-intel list)."""
# Usage: python3 make_soar_data.py
import json
alerts = [
 {"id": "A-101", "rule": "Connection to known C2 IP", "host": "WS-022", "user": "ravi.k", "detail": "10.0.2.45 -> 198.51.100.99:443 every 30s"},
 {"id": "A-102", "rule": "Suspicious DNS lookup", "host": "WS-014", "user": "priya.s", "detail": "query for invoice-portal-update.example"},
 {"id": "A-103", "rule": "Outbound connection to rare IP", "host": "WS-010", "user": "alice", "detail": "10.0.2.20 -> 192.0.2.80:443 (news.example)"},
 {"id": "A-104", "rule": "Malware hash seen on endpoint", "host": "WS-031", "user": "dev.k", "detail": "sha256 d16c047a1f5e1c0084aef3782f73c5ecfe370e4a5f883654582857295ab20d39 in C:\\Users\\dev.k\\Downloads"},
 {"id": "A-105", "rule": "Failed logons burst", "host": "WIN-SRV01", "user": "Administrator", "detail": "11 failures from 203.0.113.45"},
 {"id": "A-106", "rule": "Suspicious URL clicked", "host": "WS-044", "user": "mira.t", "detail": "http://unknown-promo-offer.example/win"},
]
with open("alerts.json", "w") as f: json.dump(alerts, f, indent=2)
ti = """indicator,type,verdict,source,note
198.51.100.99,ip,malicious,internal-IR,C2 server from Ticket 5001
invoice-portal-update.example,domain,malicious,internal-IR,Phishing domain from Ticket 5001
d16c047a1f5e1c0084aef3782f73c5ecfe370e4a5f883654582857295ab20d39,sha256,malicious,internal-IR,Dropper hash from the Day 13 case
203.0.113.45,ip,malicious,internal-IR,Brute-force source seen in Alerts 1042 and 3001
192.0.2.80,ip,benign,allowlist,news.example web server
news.example,domain,benign,allowlist,Popular news site
"""
open("ti.csv", "w").write(ti)
print("Created alerts.json (6 alerts) and ti.csv (6 indicators)")
