# Real-World Pegasus Cases (Defensive Analysis)

> **Safety note:** This is a **defensive** summary of public reporting and advisories. No exploit instructions.

## Case 1 — WhatsApp VoIP RCE (2019) | CVE-2019-3568
**What was publicly reported:** NVD describes a WhatsApp VoIP stack buffer overflow enabling remote code execution via crafted RTCP packets to a target number.

**Defensive takeaways:**
- VoIP and protocol parsers are high-risk attack surfaces.
- Patch velocity matters: affected versions were fixed in updated WhatsApp releases.
- Detection typically depends on retrospective investigation (device artifacts + IOC hunting).

## Case 2 — FORCEDENTRY iMessage zero-click (2021) | CVE-2021-30860
**What was publicly reported:** Citizen Lab documented a “zero-click” exploit (FORCEDENTRY) captured in the wild and used to deliver Pegasus.
Google Project Zero published a deep technical analysis of the exploit sample shared by Citizen Lab.

**Defensive takeaways:**
- Attachment/preview parsing is a prime target for zero-click chains.
- Even “modern” mitigations can be bypassed by novel chains.
- Incident response often requires specialized forensic workflows and IOC correlation.

## Case 3 — BLASTPASS zero-click (2023) | iMessage + PassKit attachments
**What was publicly reported:** CERT-EU summarized an actively exploited zero-click chain called BLASTPASS delivering Pegasus, involving PassKit attachments and malicious images via iMessage.

**Defensive takeaways:**
- “Rich” attachment types and specialized OS components expand attack surface.
- Treat urgent iOS security updates as high priority for high-risk users.
- Defensive logging + IOC hunts can help, but may be incomplete.

## Case 4 — Pegasus Project forensic methodology (2021)
**What was publicly reported:** Amnesty documented forensic traces and methodology for identifying Pegasus targeting/infection artifacts on iOS/Android, with IOC sharing to support verification.

**Defensive takeaways:**
- Standardize evidence handling (chain of custody, hashing, encrypted storage).
- Understand false positives/negatives: IOC hits ≠ proof; no hits ≠ clean.
- Combine device artifacts + infrastructure hunting where legally permitted.

## General pattern across cases
1. Exploit a high-risk mobile parsing surface.
2. Chain vulnerabilities to escape sandbox / elevate privileges.
3. Run a modular implant and exfiltrate selectively.
4. Reduce traces and rotate infrastructure.

## Suggested citations for your report
- NVD CVE-2019-3568: https://nvd.nist.gov/vuln/detail/CVE-2019-3568
- Citizen Lab FORCEDENTRY: https://citizenlab.ca/2021/09/forcedentry-nso-group-imessage-zero-click-exploit-captured-in-the-wild/
- Project Zero deep dive: https://projectzero.google/2021/12/a-deep-dive-into-nso-zero-click.html
- CERT-EU BLASTPASS: https://cert.europa.eu/publications/security-advisories/2023-061/
- Amnesty investigations IOCs: https://github.com/AmnestyTech/investigations
- Amnesty methodology report page: https://www.amnesty.org/en/latest/research/2021/07/forensic-methodology-report-how-to-catch-nso-groups-pegasus/
