# Incident Report — Ticket 3001 (WIN-SRV01)

## Executive summary
WIN-SRV01 was accessed over Remote Desktop as Administrator from 203.0.113.45 after 11 failed logons. The session ran encoded PowerShell, created and elevated `svc_helpdesk`, installed `WinUpdateSvc` and `upd.exe`, created a scheduled task, and cleared the Security audit log. This is a confirmed high-impact compromise with persistence and defense-evasion activity; immediate incident-response action is required.

## Severity: Critical

- A remote Administrator login succeeded after a password-guessing burst from an external IP.
- The attacker created a new account and added it to the local Administrators group.
- A service and scheduled task were configured to run `C:\ProgramData\upd.exe`.
- The Security audit log was cleared, limiting the available evidence.

## Timeline (times from the supplied event mapping; date/time zone not specified)

- 02:10:01–02:10:31 — 11 Event 4625 failures against Administrator and admin from 203.0.113.45.
- 02:10:36 — Event 4624, Logon Type 10: successful RDP login as Administrator.
- 02:12:08 — Event 4688: `whoami /all` run to inspect identity and privileges.
- 02:12:40 — Event 4688: encoded PowerShell executed.
- 02:14:15 — Event 4720: local account `svc_helpdesk` created.
- 02:14:30 — Event 4732: `svc_helpdesk` added to the Administrators group.
- 02:16:02 — Event 7045: `WinUpdateSvc` installed to run `C:\ProgramData\upd.exe`.
- 02:17:20 — Event 4698: scheduled task `\Microsoft\UpdateCheck` created to run `upd.exe` daily.
- 02:25:50 — Event 1102: Security audit log cleared.

## Indicators (defanged)

- Attacker IP: `203.0.113.45`
- Created and elevated account: `svc_helpdesk`
- Service: `WinUpdateSvc`
- File: `C:\ProgramData\upd.exe`
- Scheduled task: `\Microsoft\UpdateCheck`
- Encoded PowerShell activity

## Root cause
RDP was exposed to the internet, and the Administrator account was protected by a guessable password. The successful remote login was followed by privileged activity. The supplied records do not establish how the password was obtained.

## Recommended actions

- **Immediate:** Isolate WIN-SRV01 under the incident-response procedure; block 203.0.113.45 at the relevant controls; preserve available evidence; disable `svc_helpdesk` after evidence collection; secure the Administrator account.
- **Eradication and recovery:** Remove the unauthorized service, scheduled task, and `upd.exe` after forensic collection; rotate credentials on the host; verify system integrity and rebuild from a trusted image if integrity cannot be established.
- **Prevention:** Close direct internet RDP and use a VPN or controlled access gateway; require MFA and strong unique credentials; enforce account lockout; alert on 4625 bursts, 4720/4732, 7045, 4698, and 1102; forward logs to a separate SIEM so local log clearing does not erase the only copy.

## ATT&CK mapping

The supplied mapping associates the activity with brute force (T1110.001), valid accounts and RDP (T1078, T1021.001), user discovery (T1033), PowerShell and obfuscation (T1059.001, T1027), local account creation (T1136.001), account manipulation (T1098), service and scheduled-task persistence (T1543.003, T1053.005), and Security log clearing (T1070.001).

## Lessons learned and detection gaps
The exposed RDP service and weak Administrator password enabled access; account lockout, MFA, and restricted remote access could have reduced this risk. Monitoring should correlate failed and successful logons with encoded PowerShell, account/group changes, service/task creation, and log clearing. Centralized log forwarding is needed so clearing a local Security log does not remove the investigation record.
