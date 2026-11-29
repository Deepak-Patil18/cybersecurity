# Incident Report — Alert #1042

## Summary
On Oct 12, the external address 203.0.113.45 made repeated SSH password attempts against the webserver, then successfully logged in as `admin`. The session obtained a root shell with `sudo` and created the `sysupdate` account, confirming host compromise; the available log does not show containment or recovery actions.

## Timeline (times as recorded in the log; timezone not specified)
- 02:14:01 — First failed SSH login for `root` from 203.0.113.45.
- 02:14:23 — 12th failed login. Accounts attempted: `root`, `test`, `oracle`, and `admin`.
- 02:14:26 — Successful SSH login as `admin` from 203.0.113.45.
- 02:15:02 — `admin` used `sudo` to run `/bin/bash` as `root`.
- 02:15:40 — New account `sysupdate` created (UID/GID 1002, home `/home/sysupdate`, shell `/bin/bash`).

## Indicators of Compromise (IOCs)
- Source IP: `203.0.113.45`
- Account created: `sysupdate`
- Compromised account: `admin` (successful remote login, followed by root-shell access)

## Verdict
**True Positive. Severity: High.** The log records a successful external SSH login, root-shell access, and creation of a new account. The available evidence confirms compromise and persistence, but does not establish what data or services were accessed afterward.

## Recommended Actions
1. Isolate the webserver under the incident-response procedure and preserve the host and authentication logs for investigation.
2. Block or otherwise contain `203.0.113.45`; disable `sysupdate` and secure `admin` after evidence collection.
3. Rotate affected credentials, review SSH and sudo access, and inspect the host and adjacent systems for additional persistence or activity.

## Lessons Learned
Disable password-based SSH where possible, require strong authentication, restrict administrative access, and alert on successful logins following repeated failures, unexpected root-shell use, and new-account creation.
