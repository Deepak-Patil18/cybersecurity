# Email Analysis Report — Ticket 4001

## Verdict: Phishing | Confidence: High

## Summary
The message impersonates Accounts Payable and pressures Priya Sharma to open an invoice link or attachment. The From, Return-Path, and Reply-To addresses do not align, SPF and DMARC fail, DKIM is absent, and the attachment name ends in `.pdf.exe`; these are strong phishing indicators. The supplied email does not establish whether the recipient clicked the link or opened the attachment.

## Evidence

- **Sender mismatch:** From `billing@secure-invoice-review[.]example` / Return-Path `bounce@mailer-x9[.]example` / Reply-To `payments@freemail-box[.]example`
- **Authentication:** SPF fail / DKIM none / DMARC fail
- **Origin IP (external hop shown in Received):** `203.0.113.45`
- **Link (defanged):** displayed as `https://portal.company.example/invoice` → actual `hxxp://secure-invoice-review[.]example/login/verify.php?id=8842`
- **Attachment:** `Invoice_Q3.pdf.exe` / MIME type `application/octet-stream` / SHA256 `4437c0737fe571394c74a724f7a877678923ddeed8baf6c42d8018df1573a825`

The attachment hash is calculated from the base64 sample in this training email. The decoded content is the harmless text `MZ-FAKE-SAMPLE-bootcamp-harmless`; this is a synthetic sample, not evidence of a live malware file.

## IOCs (defanged)

- Sender domain: `secure-invoice-review[.]example`
- Return-Path domain: `mailer-x9[.]example`
- Reply-To domain: `freemail-box[.]example`
- External relay IP: `203.0.113.45`
- Phishing URL: `hxxp://secure-invoice-review[.]example/login/verify.php?id=8842`
- Attachment: `Invoice_Q3.pdf.exe`
- Training-sample SHA256: `4437c0737fe571394c74a724f7a877678923ddeed8baf6c42d8018df1573a825`
- Message-ID: `<7f3a91@mailer-x9.example>`

## ATT&CK mapping

- **Phishing: Spearphishing Attachment (T1566.001):** the message carried an executable-named attachment. Delivery is observed; execution is not established.
- **Phishing: Spearphishing Link (T1566.002):** the message contained a deceptive link to a non-company domain. The email alone does not prove the link was clicked.

## Scope and actions

- **Search mail gateway for:** Message-ID `<7f3a91@mailer-x9.example>`, sender, recipient, subject, URL, and attachment hash; identify any additional recipients or copies.
- **Block:** the phishing URL and sender infrastructure using the organization’s mail and web controls; avoid broadly blocking unrelated providers without corroborating evidence.
- **Purge:** copies of this message from affected mailboxes after preserving a sample for investigation.
- **If clicked or opened:** check proxy and endpoint logs for the domain, URL, download, and process execution; reset credentials if they were entered; isolate the host if execution or other suspicious behavior is found.

## Prevention
Enforce DMARC policy, use external-mail banners and attachment filtering, provide phishing training, and make reporting easy with a report-phish button. Verify the recipient’s click and endpoint activity before concluding that the attachment or link executed.
