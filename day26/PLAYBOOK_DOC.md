# Playbook: Enrich and Triage Indicator Alerts

## Trigger

An alert contains an IP address, domain, or SHA-256 hash in its detail text.

## Purpose and scope

This is a local training playbook using six fictional alerts and a small local threat-intelligence CSV. It extracts indicators, checks the local list, assigns a disposition, and prints suggested actions. It does not query external services or actually isolate hosts, block indicators, or open tickets.

## Steps

1. Extract IPv4 addresses, domains, and 64-character hexadecimal hashes from alert details.
2. Skip private and loopback IPv4 addresses.
3. Look up extracted indicators in the local threat-intelligence list.
4. Decide from the matched verdicts and apply the sensitive-user guardrail.
5. Print the evidence, disposition, and recommended follow-up for an analyst or responder to document.

## Decision logic

- Any matched `malicious` indicator: **ESCALATE**. Recommend investigation, containment under the organization's approval process, indicator blocking, and a Tier 2 ticket.
- One or more matched indicators, all `benign`: **CLOSE**, except sensitive-user alerts, which go to **REVIEW**. Record the allowlist entry supporting closure.
- No match, mixed verdicts without a malicious match, or no indicators: **REVIEW** by an analyst. Unknown indicators are not treated as benign.

## Guardrails

- Private and loopback IPs are excluded from external indicator lookup.
- Unknown indicators and alerts with no indicators remain in analyst review.
- The VIP list (`alice`, `ceo.a`) prevents automatic closure; those alerts are routed to review.
- The sample uses a local list only. Any real-world blocking, host isolation, or ticket creation requires the appropriate authorization and operational controls.
- Keep API keys out of source files and Git. If external enrichment is added, load credentials from environment variables or a secrets manager and handle timeouts, rate limits, and sensitive-data restrictions.

## Known limits

- The local intelligence list is small and may be stale or incomplete.
- There is no domain-age, reputation-service, or URL-path analysis. A malicious URL path on an otherwise benign domain can be missed.
- The domain expression recognizes only a limited set of suffixes (`com`, `net`, `org`, and `example`).
- The IPv4 expression checks address shape but does not validate that each octet is in the range 0–255.
- Duplicate/conflicting intelligence rows are not reconciled; the current dictionary lookup retains one row for an indicator.
- The VIP list is hard-coded and only changes an otherwise benign `CLOSE` to `REVIEW`.
- The sample script prints recommended response steps; it does not perform them.

## Test cases and results

The guide reports these six-alert run results. The original playbook produced **4 escalated, 1 auto-closed, and 1 review**. With the VIP guardrail, alert A-103 (`alice`) changes from `CLOSE` to `REVIEW`, producing **4 escalated, 0 auto-closed, and 2 reviews**.

| Case | Expected behavior | Result / status |
| --- | --- | --- |
| A-101, A-102, A-104, and A-105 match malicious indicators | Escalate each alert and show its matched evidence | Guide reports all four escalated in the six-alert run |
| A-103 matches benign indicators and belongs to `alice` | VIP guardrail sends it to review rather than auto-closing | Guide reports A-103 changed to review; VIP run total is 4 escalated, 0 closed, 2 review |
| A-106 has an unknown indicator and no local match | Review; do not close as benign | Guide reports no local match and review |
| Alert has no extractable indicators | Review, not close | Expected edge-case behavior; no separate execution result provided |
| Conflicting duplicate rows exist for one indicator | Detect/report the conflict and send for review | Current implementation does not reconcile conflicts; this remains a known limitation, not a passing test |
| A benign-listed domain has a malicious URL path | Review using URL/path reputation | Current implementation does not inspect URL paths; this remains a known limitation, not a passing test |

Only the six-alert outcomes above are reported by the guide. The additional edge cases are documented expectations and limitations; no separate test run is claimed here.

## Review schedule

- Sample automatically closed alerts weekly for false negatives.
- Review and update the allowlist monthly, with an owner and reason for each entry.
- Revisit the playbook after changes to extraction rules, intelligence sources, or response policy.

## Secrets

No secrets are required by this local playbook. Never commit API keys. If an API integration is added, read keys from environment variables or an approved secrets manager.
