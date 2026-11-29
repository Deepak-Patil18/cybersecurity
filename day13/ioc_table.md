# IOC Table — Ticket 1051

| IOC | Type | Where seen | Tool to check | What a bad result looks like | Verdict / assessment |
| --- | --- | --- | --- | --- | --- |
| 198.51.100.77 | IP | WS-014 proxy logs; HTTPS on port 443 at 09:12 and every 60 seconds | AbuseIPDB, VirusTotal (if available) | Recent abuse reports or C2 classification | Suspicious: periodic outbound connections were observed; no external reputation result is recorded in the notes. |
| secure-invoice-review[.]example | Domain | Email sender, reply-to, and link | WHOIS, VirusTotal, urlscan (if available) | Recent registration or phishing classification | Suspicious: all three email fields point to this domain; no external reputation result is recorded. |
| files-update-center[.]example/payload.bin | URL | Incident notes identify it as a second-stage download | URLhaus, urlscan (if available) | Malware-download listing or malicious analysis | Suspected payload URL: associated with the case; no external feed result is recorded. |
| d16c047a1f5e1c0084aef3782f73c5ecfe370e4a5f883654582857295ab20d39 | SHA256 | Invoice_Q3.xlsm attachment | VirusTotal or approved malware-analysis service | Multiple detections or macro/dropper classification | Suspicious attachment hash: the notes establish the file association, but do not include a scan result. |
| 203.0.113.45 | IP | WS-014 proxy notes; also recorded in Alert 1042 | Internal incident records; approved reputation source if needed | Known brute-force or other malicious activity | Known malicious in the training case; WS-014 contact is a correlation lead, not proof of the same actor. |

*All domains and addresses are from the fictional training scenario. Reputation checks are listed as investigative steps; no external lookup results are claimed here.*
