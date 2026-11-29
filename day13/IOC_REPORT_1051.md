# IOC Report — Ticket 1051

## Summary
Priya Sharma reported a suspected phishing email from `billing@secure-invoice-review[.]example`, with a matching reply-to address and a link to the same domain. The attachment hash and repeated HTTPS connections from WS-014 to 198.51.100.77, followed by a noted second-stage payload URL, make this a high-confidence security incident; the available notes do not establish whether the attachment executed or whether credentials were used.

## Indicators (defanged)

| Type | Value | Source of intel | Confidence |
| --- | --- | --- | --- |
| IP | 198.51.100.77 | Proxy logs: WS-014 connected on port 443 at 09:12 and every 60 seconds afterward | High for the observed repeated connection; reputation lookup result not recorded |
| Domain | secure-invoice-review[.]example | Email sender, reply-to, and link | High for association with the reported phishing email; independent reputation result not recorded |
| URL | hxxp://files-update-center[.]example/payload.bin | Incident notes identify it as the second-stage download | High for its association with the case; independent reputation result not recorded |
| SHA256 | d16c047a1f5e1c0084aef3782f73c5ecfe370e4a5f883654582857295ab20d39 | Invoice_Q3.xlsm attachment in incident notes | High for the attachment-to-hash association; scan result not recorded here |

## Link to other incidents

The notes say WS-014 also contacted 203.0.113.45, the source IP recorded in Alert 1042. This host and indicator overlap warrant timeline correlation and investigation. The available notes do not prove that the same actor or activity caused both incidents.

## Recommended actions

1. Preserve the reported email, attachment, proxy records, and WS-014 endpoint evidence; contain the workstation under the incident-response procedure.
2. Block or monitor the listed indicators at email and network controls, and search mailboxes and proxy records for additional recipients or affected hosts.
3. Determine whether the attachment or URL executed and whether credentials were exposed; take credential-remediation actions if evidence supports exposure.

## Detection gaps and lessons learned

Correlate reported phishing emails with proxy and endpoint activity, alert on repeated outbound connections such as the 60-second pattern, and check attachment hashes before allowing execution. The notes support phishing delivery and suspected follow-on network activity; they do not establish execution, persistence, or data theft. Review email-authentication and sandbox evidence if available, since those results are not included in the incident notes.
