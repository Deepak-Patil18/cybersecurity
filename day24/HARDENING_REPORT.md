# Hardening Report — sample_server (fictional)

## Summary
The sample server passed only 2 of 16 security checks. It allowed root and password logins over SSH, had a passwordless sudo rule, was listening on telnet, and had memory protections switched off, so it could be taken over with little effort. We applied 14 fixes to the configuration, and it now passes all 16 checks. A scheduled re-audit should run regularly so the settings do not drift back.

## Before and after
Score: 2/16 (12%) -> 16/16 (100%).
The 3 highest-risk findings were:
1. H-01 and H-02, root login and password login over SSH both allowed: anyone on the internet can guess the root password (the attack from Days 10 and 15).
2. H-16, telnet listening: logins and commands travel in clear text and can be read or stolen.
3. H-13, a passwordless full sudo rule (deploy): anyone who gets that account gets root with no further barrier.
Also serious: ASLR switched off (H-12) makes memory-based exploits much easier.

## Changes made (from the diff)
- sshd_config: PermitRootLogin no; PasswordAuthentication no; MaxAuthTries 4; X11Forwarding no; ClientAliveInterval 300
- login.defs: PASS_MAX_DAYS 90; PASS_MIN_DAYS 1
- sysctl.conf: ip_forward 0; accept_redirects 0; randomize_va_space 2
- sudoers_extract: removed the "deploy ALL=(ALL) NOPASSWD: ALL" line
- permissions: /etc/shadow set to -rw-r----- ; sshd_config set to -rw-------
- listening ports: telnet service removed

## Framework mapping
NIST CSF function: Protect for all 16 checks (H-16 also supports Detect through reduced exposure).
Control areas: secure configuration of enterprise assets (H-01 to H-06, H-09 to H-12, H-14, H-15); account and access control management (H-02, H-07, H-08, H-13); network infrastructure management (H-16).
Gap noted: these checks are all Protect. Detect, Respond and Recover need their own controls, such as the SOC detections from Days 15 to 20.

## Exceptions
None were needed in this exercise. If a legacy application had required password logins, the exception would be recorded like this (hypothetical): finding H-02; reason: application X cannot use keys; compensating control: SSH allowed only from the management IP range; owner: server team lead; approved by: security manager; expiry: 90 days, then review.

## Drift check
After hardening I changed PasswordAuthentication back to yes to simulate a convenient but risky change. The re-audit showed "[FAIL] H-02" and a score of 15/16 (93%), so the audit caught the drift without me looking at the file. I then restored the setting to no.

## Rollout plan for real servers
1. Back up every file before changing it
2. Test the changes on a copy or test server first
3. Raise a change ticket with approval and a maintenance window
4. Keep a second SSH session open while reloading the SSH service, so I cannot lock myself out
5. Validate the syntax (sshd -t) before reloading
6. Re-audit after the change and keep the before and after files as evidence
7. Have a rollback ready (restore the backup), and schedule the audit to run regularly
