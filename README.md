# 🕵️ Pegasus Spyware — Defensive / Forensic Analysis (University Cybersecurity Project)

> **Scope & safety:** This repository is for **education and defensive analysis** only.  
> It **does not** include exploit code, payloads, or instructions to compromise devices.

## Why this repo exists
Pegasus is widely reported as a high-end, modular spyware platform used in targeted surveillance. From a defender’s viewpoint,
Pegasus is valuable to study because it illustrates **modern mobile threat tradecraft**:
- exploitation of **high-risk parsing surfaces** (messaging, attachments, preview rendering, VoIP)
- **exploit chains** (initial execution → sandbox escape/privilege escalation → implant)
- **stealth + anti-forensics**
- reliance on **IOC correlation** and careful mobile forensics rather than classic “AV signature” detection

This repo gives you a professional, university-ready structure:
- **clear technical explanation** (non-operational)
- **real-world case studies**
- a **reproducible defensive lab** using **MVT** and public **STIX2** indicators
- small **defensive scripts** that help summarize results and hunt IOCs

---

## Repository map
- `README.md` — project overview + lab guide
- `docs/ATTACK_CHAIN_MODEL.md` — defender-focused attack chain model (non-operational)
- `docs/REAL_WORLD_CASES.md` — public case studies + defender takeaways
- `docs/METHODOLOGY.md` — methodology section for a university report
- `tools/` — defensive helpers:
  - `summarize_mvt_output.py` — summarize MVT JSON outputs
  - `extract_domains_from_stix2.py` — extract domains from STIX2 bundles
  - `hunt_domains_in_logs.py` — hunt domains in text logs
  - `domains_to_suricata.py` — generate Suricata DNS rules from domains

---

## Table of Contents
- [Background: What is Pegasus?](#background-what-is-pegasus)
- [Threat model](#threat-model)
- [How Pegasus works (conceptual)](#how-pegasus-works-conceptual)
- [Why detection is hard](#why-detection-is-hard)
- [Real-world case studies](#real-world-case-studies)
- [Defensive Lab: MVT + IOCs](#defensive-lab-mvt--iocs)
  - [Lab prerequisites](#lab-prerequisites)
  - [Step 1 — Install](#step-1--install)
  - [Step 2 — Acquire indicators (STIX2 IOCs)](#step-2--acquire-indicators-stix2-iocs)
  - [Step 3 — Create a backup (iOS)](#step-3--create-a-backup-ios)
  - [Step 4 — Run MVT](#step-4--run-mvt)
  - [Step 5 — Interpret results](#step-5--interpret-results)
  - [Step 6 — Defensive hunting (domains)](#step-6--defensive-hunting-domains)
  - [Step 7 — Optional: generate Suricata rules](#step-7--optional-generate-suricata-rules)
- [Reporting template](#reporting-template)
- [Limitations](#limitations)
- [Ethics](#ethics)
- [References](#references)

---

## Background: What is Pegasus?
Pegasus is reported as a sophisticated spyware platform used in targeted operations against specific individuals.
In “zero-click” scenarios, compromise can occur **without the target tapping a link** (e.g., when a device processes a malicious message/attachment automatically).

**Important clarification for cybersecurity reports:** endpoint compromise is different from “breaking encryption.”
Many secure messaging apps are encrypted in transit, but if an attacker compromises the endpoint,
they may access content **after it is decrypted on the device**.

---

## Threat model
Use this framing in your report/presentation.

### Assets at risk
- private communications (messages, call history, metadata)
- device sensors (microphone, camera)
- location data and movement patterns
- authentication material (tokens, session data), depending on compromise depth
- contacts, photos, files

### Typical adversary advantages
- access to **0-days / 1-days** and advanced exploit engineering
- ability to chain vulnerabilities across multiple components
- infrastructure rotation and OPSEC
- stealth to reduce forensic artifacts

### Defender goals
- reduce exposure window (patching)
- harden high-risk users and endpoints
- detect compromise using **forensic artifacts + IOC correlation**
- preserve evidence for incident response

---

## How Pegasus works (conceptual)
A simplified “defender model” of the chain:

```mermaid
flowchart TD
  A[Targeting & Delivery] --> B[Initial Exploit in Risky Parser]
  B --> C[Sandbox Escape / Privilege Escalation]
  C --> D[Implant Executes Tasks]
  D --> E[C2 Tasking + Exfiltration]
  D --> F[Anti-Forensics / Trace Reduction]
```

Typical high-risk surfaces:
- **Messaging stacks** (attachment parsing, preview rendering)
- **VoIP stacks** (protocol parsing, call setup)
- “rich content” processed automatically (images, documents, special attachment types)

See deeper explanation: [`docs/ATTACK_CHAIN_MODEL.md`](docs/ATTACK_CHAIN_MODEL.md)

---

## Why detection is hard
Advanced mobile spyware can be difficult to identify because:
- attacks may be **zero-click** (no user-visible phishing)
- implants can reduce **on-disk** traces
- activity may be intermittent and blend into normal traffic
- security controls are bypassed via exploit chains

Because of this, defenders often rely on:
- **mobile forensics** (backups, crash logs, analytics logs)
- **indicator matching** (STIX2 IOCs) using tools like **MVT**
- cautious interpretation (false positives/negatives are possible)

---

## Real-world case studies
For case studies and defensive takeaways, see:
- [`docs/REAL_WORLD_CASES.md`](docs/REAL_WORLD_CASES.md)

Suggested citations for your report include:
- CVE-2019-3568 (WhatsApp VoIP RCE): https://nvd.nist.gov/vuln/detail/CVE-2019-3568
- Citizen Lab FORCEDENTRY (2021): https://citizenlab.ca/2021/09/forcedentry-nso-group-imessage-zero-click-exploit-captured-in-the-wild/
- Project Zero deep dive (2021): https://projectzero.google/2021/12/a-deep-dive-into-nso-zero-click.html
- CERT-EU BLASTPASS (2023): https://cert.europa.eu/publications/security-advisories/2023-061/
- Amnesty investigations IOCs: https://github.com/AmnestyTech/investigations
- Amnesty forensic methodology report page: https://www.amnesty.org/en/latest/research/2021/07/forensic-methodology-report-how-to-catch-nso-groups-pegasus/

---

# Defensive Lab: MVT + IOCs

## Lab prerequisites
- You must have **permission** to analyze the device/backup.
- Use an **encrypted** backup (recommended) and protect output files.
- This lab is designed for **local, consent-based investigation**.

### What you will produce
- `mvt_out/` — MVT analysis outputs (JSON/text)
- `pegasus_domains.txt` — domain IOC list extracted from STIX2
- `pegasus_dns.rules` — Suricata DNS rules (optional)

---

## Step 1 — Install
```bash
python3 -m venv venv
source venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt

mvt-ios --help
mvt-android --help
```

Troubleshooting tips:
- If `mvt-ios` isn’t found, ensure your virtualenv is active.
- On some systems you may need additional build tools for Python packages.

---

## Step 2 — Acquire indicators (STIX2 IOCs)
MVT supports scanning using IOC bundles (including STIX2). Download:
```bash
mkdir -p iocs
mvt-ios download-iocs --output iocs/
```

Alternative approach (common in university labs):
- Clone `https://github.com/AmnestyTech/investigations`
- Choose a STIX2 file to scan with and point MVT at it.

---

## Step 3 — Create a backup (iOS)
Create a local iOS backup with Finder (macOS) or iTunes (Windows).
**Prefer encrypted backups** to maximize available artifacts.

You will scan the backup directory path in the next step.

---

## Step 4 — Run MVT
Scan an iOS backup using the downloaded IOC bundle folder:
```bash
mkdir -p mvt_out
mvt-ios check-backup --output mvt_out/ --iocs iocs/ /path/to/ios/backup/
```

Or scan with a specific STIX2 file:
```bash
mvt-ios check-iocs --iocs /path/to/pegasus.stix2 --output mvt_out/ /path/to/ios/backup/
```

**Operational advice (defensive):**
- Capture tool versions and timestamps for reproducibility.
- Store outputs securely.

---

## Step 5 — Interpret results
Summarize MVT outputs:
```bash
python tools/summarize_mvt_output.py mvt_out/
```

### How to write your findings (defensive)
When reporting “hits,” include:
- which indicator matched (domain, identifier, etc.)
- which artifact/log source produced the match
- date/time context (if present)
- confidence rating (low/medium/high)
- alternative explanations (possible false positive)

> **Important:** IOC matches are **not** proof by themselves; they are leads that require corroboration.
> No hits does **not** prove the device is clean.

---

## Step 6 — Defensive hunting (domains)
Extract domain indicators from a STIX2 file:
```bash
python tools/extract_domains_from_stix2.py /path/to/pegasus.stix2 > pegasus_domains.txt
```

Hunt these domains in network logs (DNS/proxy/firewall exports):
```bash
python tools/hunt_domains_in_logs.py pegasus_domains.txt /path/to/proxy_or_dns.log
```

If you get hits, collect:
- the full log lines (redact private info in reports)
- timestamps
- source IP / device identifier (if available)
- whether the traffic is DNS query, HTTP(S) SNI, proxy request, etc.

---

## Step 7 — Optional: generate Suricata rules
Generate Suricata DNS rules from the domains list:
```bash
python tools/domains_to_suricata.py pegasus_domains.txt > pegasus_dns.rules
```

**Note:** This is a lab convenience. In production, ensure:
- rule SID ranges match your environment
- you tune rules to reduce false positives
- you validate legal/organizational policies for monitoring

---

## Reporting template
Use this structure for a professional submission:

### 1) Executive summary
- What you studied, why it matters, and key findings.

### 2) Threat model
- Target profile, likely attack surfaces, assets, impact.

### 3) Case studies
- Summaries + common patterns across cases (parser exploitation, chaining, stealth).

### 4) Lab methodology
- What tools and IOCs were used; what artifacts were scanned.

### 5) Results
- Matches/hits with evidence, dates, and confidence rating.

### 6) Limitations
- Data gaps, false positive risk, and why absence of evidence is not evidence of absence.

### 7) Recommendations
- patching, hardening, incident response readiness, monitoring improvements.

---

## Limitations
- Public IOCs can be incomplete or outdated; infrastructure may rotate.
- Mobile forensics depends heavily on what artifacts are available (device, OS version, backup type).
- Some traces may be ephemeral or removed.
- False positives are possible, especially when matching domains or generic artifacts.

---

## Ethics
- Only analyze devices you own or have explicit permission to examine.
- Treat backups and outputs as sensitive evidence (privacy, retention, encryption).
- Do not attempt to reproduce exploitation against real systems.

---

## References
- MVT docs: https://docs.mvt.re/
- MVT IOCs/STIX2: https://docs.mvt.re/en/latest/iocs/
- Amnesty investigations IOCs: https://github.com/AmnestyTech/investigations
- Amnesty forensic methodology report page: https://www.amnesty.org/en/latest/research/2021/07/forensic-methodology-report-how-to-catch-nso-groups-pegasus/
- Citizen Lab FORCEDENTRY: https://citizenlab.ca/2021/09/forcedentry-nso-group-imessage-zero-click-exploit-captured-in-the-wild/
- Google Project Zero deep dive: https://projectzero.google/2021/12/a-deep-dive-into-nso-zero-click.html
- CERT-EU BLASTPASS advisory: https://cert.europa.eu/publications/security-advisories/2023-061/
- NVD CVE-2019-3568: https://nvd.nist.gov/vuln/detail/CVE-2019-3568
