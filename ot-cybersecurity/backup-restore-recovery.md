# OT Backup, Restore and Recovery

- **Area:** OT cybersecurity
- **Scope:** Backup (גיבוי), restore (שחזור) and recovery (התאוששות) for OT / IACS assets: controllers, safety-related systems where applicable, HMI and SCADA servers and clients, historians, engineering workstations, network and security devices, and the documentation needed to rebuild them. Covers destructive malware and ransomware, hardware failure, accidental change and site loss. It does not replace site disaster-recovery, safety or incident-response plans.
- **Standard or source edition:** NIST SP 800-82 Rev. 3 (2023); CISA Cross-Sector Cybersecurity Performance Goals 2.0, goal 3.O on backups and restoration; CISA joint OT mitigations (2025); NIST SP 1800-11 on recovering from ransomware and other destructive events (2020); ISA/IEC 62443 FR7 resource-availability concepts (parts 3-3 and 4-2). Guidance is paraphrased.
- **Last reviewed:** 2026-12-23
- **Confidence:** high
- **Reviewer:** Kremer ICS Academy

## Summary

In OT, a backup is not a folder of files; it is the proven ability to return a physical process to a known, safe and correct state. That requires more than controller logic: configurations, firmware and software versions, licences, network settings, engineering tools, drawings and the change record that explains what was running and why. Copies must survive the event that destroys production — including an attacker who deliberately deletes reachable backups — so at least one copy is offline or immutable and stored separately. Above all, restore must be rehearsed (שחזור מתורגל): an untested backup is an assumption, and the first real restore should not happen during an incident, at night, under production pressure.

## Key concepts

### What a complete OT backup set contains

CISA's performance goals state that stored information for OT assets includes, at a minimum, device configurations, roles, engineering drawings and tools, together with an inventory of maintained backups including installation media, licence keys, configuration information and retention periods. Translated to a control system, plan for:

| Item | Why it is needed on restore |
| --- | --- |
| Controller project / logic, including comments and symbols where the tool supports them | Rebuilds process behaviour; an upload from a running controller may not recover comments, names or the approved source |
| Hardware configuration, I/O mapping and firmware revisions | Logic restored onto different hardware or firmware may not run, or may run differently |
| HMI / SCADA application, graphics, alarm configuration and historian configuration | Operators need a truthful view and alarm system, not only a running controller |
| Engineering workstation image and tool versions, installers and description files | The project must open in an available, compatible tool version during recovery |
| Network device, firewall and security-device configurations | Restores segmentation and conduits, not only machines |
| Accounts, roles and access configuration (without storing plaintext secrets in the backup set) | Restores least-privilege access instead of emergency shared accounts |
| Drawings, cause-and-effect and loop documentation, setpoint and tuning records | Lets engineers verify the restored system against design intent |
| Change record: what changed, when, by whom, under which approval | Decides which backup version is the approved, last known good state |

### Copies that survive the incident

- **Separation:** backups are stored separately from source systems, so one failure or compromise does not take both.
- **Offline copy** (עותק מנותק): disconnected from the network — for example rotated removable media or an air-gapped repository — so network-borne malware cannot reach it.
- **Immutable copy** (עותק בלתי ניתן לשינוי): storage that prevents alteration or deletion for a defined retention period, even by an administrator account. Immutability protects integrity; it complements, and does not fully replace, an offline or offsite copy.
- **Offsite copy** (עותק מחוץ לאתר): far enough away that fire, flood or site loss cannot destroy production and backup together.
- **Encryption and access control:** backups contain the plant's logic and configuration. Protect them with restricted, named access and encryption appropriate to the storage, and manage keys so recovery is possible when normal identity services are down.
- A hardened 3-2-1 pattern — multiple copies, on different media or storage types, with at least one isolated copy — is a useful starting point, adapted to OT constraints such as manual capture from legacy devices.

### Capture on change, not only on schedule

- Back up **before and after every approved change**, including online changes, and on a periodic schedule that detects drift between the stored project and what is actually running.
- Integrate backup into management of change (MOC, ניהול שינויים): a change is not closed until the new known-good backup and its record exist.
- CISA's goals call for backups of systems necessary for operations on a regular schedule, secure offsite and offline storage, and testing of backups and recovery no less than once per year. Treat yearly as a floor, not a target: a system that changes monthly needs capture per change and more frequent restore tests.

### Integrity and the last known good state

- Record a cryptographic hash or equivalent integrity check (בדיקת שלמות) at capture time and verify it before restore, so silent corruption or tampering is detected.
- Where the engineering tool supports it, compare the stored project semantically with the running logic; a hash proves the file did not change, a compare proves it matches the process.
- After a destructive or ransomware event, the newest backup is not automatically the right one. Establish the earliest credible time of compromise from logs and evidence, choose a restore point before it, and check restoration assets for indicators of compromise and corruption before use, as CISA goal 3.O directs. Restoring an attacker's persistence along with the logic re-creates the incident.

### RTO and RPO in operational terms

- **Recovery time objective (RTO, יעד זמן התאוששות):** how long the process can tolerate loss of this system or function. In OT it is set by safety, environmental, quality and production consequences — and by how long manual operation (הפעלה ידנית) can be sustained safely — not by IT convenience.
- **Recovery point objective (RPO, יעד נקודת התאוששות):** how much change or data loss is tolerable — for logic, how many approved changes may need re-creation; for historian data, how much history may be missing.
- State both per system or zone, then design capture frequency, copy location and restore staffing to meet them. A four-hour RTO with the only offline copy in a locked room whose key holder is unreachable is not a plan.

### Restoration order and dependencies

Recovery is sequenced (סדר שחזור), because systems depend on each other. A typical order, adapted per site, is:

1. Safety and protective functions verified first, under the site's safety procedures; never let schedule pressure bypass them.
2. Core infrastructure: power, network segmentation and firewall configurations, time synchronisation, and identity services needed for controlled access.
3. Engineering workstation with correct tool versions, so controllers can be loaded and verified.
4. Controllers and I/O, restored and compared against the approved project, with outputs in a safe state until the process is ready.
5. HMI / SCADA and alarm systems, so operators regain a truthful view before the process restarts.
6. Historian and enterprise interfaces last; production should not wait for reporting, and reconnecting enterprise paths early can re-expose a recovering system.

Document dependencies explicitly: which licence server, domain controller, file share or vendor tool each restore step silently assumes.

### Evidence and rehearsal

- **Restore tests** (תרגול שחזור) on spare or representative hardware prove the backup opens, loads, runs and matches. Test a representative sample regularly and the full chain periodically; record duration against RTO.
- Keep **evidence** (ראיות): backup inventory, capture logs, hash verification, restore-test records with date, tester, scope and result, and lessons learned. Evidence is what turns "we have backups" into an auditable claim.
- Exercise the human side: who declares recovery, who may approve restoring an older logic version, who operates manually meanwhile, and how vendors are engaged. CISA's OT mitigations emphasise practising manual operation and routinely testing backups, standby systems and disaster-recovery plans together.

## Practical guidance

1. **Build the backup inventory** from the asset inventory: every system necessary for operations, its backup method, frequency, retention, storage locations, owner and last successful restore test.
2. **Define the complete backup set per asset type** using the table above; a logic file without firmware, tool version and change record is incomplete.
3. **Automate where safe, formalise where manual.** Legacy devices may only support manual capture; give that capture a procedure, a schedule, a named owner and a completion check.
4. **Apply separation:** local copy for speed, isolated or immutable copy for destructive events, offsite copy for site loss. Restrict and log access to backup storage; backup administrators should not be the same unrestricted accounts used everywhere else.
5. **Tie capture to MOC** and verify drift periodically by comparing stored projects with running systems.
6. **Rehearse restore** at least yearly per CISA's floor, more often for critical or fast-changing systems, and after major changes. Time the exercise and fix what made it slow.
7. **Write the recovery runbook** (נוהל התאוששות): restoration order, dependencies, safe-state checks, decision points for choosing a restore point, manual-operation arrangements, vendor contacts and communication duties.
8. **Protect the recovery path itself:** recovery media, spare hardware, licence keys and credentials needed during an incident must be reachable when normal networks and identity services are unavailable, without being reachable by an attacker.

Pre-incident checklist:

- [ ] Backup inventory current, with owner and retention per system
- [ ] Complete set defined: logic, configuration, firmware, tools, licences, drawings, change record
- [ ] At least one offline or immutable copy, stored separately and offsite
- [ ] Capture before and after change, integrated into MOC
- [ ] Hash or integrity verification recorded at capture
- [ ] Restore tested on representative hardware within the last year; duration measured against RTO
- [ ] Restoration order and dependencies documented, including identity and licence services
- [ ] Manual operation practised for the period recovery is expected to take
- [ ] Procedure exists to select a pre-compromise restore point and check it before use

## Common mistakes

- **Backup job reported success, restore never tested.** Media, permissions, tool versions and missing licences fail only when exercised.
- **Only copy on a network share reachable from OT and IT.** Ransomware and destructive malware delete or encrypt reachable backups first.
- **Logic backed up, everything else forgotten.** No firmware record, no engineering tool installer, no HMI application, no firewall configuration — the process cannot actually be rebuilt.
- **Backup older than the last approved change,** because capture was scheduled quarterly while changes were weekly. Recovery silently reverts approved safety or quality fixes.
- **Restoring the newest backup after an intrusion** without establishing when compromise began, reintroducing the attacker's access or altered logic.
- **Historian restored before control and alarms,** or enterprise connectivity reconnected before the OT zone is verified clean and segmented.
- **RTO copied from an IT template** with no relation to manual-operation endurance, staffing at night, or spare-part availability.
- **Backups treated as confidential-free.** Unprotected logic, drawings and configurations are a roadmap of the plant; protect and log access accordingly.

## Limits and open questions

- Backup capability varies widely by device: some assets support only offline or manual capture, some produce incomplete backups, and some offer none. Record these limits per asset and compensate with spares, documented configuration and procedural recovery.
- Safety-instrumented and other safety-related systems have additional proof-test, validation and management-of-change requirements. Restore of such systems must follow the site's functional-safety procedures; this entry does not define them.
- Retention must balance recovery needs against legal, regulatory and investigation duties; longer retention also means older logic versions must be clearly marked so they are not restored by mistake.
- Cloud backup of OT logic and configuration raises data-location, provider-access and recovery-bandwidth questions that need explicit site decisions.

## Sources

- Cybersecurity and Infrastructure Security Agency (CISA), *Cybersecurity Performance Goals 2.0 (CPG 2.0)*, goal 3.O Maintain System Backups & Restoration Ability, accessed 2026-12-23, https://www.cisa.gov/cybersecurity-performance-goals-2-0-cpg-2-0
- CISA, Federal Bureau of Investigation (FBI), Environmental Protection Agency (EPA) and Department of Energy (DOE), *Primary Mitigations to Reduce Cyber Threats to Operational Technology*, 2025, https://www.cisa.gov/resources-tools/resources/primary-mitigations-reduce-cyber-threats-operational-technology
- National Institute of Standards and Technology (NIST), *SP 800-82 Rev. 3, Guide to Operational Technology (OT) Security*, September 2023, https://csrc.nist.gov/pubs/sp/800/82/r3/final
- NIST National Cybersecurity Center of Excellence (NCCoE), *SP 1800-11, Data Integrity: Recovering from Ransomware and Other Destructive Events*, 2020, https://www.nccoe.nist.gov/publication/1800-11/VolB/
- International Society of Automation (ISA), *ISA/IEC 62443 Standards for Industrial Cybersecurity*, accessed 2026-12-23, https://www.isa.org/standards/isa-62443-series-of-standards
