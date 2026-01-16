# Methodology (University-ready)

## Objective
Provide a defensible, reproducible way to:
1) summarize Pegasus as a threat model (attack surfaces, exploit chains, defender impacts)
2) review real-world public cases
3) run a safe, consent-based IOC verification workflow

## Research questions
- Which mobile attack surfaces repeatedly appear in Pegasus-linked public cases?
- Why do “zero-click” chains complicate detection and incident response?
- What does an IOC-based verification workflow look like in practice?

## Data sources (public)
- vulnerability records (CVE/NVD)
- primary investigative reports (e.g., Citizen Lab)
- defensive advisories (e.g., CERT-EU)
- IOC repositories (STIX2), including Amnesty investigations
- tool documentation (MVT)

## Lab workflow (defensive)
1. Create an encrypted iOS backup (or collect permitted Android artifacts).
2. Acquire public STIX2 IOCs.
3. Use MVT to scan the backup / artifacts.
4. Parse output and summarize hits.
5. Optionally hunt extracted domains in network logs.

## Limitations and validity
- IOC matches can be false positives.
- No IOC hits does not prove absence of compromise.
- Advanced implants may reduce available artifacts.

## Evidence handling notes
- Use encrypted storage for backups/output.
- Minimize data sharing; redact personal content in reports.
- Record tool versions and timestamps for reproducibility.
