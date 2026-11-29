# Threat Hunt Report 001

## Hypothesis
A compromised workstation is beaconing to a command-and-control server over web protocols at regular intervals, sending small, similar-sized requests to a rare domain. ATT&CK: T1071.001 (Application Layer Protocol: Web Protocols). A second hypothesis: data is being hidden in long random DNS-style names. ATT&CK: T1071.004 (DNS).

## Data used
Proxy logs, 1 day, 6 workstations, 687 rows (fields: time_seconds, host, domain, user_agent, bytes_out).

## Method
User-agent stacking (counting how often each user agent appears); search for domain names longer than 50 characters; beacon analysis using the coefficient of variation of the gaps between connections (CV <= 0.25, at least 10 events per host and domain); an allowlist for updates.vendor.example.

## Findings
| Host | Domain | Evidence | Verdict | Next step |
|------|--------|----------|---------|-----------|
| WS-031 | cdn-metrics-sync[.]example | 120 connections, average gap 60.1 s, CV 0.04, user agent python-requests/2.31 (a scripting library, used only by this host), 300-340 bytes each, no other host contacts it | Likely C2 beacon | Escalate, isolate WS-031, look up the domain, search all logs for other hosts contacting it, identify the process |
| WS-012 | assets-delivery-net[.]example | 60 connections, average gap 308.5 s (about 5 minutes) with about 40% random jitter, CV 0.23, small uploads of 250-400 bytes, one host only, normal browser user agent | Probable jittered beacon | Check domain age and reputation, identify the process on WS-012, compare with WS-031 |
| WS-020 | tunnel-c2[.]example | 8 DNS-style lookups with random 44-character labels (62 characters in all) within about 50 seconds, each name seen once | Likely DNS tunnelling | Escalate, check what process makes the lookups, block the parent domain |
| WS-022 | files-update-center[.]example | One request using a command-line user agent (curl/7.81.0); this domain is a known payload host from an earlier case | Suspicious, needs investigation | Check what ran the command and what it downloaded |

## Benign explanations ruled out or accepted
Accepted as benign: updates.vendor.example, contacted hourly by all 6 workstations with the same VendorUpdater/4.2 user agent and identical 300-byte requests. It is regular (tiny CV) but the same on every host and is a known update service, so it was added to the allowlist. Ruled out for the beacons: legitimate software would be expected on many hosts, not one, and would not use a scripting-library user agent.

## What I would have missed with a tighter threshold
With a CV limit of 0.15 only WS-031 is found and the jittered beacon on WS-012 (CV 0.23) is missed. Without the allowlist, six false positives appear for the vendor updater. Attackers choose their jitter to slip under a threshold, so I hunt at more than one setting and also check other features (user agent, upload size, hosts per domain).

## New detections and data requests
- A scheduled daily beacon analysis of the previous day's proxy logs with a score and an allowlist that is reviewed monthly
- A DNS rule for long random labels sent to one parent domain (regular expression on the query name, as in the Suricata lab)
- A block and an IOC sweep for cdn-metrics-sync[.]example, assets-delivery-net[.]example, tunnel-c2[.]example and files-update-center[.]example across all logs
- Alert on python-requests and curl user agents from workstations that have no business reason to use them
- Data request: add process name and destination port to the proxy logs, which would speed up identifying the responsible program

## ATT&CK mapping
T1071.001 Application Layer Protocol: Web Protocols (beaconing); T1071.004 Application Layer Protocol: DNS and T1572 Protocol Tunneling (long DNS names); T1105 Ingress Tool Transfer (the curl download from a known payload host). Confirm IDs at attack.mitre.org before using them in a real report.
