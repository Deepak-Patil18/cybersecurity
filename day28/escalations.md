# Tier 1 Escalation Notes — Morning Shift, Oct 28

> Training simulation using fictional data. The timestamps below are the queue times; the guide does not specify a timezone. No containment or account action has been performed by this playbook.

## Escalation: Q-04 — Known C2 beacon (P1)

- **What:** WS-022 (user ravi.k) connected to 198.51.100.99 over 443 every 30 seconds.
- **When:** 09:22, Oct 28 (timezone not specified; confirm before recording as UTC).
- **Evidence:** IDS alert identifies the destination as the known C2 IP in internal intel, associated with open Ticket 5001.
- **Why it is real:** Repeated beacon-like traffic to a confirmed C2 indicator is consistent with the still-open incident.
- **Already done:** Alert triaged and escalated; no host isolation or blocking was performed in this simulation.
- **Recommended next steps:** Follow incident-response approval procedures to isolate WS-022; preserve EDR and network evidence; block the C2 indicator where authorized; scope for related hosts and activity under Ticket 5001.
- **Open questions:** When did the beacon begin, what process owns the connection, and are other endpoints contacting this IP?

## Escalation: Q-05 — Successful external RDP after failures (P1)

- **What:** WIN-SRV01 received a successful Remote Desktop logon to Administrator from 203.0.113.45 after 11 failed logons.
- **When:** 09:30, Oct 28 (timezone not specified; confirm before recording as UTC).
- **Evidence:** SIEM alert reports Logon Type 10; 203.0.113.45 is a known malicious brute-force source in internal intel.
- **Why it is real:** A successful remote logon from a known attacker after repeated failures indicates likely account compromise.
- **Already done:** Alert triaged and escalated; no account or host action was performed in this simulation.
- **Recommended next steps:** Preserve authentication and host logs; verify the session and affected account; contain the host and secure the account under incident-response policy; review for persistence and lateral movement.
- **Open questions:** What activity followed the logon, was the account used elsewhere, and are other systems exposed to the same source?

## Escalation: Q-11 — Security log cleared by svc_backup (P1)

- **What:** The Security log on FS-01 was cleared by svc_backup at 11:04.
- **When:** Alert observed at 11:05, Oct 28 (timezone not specified; confirm before recording as UTC).
- **Evidence:** SIEM reports Event 1102; svc_backup was involved in open Ticket 5001, which also includes C2 beaconing and data staging.
- **Why it is real:** Log clearing by an account already tied to an open intrusion is consistent with anti-forensics and may indicate continuing compromise.
- **Already done:** Alert triaged and escalated; no account or server action was performed in this simulation.
- **Recommended next steps:** Preserve available logs and evidence from alternate sources; coordinate with the Ticket 5001 incident owner; investigate svc_backup use and FS-01 access; contain and rotate credentials under approved procedures.
- **Open questions:** What other events occurred before log clearing, are alternate log sources available, and did the account access staged HR data?
