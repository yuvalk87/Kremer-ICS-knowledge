# MITRE ATT&CK for ICS: Mapping Detection Coverage Without Chasing Every Technique

- **Area:** OT cybersecurity
- **Scope:** Using the MITRE ATT&CK Matrix for ICS defensively: understanding its tactics and techniques, mapping existing detection and prevention coverage, prioritising gaps, and structuring exercises and incident language. This entry contains no attack instructions, exploit detail or emulation procedures.
- **Standard or source edition:** MITRE ATT&CK for ICS matrix (continuously updated; reviewed as published on the review date below); NIST SP 800-82 Rev. 3, *Guide to Operational Technology (OT) Security* (2023), for the defensive architecture and monitoring context.
- **Last reviewed:** 2026-12-31
- **Confidence:** high for the matrix structure and defensive uses described; medium for technique counts, which change as MITRE updates the matrix and should be rechecked before citation.
- **Reviewer:** Kremer ICS Academy

## Summary

MITRE ATT&CK for ICS is a catalogue of adversary behaviour against industrial control systems, organised as tactics — the goals an attacker pursues — and techniques — the ways those goals are achieved. Its defensive value is not the catalogue itself but the shared language and the coverage map it enables: a plant can state, tactic by tactic, what it would prevent, what it would detect, what it would only discover afterwards, and what it cannot see at all. Used that way, the matrix turns vague anxiety about "advanced threats" into a prioritised list of detection and architecture improvements. Used badly, it becomes a bingo card of technique names with no relationship to the plant's actual paths, assets or process consequences.

## Key concepts

### Tactics and techniques

The ICS matrix spans twelve tactics. The early ones resemble enterprise intrusion — Initial Access, Execution, Persistence, Privilege Escalation, Evasion, Discovery, Lateral Movement, Collection and Command and Control — while the final three are distinctly industrial: **Inhibit Response Function** (preventing protective or response mechanisms from working), **Impair Process Control** (manipulating the process through its own control functions) and **Impact** (loss of view, loss of control, loss of safety, damage to property and similar outcomes). That tail of the matrix is the point: in OT, the adversary's goal is usually a physical effect, and defensive planning should start from which effects the plant must never allow and work backwards.

Techniques sit under each tactic, some with sub-techniques, and are tagged by platform — embedded devices, Windows, Linux and network devices in the current matrix. Names such as External Remote Services, Valid Accounts, Program Download, Modify Program, Alarm Suppression and Manipulation of View describe behaviours defenders can look for in logs, network traffic and process data, without needing to know how any specific exploit works.

### A model of behaviour, not a threat list

ATT&CK describes how adversaries have behaved and could behave; it is not a prediction for a specific plant, a ranking of likelihood, or a compliance requirement. Relevance filtering is the defender's job: which techniques are plausible given this plant's connectivity, vendors, protocols and exposure, and which would matter given its process hazards. Threat intelligence and sector reporting help that filtering; the matrix alone does not.

### Coverage mapping

For each relevant technique, record honestly which of four states applies: **prevented** by architecture or configuration, **detected** by a named log source, sensor or process check with an alert someone triages, **discoverable** only through forensics or periodic review, or **not visible**. The evidence column matters more than the colour: "detected" should name the data source, where it is collected, and who acts on it. A sensor on one segment does not create plant-wide coverage, and encrypted or proprietary traffic limits what network monitoring can claim.

### Detection needs process context

Many ICS techniques are only distinguishable from legitimate engineering by context: a program download during a planned outage by a named engineer is maintenance; the same event at 03:00 from an unusual host is an incident. Coverage therefore pairs cyber telemetry — authentication, jump-host and firewall logs, passive network monitoring, controller change records — with operations context such as mode, maintenance windows and approved work. NIST SP 800-82 Rev. 3 makes the same point in architecture terms: monitoring, segmentation and access control are designed together, not bought separately.

## Practical guidance

### Build the map in a defensible order

1. **Start from impact.** With operations and process safety, name the Impact outcomes that must be prevented — for example loss of protection or manipulation of view on a specific unit — and trace backwards through Impair Process Control and Inhibit Response Function to the techniques that could produce them here.
2. **Filter by your architecture.** Use the definitive architecture record (see [`definitive-ot-architecture-record.md`](definitive-ot-architecture-record.md)) to keep techniques that match real paths: remote access routes, engineering workstations, historian and DMZ flows, removable media, vendor connections. Park the rest explicitly rather than pretending to cover them.
3. **Score coverage with evidence.** For each kept technique, name the preventive control, the detection data source and the response owner, or mark the gap. Involve the people who would actually receive the alert.
4. **Prioritise gaps by path and consequence.** A detection gap on the vendor remote-access path into a safety-relevant zone outranks a gap on an isolated test system. Feed the priorities into the same queue as vulnerability work (see [`risk-based-vulnerability-management.md`](risk-based-vulnerability-management.md)) so architecture, patching and monitoring compete on risk, not on budget silos.
5. **Exercise against the map.** Tabletop scenarios written in tactic language — loss of view, untrusted indications, suspected logic change — test decision-making without touching live systems, and reveal whether claimed detection actually reaches a human who can act.

### Use the matrix in incidents and reporting

Tactic and technique names give operations, engineering, security and external responders a common vocabulary during an incident and in lessons learned afterwards. Record which techniques were observed, which were ruled out and which remain unknown; that discipline prevents both over-claiming attribution and under-scoping the response. After the incident, update the coverage map — it is a living record, reviewed when architecture, vendors or threat reporting change, and when MITRE updates the matrix.

### Metrics

Percentage of relevant techniques in each coverage state, weighted by zone criticality; number of gaps with owner and date; time from alert to operations decision in exercises; data sources actually flowing versus designed. Avoid reporting raw technique counts covered, which rewards mapping easy techniques instead of closing dangerous gaps.

## Common mistakes

- Treating the matrix as a checklist to complete rather than a model to filter by plant reality.
- Claiming detection because a tool lists a technique name, without verifying the data source exists in this plant and reaches a triage process.
- Mapping only IT-style early tactics and ignoring Inhibit Response Function, Impair Process Control and Impact, where OT consequences live.
- Copying another sector's coverage map; connectivity, protocols and hazards differ too much.
- Using technique language to speculate about attribution during an incident instead of describing observed behaviour.
- Building the map once for an audit and never updating it after architecture or vendor changes.

## Limits

- The matrix is continuously updated; tactic and technique counts, names and platform tags cited from it must be rechecked against the current version before reuse.
- ATT&CK describes adversary behaviour, not defender control effectiveness; a mapped control still needs testing in the plant's own configuration.
- Coverage mapping cannot see what the architecture does not expose: unlogged vendor paths, unknown connections and unmonitored zones remain blind spots regardless of matrix completeness.
- Some techniques have no reliable technical detection in legacy environments; the honest answer may be prevention, segmentation and process safeguards rather than a detection claim.

## Sources

- MITRE, *ATT&CK Matrix for ICS*. https://attack.mitre.org/matrices/ics/
- National Institute of Standards and Technology (NIST), *SP 800-82 Rev. 3, Guide to Operational Technology (OT) Security*, September 2023. https://csrc.nist.gov/pubs/sp/800/82/r3/final
