#!/usr/bin/env python3
"""Creates queue.csv (12 alerts) and ti_shift.csv (threat intel and allowlist) for the SOC shift simulation."""
# Usage: python3 make_shift.py
import csv
alerts = [
 ("Q-01","09:01","SIEM","Failed logons burst","WIN-SRV02","svc_scan","6 failed logons from 10.0.0.15 over 2 minutes, then no success"),
 ("Q-02","09:07","Email","User-reported phishing","MAIL-GW","3 recipients","Sender hr@invoice-portal-update.example, SPF fail, DMARC fail, link to invoice-portal-update.example, 3 recipients"),
 ("Q-03","09:15","EDR","Encoded PowerShell","WS-050","build.agent","powershell -enc ... launched by jenkins-agent.exe on the build server workstation, runs every night at this time"),
 ("Q-04","09:22","IDS","Connection to known C2 IP","WS-022","ravi.k","10.0.2.45 -> 198.51.100.99:443 every 30 seconds"),
 ("Q-05","09:30","SIEM","Remote Desktop logon from external IP","WIN-SRV01","Administrator","Logon type 10 from 203.0.113.45, preceded by 11 failed logons from the same IP"),
 ("Q-06","09:41","Proxy","Rare domain contacted","WS-010","alice","10.0.2.20 -> news.example (192.0.2.80) first visit of the day"),
 ("Q-07","09:55","EDR","Malware hash detected","WS-031","dev.k","sha256 d16c047a1f5e1c0084aef3782f73c5ecfe370e4a5f883654582857295ab20d39 in Downloads; antivirus quarantined it; no execution recorded"),
 ("Q-08","10:10","Cloud","Root account used","AWS-PROD","root","Root console login at 10:09 from 198.51.100.10 (office IP), MFA used, no other activity yet"),
 ("Q-09","10:25","SIEM","User added to Administrators group","WS-044","mira.t","Account tmpadmin added to local Administrators by helpdesk account; matches approved change ticket CHG-2231"),
 ("Q-10","10:40","IDS","DNS tunneling pattern","WS-020","d.rao","8 DNS queries with 44-character random labels to tunnel-c2.example in 1 minute"),
 ("Q-11","11:05","SIEM","Security log cleared","FS-01","svc_backup","Event 1102 by svc_backup at 11:04; svc_backup was involved in Ticket 5001"),
 ("Q-12","11:20","Email","Attachment blocked","MAIL-GW","accounts","Invoice.pdf from accounting@trusted-supplier.example, SPF pass, DKIM pass, DMARC pass, sandbox verdict clean, no macros"),
]
with open("queue.csv", "w", newline="") as f:
    w = csv.writer(f); w.writerow(["id","time","source","rule","host","user","detail"]); w.writerows(alerts)
ti = [("198.51.100.99","ip","malicious","internal-IR","C2 server from Ticket 5001"),
      ("203.0.113.45","ip","malicious","internal-IR","Brute-force source seen in Tickets 1042 and 3001"),
      ("invoice-portal-update.example","domain","malicious","internal-IR","Phishing domain from Ticket 5001"),
      ("tunnel-c2.example","domain","malicious","internal-IR","Domain used for DNS tunneling in the Day 16 lab"),
      ("d16c047a1f5e1c0084aef3782f73c5ecfe370e4a5f883654582857295ab20d39","sha256","malicious","internal-IR","Dropper hash from the Day 13 case"),
      ("10.0.0.15","ip","benign","allowlist","Approved internal vulnerability scanner"),
      ("jenkins-agent.exe","process","benign","allowlist","Build automation, runs encoded PowerShell nightly (approved)"),
      ("news.example","domain","benign","allowlist","Popular news site"),
      ("trusted-supplier.example","domain","benign","allowlist","Known supplier with clean history"),
      ("198.51.100.10","ip","benign","allowlist","Our own office egress IP"),
      ("CHG-2231","change","benign","change-mgmt","Approved: helpdesk adds temporary admin on WS-044")]
with open("ti_shift.csv", "w", newline="") as f:
    w = csv.writer(f); w.writerow(["indicator","type","verdict","source","note"]); w.writerows(ti)
print("Created queue.csv (12 alerts) and ti_shift.csv (11 entries)")
