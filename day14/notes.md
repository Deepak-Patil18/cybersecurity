# Ticket 2001 — Investigation Notes

## Questions answered from the available logs

1. **Which machines are involved?** WS-014 (10.0.2.31) and the webserver. The address 203.0.113.45 also attempted SSH logins to the server, but those attempts failed and are not linked to this incident by the available evidence.
2. **How did the attacker get in?** The logs show WS-014 visited a phishing-related URL and downloaded a payload. The email delivery and user click are not present in these logs, so the initial-access path is likely, not fully confirmed.
3. **What happened next?** WS-014 made periodic connections to 198.51.100.77 and sent a large POST to that IP. It later authenticated to the webserver as `svc-backup`; that account used `sudo` to read `/etc/shadow`, and its crontab was replaced.
4. **Did data leave?** A 48,213,000-byte HTTP POST to 198.51.100.77 is recorded. The log does not identify its contents, so transfer is observed but the data and whether it was sensitive are unconfirmed.
5. **How serious is it?** Critical: the evidence shows privileged access to the webserver, a crontab change, and a large outbound transfer. Escalation to Tier 2 is warranted.

## Retrospective hypothesis

This hypothesis is written after reviewing the logs, not before them: the activity is consistent with a phishing-related payload on WS-014, followed by periodic external communications and a large upload. The same workstation then used `svc-backup` to access the webserver, read `/etc/shadow`, and replace the account's crontab. The available logs do not establish payload execution, the uploaded data, the new cron entry, how `svc-backup` credentials were obtained, or whether the failed SSH attempts from 203.0.113.45 were part of this chain.
