# Incident Report — Ticket 2001 (Acme Traders)

## 1. Executive summary
On Oct 19, WS-014 (10.0.2.31) accessed a phishing-related login URL, downloaded a payload, and then made repeated connections to 198.51.100.77. A later 48,213,000-byte HTTP POST went to that same address. The workstation then authenticated to the webserver as `svc-backup`, used `sudo` to read `/etc/shadow`, and replaced that account's crontab. This is a confirmed compromise with likely data transfer; the uploaded content and cron job contents are not present in the supplied logs.

## 2. Severity and status
**Severity: Critical.** The evidence shows a suspected phishing-to-payload chain, repeated C2-like traffic, a large outbound transfer, privileged credential-hash access, and a crontab change. **Status: Escalated to Tier 2.** Date: Oct 19; exact timezone is not specified in the logs.

## 3. Timeline (times as recorded in supplied logs)

- 08:30:11 — `alice` successfully authenticated to the webserver from 10.0.2.20; no malicious activity is shown for this session in the supplied excerpt.
- 09:10:02 — WS-014 (10.0.2.31) requested `secure-invoice-review[.]example/login/verify.php?id=8842`.
- 09:11:20 — WS-014 downloaded `files-update-center[.]example/payload.bin` (HTTP 200; 351,000 bytes).
- 09:12:05–09:17:05 — WS-014 connected to 198.51.100.77:443 every 60 seconds (512 bytes per connection).
- 09:30:44 — WS-014 sent an HTTP POST to `198.51.100.77/upload` (HTTP 200; 48,213,000 bytes). The log does not identify the transferred content.
- 09:48:02–09:48:12 — 203.0.113.45 made failed SSH attempts against `root` and `admin` on the webserver. No successful login from this address appears in the supplied excerpt; its relationship to this incident is unconfirmed.
- 10:02:01–10:02:16 — Six failed SSH attempts for `svc-backup` came from WS-014 (10.0.2.31); at 10:02:19 the login succeeded.
- 10:03:05 — `svc-backup` used `sudo` to run `/bin/cat /etc/shadow` as root.
- 10:04:30 — The `svc-backup` crontab was replaced. The new entry and its behavior are not included in the log.
- 10:20:15 — `alice` successfully authenticated from 10.0.2.20; no related malicious action is shown in the supplied excerpt.

## 4. Affected assets

- **Workstation:** WS-014 (10.0.2.31)
- **Account:** `svc-backup` on the webserver; root privileges were used through `sudo`
- **Server:** `webserver`
- **Data:** `/etc/shadow` was read. A 48,213,000-byte upload was sent to 198.51.100.77; its contents are unknown, so data exfiltration is suspected but the data type is unconfirmed.

## 5. Indicators of compromise (defanged)

| Indicator | Type | Evidence | Confidence / caveat |
| --- | --- | --- | --- |
| 10.0.2.31 (WS-014) | Internal IP / affected host | Visited the phishing-related URL, downloaded a payload, beaconed, uploaded data, then authenticated to the server as `svc-backup` | High confidence affected host |
| secure-invoice-review[.]example/login/verify.php?id=8842 | URL | Proxy request from WS-014 at 09:10:02 | Observed; linked to the phishing case |
| files-update-center[.]example/payload.bin | URL | Proxy download from WS-014 at 09:11:20 | Observed payload download; execution is not directly recorded |
| 198.51.100.77 | IP | Repeated connections and large POST from WS-014 | High confidence suspicious destination in this scenario |
| 203.0.113.45 | IP | Failed SSH attempts against root/admin at 09:48 | Observed probe; no successful login shown and link to this incident is unconfirmed |

## 6. ATT&CK and Kill Chain mapping (inferred from supplied evidence)

- **Initial Access — Phishing: Spearphishing Link (T1566.002):** likely; a phishing-related URL was visited and followed by a payload download. Email delivery and the user's click are not shown in these two logs. [MITRE ATT&CK](https://attack.mitre.org/techniques/T1566/002/)
- **Credential Access — OS Credential Dumping: /etc/passwd and /etc/shadow (T1003.008):** observed command reads `/etc/shadow` as root. [MITRE ATT&CK](https://attack.mitre.org/techniques/T1003/008/)
- **Persistence — Scheduled Task/Job: Cron (T1053.003):** likely; the `svc-backup` crontab was replaced, but the new entry is unavailable for confirmation. [MITRE ATT&CK](https://attack.mitre.org/techniques/T1053/003/)
- **Exfiltration — Exfiltration Over C2 Channel (T1041):** possible; a large POST went to the same IP as the periodic connections. The logs do not prove that it used the same C2 channel or reveal the content. [MITRE ATT&CK](https://attack.mitre.org/techniques/T1041/)

Kill Chain view: the logs support likely delivery/initial access, payload transfer, command-and-control-like communications, privileged credential access, persistence, and suspected exfiltration. Payload execution and the actual transferred data are not established by the supplied evidence.

## 7. Root cause
The evidence is consistent with a user on WS-014 following a phishing-related link and receiving a payload. The logs then show recurring external communications, a large upload, and use of `svc-backup` to access the webserver. The service account could authenticate over SSH from the compromised workstation and use `sudo` to read `/etc/shadow`; the crontab was also changed. The available evidence does not establish how `svc-backup` credentials were obtained or what the cron entry did.

## 8. Recommended actions

- **Immediate containment:** Isolate WS-014 and the webserver under the incident-response procedure; block the observed malicious URLs and destination IP where authorized; disable or restrict `svc-backup` after preserving evidence.
- **Short-term eradication and recovery:** Preserve endpoint, authentication, proxy, and cron evidence; inspect the replaced crontab; rotate affected credentials; determine what was uploaded; rebuild affected systems from trusted images if integrity cannot be established.
- **Long-term prevention:** Restrict service-account SSH and `sudo` privileges, require strong authentication, monitor crontab changes and reads of `/etc/shadow`, and alert on periodic beaconing and unusually large outbound POSTs.

## 9. Lessons learned and detection gaps
The logs show several opportunities for earlier detection: phishing URL visits followed by payload downloads, one-minute outbound connections, a large POST to the same destination, failed-then-successful service-account authentication, privileged reads of `/etc/shadow`, and a crontab replacement. Correlating email, proxy, endpoint, and authentication events would have connected the sequence. Further investigation should recover the cron entry, determine whether the payload executed, and identify the contents of the 48,213,000-byte upload.
