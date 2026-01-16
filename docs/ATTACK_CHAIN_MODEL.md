# Attack-Chain Model (Non-Operational)

This document explains *how real-world “zero-click” mobile spyware campaigns typically succeed* at a **high level**.
It is written for defenders and does **not** include exploit code.

## The typical chain

### 1) Delivery to a risky parsing surface
Common high-risk surfaces (seen repeatedly in public cases):
- messaging stacks (e.g., iMessage), including attachment parsing and preview generation
- VoIP protocol stacks (e.g., WhatsApp calls)
- “rich content” file formats processed automatically (images, PDFs, special attachments)

### 2) Initial code execution (memory corruption / logic bugs)
Attackers exploit a vulnerability in a parser/decoder to gain execution in a constrained process.

**Conceptual pseudocode (NOT real exploit code):**
```text
if parser_handles_untrusted_bytes:
    bug = memory_corruption_or_logic_error(untrusted_bytes)
    if bug_triggers:
        attacker_control_flow()
```

### 3) Sandbox escape / privilege escalation
Because mobile OSes sandbox apps, advanced attacks usually need extra steps (a “chain”) to:
- escape the sandbox
- gain higher privileges
- access more data sources

### 4) Implant execution + tasking
Once the implant runs, typical functions include:
- data collection (messages, media, call history, location)
- sensor access (mic/camera) depending on permissions/privilege
- selective exfiltration to reduce detection

### 5) C2 infrastructure + evasion
Operators use C2 to:
- issue commands
- upload selected data
- rotate or retire infrastructure when exposed

### 6) Anti-forensics
Advanced implants may reduce traces by:
- deleting temporary artifacts
- minimizing on-disk persistence
- limiting logging footprints

## Why defenders focus on IOCs + forensics
Because these attacks can be:
- “zero-click”
- short-lived in logs
- stealthy on disk

…defenders often rely on:
- forensic artifact review (backups, crash logs, analytics)
- IOC matching (domains, identifiers) using tools like MVT and STIX2 feeds.
