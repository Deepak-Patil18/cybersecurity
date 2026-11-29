#!/usr/bin/env python3
"""Usage: python3 playbook.py alerts.json ti.csv   (a mini SOAR playbook: extract IOCs, enrich, decide, write tickets)"""
import sys, re, csv, json
 
IP = re.compile(r"\b(?:\d{1,3}\.){3}\d{1,3}\b")
DOMAIN = re.compile(r"\b[a-z0-9-]+(?:\.[a-z0-9-]+)*\.(?:com|net|org|example)\b", re.I)
HASH = re.compile(r"\b[a-fA-F0-9]{64}\b")
PRIVATE = re.compile(r"^(10\.|192\.168\.|172\.(1[6-9]|2\d|3[01])\.|127\.)")
 
ti = {r["indicator"].lower(): r for r in csv.DictReader(open(sys.argv[2]))}
alerts = json.load(open(sys.argv[1]))
VIP = {"alice", "ceo.a"}        # privileged or sensitive users: never auto-close
counts = {"ESCALATE": 0, "CLOSE": 0, "REVIEW": 0}
 
def decide(verdicts):
    if "malicious" in verdicts: return "ESCALATE"
    if verdicts and all(v == "benign" for v in verdicts): return "CLOSE"
    return "REVIEW"
 
for a in alerts:
    iocs = set(IP.findall(a["detail"])) | set(HASH.findall(a["detail"])) | set(d.lower() for d in DOMAIN.findall(a["detail"]))
    iocs = {i for i in iocs if not PRIVATE.match(i)}              # internal addresses are not IOCs
    found = {i: ti[i.lower()] for i in iocs if i.lower() in ti}
    verdicts = [r["verdict"] for r in found.values()]
    action = decide(verdicts)
    if a["user"] in VIP and action == "CLOSE": action = "REVIEW"      # guardrail: a human checks VIP alerts
    counts[action] += 1
    print(f"--- {a['id']}  {a['rule']}  host={a['host']} user={a['user']}")
    print(f"    IOCs: {', '.join(sorted(iocs)) or 'none'}")
    for i, r in sorted(found.items()):
        print(f"    intel: {i[:40]} = {r['verdict']} ({r['note']})")
    if not found and iocs: print("    intel: no match in local list")
    print(f"    DECISION: {action}", end="")
    if action == "ESCALATE": print(f"  -> isolate {a['host']}, block indicators, open Tier 2 ticket")
    elif action == "CLOSE": print("  -> close as benign, note allowlist entry used")
    else: print("  -> analyst review: look up the indicators in VirusTotal/AbuseIPDB and check the logs")
print(f"\nSummary: {counts['ESCALATE']} escalated, {counts['CLOSE']} closed automatically, {counts['REVIEW']} need an analyst")
