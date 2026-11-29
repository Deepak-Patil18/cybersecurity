# Shift Handover — Morning, Oct 28

## Summary

12 alerts reviewed: 6 escalated as real threats, 5 closed as benign with supporting evidence, and 1 awaiting confirmation. Three alerts are P1 and need immediate Tier 2 attention. All timestamps are from the queue; its timezone is not specified.

## Critical (P1) — immediate Tier 2 action

- **Q-04 — WS-022 / ravi.k:** repeated connections to confirmed C2 IP 198.51.100.99. Related to open Ticket 5001. Preserve evidence, scope for other affected hosts, and contain under incident-response procedures.
- **Q-05 — WIN-SRV01 / Administrator:** successful external RDP logon from known malicious IP 203.0.113.45 after 11 failures. Treat as a likely separate compromise; verify session activity, preserve logs, and secure the account and host under policy.
- **Q-11 — FS-01 / svc_backup:** Event 1102 log clear by an account associated with Ticket 5001. Likely related to the open incident. Preserve alternate evidence and investigate access to staged HR data.

Q-04 and Q-11 are related to Ticket 5001. Q-05 involves a different source and system and should be investigated separately unless evidence links it to the same actor.

## Open items (P2/P3)

- **Q-02 (P2):** phishing sent to three recipients from a malicious domain; search for delivery and clicks, then purge/block according to mail-response procedures.
- **Q-08 (P2):** confirm with the cloud administrator whether the root console login was an authorized break-glass event before closing; office IP and MFA alone do not establish authorization.
- **Q-10 (P2):** investigate likely DNS tunneling to known malicious domain tunnel-c2.example from WS-020; preserve DNS and endpoint evidence.
- **Q-07 (P3):** known malicious hash was quarantined with no execution recorded; verify containment and check for related artifacts.

## Closed as benign

- **Q-01:** failures came from the approved vulnerability scanner at 10.0.0.15; no successful logon.
- **Q-03:** encoded PowerShell ran from the approved Jenkins agent on its normal nightly schedule; retain the approved context for future tuning.
- **Q-06:** news.example and 192.0.2.80 match the benign allowlist.
- **Q-09:** temporary admin addition matches approved change CHG-2231.
- **Q-12:** trusted supplier message passed SPF/DKIM/DMARC; sandbox was clean and no macros were present.

## Patterns and notes

- Ticket 5001 may still be active: Q-04 C2 beaconing and Q-11 activity by svc_backup both connect to it.
- Q-05 is a separate high-confidence remote-access incident based on the supplied evidence.
- Q-10 indicates a separate DNS tunneling concern on WS-020.
- Keep approved scanner, Jenkins, change-ticket, and allowlist context visible to analysts; review allowlist entries periodically.

## Questions for the team

- What timezone do the queue timestamps use?
- Who owns confirmation of the root login in Q-08, and by what deadline?
- Which incident-response approvals are needed for host isolation, credential actions, and indicator blocking?
- Which alternate log sources are available for FS-01 after Event 1102?
