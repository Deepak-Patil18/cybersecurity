# Day 28 Triage Notes

- Q-01 — Six failures came from the approved scanner at 10.0.0.15, with no successful logon; close as benign (FP/P4).
- Q-02 — The sender and linked domain are on the malicious list, SPF/DMARC fail, and three recipients were targeted; treat as a phishing incident (TP/P2).
- Q-03 — The encoded PowerShell was launched by the approved Jenkins agent and runs nightly as expected; verify the schedule and close (FP/P4).
- Q-04 — WS-022 beaconed to the known C2 IP from Ticket 5001 every 30 seconds; escalate immediately (TP/P1).
- Q-05 — Administrator had a successful external RDP logon from a known brute-force IP after 11 failures; treat as a likely compromise (TP/P1).
- Q-06 — The contacted domain and IP match the benign news-site allowlist; close as expected activity (FP/P4).
- Q-07 — The hash is known malicious, but antivirus quarantined it and no execution is recorded; verify containment and investigate (TP/P3).
- Q-08 — Root access came from the office IP with MFA, but authorization is unconfirmed and the account is high impact; contact the cloud admin before disposition (MORE/P2).
- Q-09 — The temporary admin addition matches approved change CHG-2231; close with the change reference (FP/P4).
- Q-10 — WS-020 made a burst of random-label DNS queries to a known tunneling domain; escalate for investigation (TP/P2).
- Q-11 — FS-01 security logs were cleared by svc_backup, an account tied to open Ticket 5001; escalate immediately (TP/P1).
- Q-12 — The supplier message passed SPF/DKIM/DMARC, the sender is allowlisted, and the sandbox was clean; close as benign (FP/P4).
