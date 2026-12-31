---
name: investigate-ot-incident
description: Structure the defensive response to a suspected OT cyber incident or unexplained control-system behavior - timeline, evidence preservation, containment options, recovery and lessons learned. Use when something in OT behaves wrongly and cyber causes are possible. Defensive only; never use for attack, exploitation or attribution speculation.
---

# Investigate an OT incident (defensive)

- **Area:** skills
- **Scope:** Structure the defensive response to a suspected OT cyber incident or unexplained control-system behavior - timeline, evidence preservation, containment options, recovery and lessons learned.
- **Last reviewed:** 2026-12-23
- **Reviewer:** Kremer ICS Academy
- **Confidence:** high as professional guidance and method; site facts, product capabilities and standard editions must be verified against primary sources at use time

## Purpose

Bring order to the first hours of an OT incident, where the wrong move can destroy evidence, stop production unnecessarily, or restart a compromised system. This skill builds a factual timeline, separates what is known from what is assumed, and frames containment and recovery decisions for the responsible people. Safety and process integrity outrank forensic completeness.

## When not to use this skill

- Anyone asks for attack techniques, exploit use, malware analysis tradecraft, or how to access systems. Refuse; defensive response only.
- People or the environment are in immediate danger. Emergency and safety procedures come first; this skill starts after the process is safe.
- The request is to attribute the incident to an actor. Record facts; attribution is for authorities and specialists.

## Inputs to request

Mandatory:

- What was observed, by whom, and when, in plain language: alarms, screen behavior, equipment behavior, messages received.
- Current process state: running, degraded, stopped, and whether safety systems are healthy.
- What has already been done: restarts, disconnections, password changes, vendor calls. Actions already taken change the evidence picture.
- Available records: historian trends, alarm/event logs, firewall or jump-host logs, backup status and dates.

Desirable: network zone diagram (sanitized), asset inventory, recent changes and remote-access sessions, endpoint protection alerts.

Never request credentials, real addresses, or raw logs containing site identifiers for an external AI tool. Work from sanitized summaries and timestamps.

## Workflow

1. **Stabilize and scope.** Confirm the process is in a safe state and safety systems are unaffected. Define the affected scope: which systems show symptoms, which are known clean, which are unknown. Unknown is a category, not a failure.
2. **Build the timeline.** Every event with timestamp and source: first anomaly, operator actions, system messages, remote sessions, changes. Mark gaps explicitly. Synchronize clocks mentally: note which systems may disagree on time.
3. **Separate facts, reports and assumptions.** Label each timeline entry. "The HMI froze" is a fact; "we were hacked" is an assumption until evidence supports it. Equipment, software and human causes explain many OT anomalies; keep those hypotheses alive alongside cyber ones until evidence separates them.
4. **Preserve evidence before fixing.** Before restarts or rebuilds, capture what is cheap to capture: photographs of screens, exported logs, historian extracts, controller program uploads compared against known-good backups. Note what was already lost to earlier restarts without blame.
5. **Frame containment options.** For each option (isolate a zone, disable remote access, disconnect a workstation, keep running with monitoring) state: what it protects, what production or safety function it affects, and who must approve. Containment that blinds operators or defeats protection needs the responsible engineer's explicit decision.
6. **Plan recovery from known-good.** Restore from verified backups, change credentials that may have been exposed, verify controller logic against known-good copies before restart, and define heightened monitoring for the first days back. See [`backup-restore-recovery.md`](../../ot-cybersecurity/backup-restore-recovery.md).
7. **Record decisions and lessons.** Who decided what, when, on what evidence. Lessons learned become changes: inventory gaps, logging gaps, remote-access weaknesses, backup gaps, each with an owner.
8. **Check response readiness gaps exposed by the incident.** Was there an OT-specific plan, named decision-makers for isolation and manual operation, working out-of-band contacts, and exercised restore? Record each missing capability as a program action, not as individual blame. See [`ot-security-program-priorities.md`](../../ot-cybersecurity/ot-security-program-priorities.md).

## Output format

```text
OT incident record: <date, affected area type>
Process and safety state: <current state, safety systems status>
Scope: affected / known clean / unknown
Timeline: <timestamp - event - source - fact/report/assumption>
Hypotheses: <cyber and non-cyber, evidence for and against each>
Evidence preserved / lost: <what, where stored>
Containment options: <option, protects, impacts, approver, decision>
Recovery plan: <restore source, credential actions, verification, monitoring>
Decisions log: <decision, owner, time, basis>
Lessons and follow-up actions: <action, owner>
Open questions
```

## Common failure modes this skill must catch

- Restarting everything immediately, destroying evidence and possibly spreading the problem.
- Declaring a cyber incident, or ruling one out, before a timeline exists.
- Restoring from the most recent backup without checking whether it predates the compromise.
- Changing passwords on one system while shared accounts remain valid elsewhere.
- Containment that disconnects operators from view or control of a running process.
- Incident closed with no lessons, so the same path stays open.
- Detection treated as response: alert received quickly, but no exercised OT decision path for isolation, manual operation or recovery.
- IT compromise assumed irrelevant to OT, without tracing shared identity, remote access and historian or jump-host paths.
- Trusting the operator display as ground truth when the supervisory layer itself may be deceived; cross-check against independent indication and physical behaviour.
- Never comparing running controller logic against the approved known-good copy, so an unauthorized logic change stays invisible.
- Forgetting removable-media and engineering-laptop paths when scoping how a separated network was reached.

## Worked example

Input: night shift reports an HMI showing frozen values while the process runs normally on local indication; a vendor remote session occurred the previous afternoon; workstation was restarted once before anyone recorded the screen.

Expected output summary: scope limited to one HMI station, controllers and safety systems reported healthy; timeline built with the restart marked as evidence lost; hypotheses kept open: workstation software fault, network issue, unauthorized access via vendor session; evidence steps: export jump-host and firewall logs for the vendor window, compare controller programs to known-good; containment option framed: disable vendor remote access pending review, low production impact, approver named; recovery: rebuild HMI from known-good image, rotate shared credentials.

## Quality checks

- [ ] Safety and process state established before investigation steps
- [ ] Timeline entries labeled fact, report or assumption, with sources
- [ ] Non-cyber hypotheses considered alongside cyber ones
- [ ] Containment options state production and safety impact and approver
- [ ] Recovery uses verified known-good sources, not just latest backups
- [ ] No attack instructions, no attribution claims, no credentials recorded

## Safety boundaries and escalation

- Life safety and environmental protection override evidence, production and this workflow.
- Escalate immediately to site management, the OT security owner and, per site policy and law, authorities or the national CERT when malicious activity is credible.
- Legal, insurance and regulatory notification decisions belong to management, not this skill.
- Handle incident records as sensitive; anonymize before any external AI use.

## References

- [`backup-restore-recovery.md`](../../ot-cybersecurity/backup-restore-recovery.md): known-good restore and recovery order
- [`remote-access-and-vendors.md`](../../ot-cybersecurity/remote-access-and-vendors.md): reviewing vendor sessions and closing access paths
- [`ot-asset-inventory.md`](../../ot-cybersecurity/ot-asset-inventory.md): scoping what is affected requires knowing what exists
- [`iec-62443.md`](../../standards/iec-62443.md): zones and conduits as containment boundaries
- [`stuxnet-defensive-lessons.md`](../../case-studies/stuxnet-defensive-lessons.md): removable media, engineering-station trust, deceived displays and logic verification
- [`ot-security-program-priorities.md`](../../ot-cybersecurity/ot-security-program-priorities.md): response readiness, defensible architecture and monitoring coverage
- [`operator-stations-servers-and-time-synchronization.md`](../../hmi-scada/operator-stations-servers-and-time-synchronization.md): clock discipline deciding whether event order across devices can be trusted
- NIST SP 800-61 Rev. 3, "Incident Response Recommendations and Considerations for Cybersecurity Risk Management" (2025): preparation, detection, response, recovery and continuous improvement framing. https://csrc.nist.gov/pubs/sp/800/61/r3/final
