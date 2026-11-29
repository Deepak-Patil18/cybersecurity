# Network Detection Report — Lab Capture

## Summary
Suricata detected the phishing-domain lookup, payload download, periodic connections from 10.0.2.31 to the known C2 address, long DNS labels, and a SYN scan in the lab capture. The baseline output contained 13 alerts; the loose and tuned output directories contained 8 and 12 alerts respectively. The tuned output does not match the intended rule settings for the C2 limit and SYN-scan threshold, so those tuning results need validation before being treated as successful.

## Alerts observed (from fast.log / stats.log)

| Run | Total alerts | Breakdown |
| --- | ---: | --- |
| `out` baseline | 13 | SID 1000001 phishing lookup: 1; SID 1000002 payload download: 1; SID 1000003 C2: 6; SID 1000004 SYN scan: 1; SID 1000005 long DNS labels: 4 |
| `out2` loose (scan threshold 30) | 8 | SID 1000001: 1; SID 1000002: 1; SID 1000003: 1; SID 1000004: 1; SID 1000005: 4 |
| `out3` tuned rules file | 12 | SID 1000001: 1; SID 1000002: 1; SID 1000003: 6; SID 1000004: 0; SID 1000005: 4 |

The totals match the supplied `detect.alert` counters. However, `out3/fast.log` still has six SID 1000003 alerts although `tuned.rules` sets a one-per-source, per-hour limit, and it has no SID 1000004 alert although `tuned.rules` sets a 20-SYN threshold. Verify which rules file was loaded for each run and rerun before claiming these settings reduced alerts.

## Evidence of beaconing

Command used to inspect the alert log: `grep '1000003' day16/out/fast.log`.

The baseline log shows six connections from 10.0.2.31 to 198.51.100.77:443 between 17:48:40 and 17:53:40 on 2026-10-14, spaced exactly 60 seconds apart. The timestamp timezone is not specified. `out3/fast.log` also shows six alerts, so the intended tuned limit is not demonstrated by that output.

## Evidence of reconnaissance

The alerts identify source 203.0.113.45 and target 10.0.2.40. The count-20 run logged an alert at 17:58:23.2 with destination port 36; the count-30 run logged one at 17:58:24.8 with destination port 44. These are the destination ports shown on the threshold-triggering packets, not a complete list of every port scanned. The supplied alert logs do not establish the full scan port set or exact scan start/end time.

## Tuning decisions

- **Rule 1000003:** The baseline emitted six alerts for the same source/destination pattern at one-minute intervals. The tuned rule attempts to limit alerts to one per source per hour, reducing repeated alert volume while retaining an initial notification; the tradeoff is less visibility in the alert stream for subsequent beacons. The supplied `out3` output still contains six alerts, so confirm the loaded rule and rerun before reporting this tuning as effective.
- **Rule 1000004:** A threshold of 20 SYNs in 10 seconds is more sensitive than 30 and may detect smaller scans, with a potential increase in noise. A threshold of 30 reduces noise but may miss lower-volume scans. The supplied `out` and `out2` logs each show a scan alert; `out3` shows none despite the count-20 rule, so verify the run configuration and output before drawing a tuning conclusion.

## ATT&CK mapping

The supplied mapping associates the phishing-link lookup with T1566.002, payload transfer with T1105, web-protocol C2 with T1071.001, external scanning with T1595.001 (or internal service discovery with T1046 if the context supports it), and long-label DNS activity with T1071.004. A DNS alert or long label alone is an indicator, not proof of phishing or tunneling; correlate with endpoint, email, and DNS context.

## What an IDS could not see here and what else I would check

The capture and alert logs do not show the contents of encrypted TLS traffic, what ran on the infected workstation, or what occurred on the destination server. I would correlate with endpoint process and file events, email gateway records, full DNS logs, and server-side authentication/application logs. The large or malicious purpose of encrypted traffic cannot be confirmed from these alert lines alone.
