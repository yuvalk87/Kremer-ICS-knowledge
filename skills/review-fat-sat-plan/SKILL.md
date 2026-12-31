---
name: review-fat-sat-plan
description: Review a factory or site acceptance test plan for a control system, checking coverage of functions, interlocks, alarms, failure modes and punch-list discipline. Use before FAT, before SAT, or when a vendor test procedure looks thin. Do not use to sign off acceptance; sign-off belongs to the responsible engineer.
---

# Review a FAT/SAT plan

- **Area:** skills
- **Scope:** Review a factory or site acceptance test plan for a control system, checking coverage of functions, interlocks, alarms, failure modes and punch-list discipline. Use before FAT, before SAT, or when a vendor test procedure looks thin.
- **Last reviewed:** 2026-12-23
- **Reviewer:** Kremer ICS Academy
- **Confidence:** high as professional guidance and method; site facts, product capabilities and standard editions must be verified against primary sources at use time

## Purpose

Find what the test plan will fail to catch while fixing it is still cheap. A FAT that only demonstrates normal operation proves the system works on a good day. This skill checks coverage against the functional specification, forces failure-mode testing, and sets punch-list rules before the test starts.

## When not to use this skill

- The request is to approve or sign acceptance. This skill reviews the plan; acceptance is a human, contractual decision.
- No functional specification, cause-and-effect or I/O list exists to test against. Stop and ask; without a reference, coverage cannot be judged.
- Safety instrumented function proof testing is in scope. That follows the functional-safety lifecycle; escalate.

## Inputs to request

Mandatory:

- The test plan or procedure: test cases, sequence, expected results, pass/fail criteria.
- The reference documents: functional specification or control narrative, cause-and-effect chart, I/O list, alarm list.
- Test environment: simulation or real I/O, which parts are simulated, and what SAT will retest on site.

Desirable: network architecture, redundancy design, backup/restore procedure, cybersecurity requirements, previous punch lists from similar projects.

Anonymize project and site names; generic tags are enough.

## Workflow

1. **Traceability check.** Map every function, interlock, sequence and alarm in the reference documents to at least one test case. Unmapped items are findings. Test cases that map to no requirement are questioned, not automatically deleted.
2. **Normal-operation coverage.** Modes (auto/manual/cascade), setpoint changes, sequence steps and transitions, recipe or batch phases if applicable, HMI navigation and data display, historian recording.
3. **Abnormal and failure coverage.** Sensor failure and bad quality, communication loss between controllers and HMI, controller restart and power cycle, redundancy switchover, output saturation and windup behavior, alarm flood behavior. A plan with no failure tests is not ready.
4. **Interlock and permissive proof.** Every cause-and-effect row tested in both directions: trip occurs when it must, and does not occur when it must not. Bypass management during testing defined, with a bypass log.
5. **Alarm verification.** Setpoints, priorities, deadbands and delays as configured, alarm presentation on HMI, shelving behavior if used. Spot-check against the rationalized alarm database, not the vendor default.
6. **Data and recovery.** Backup taken and restore demonstrated, time synchronization, user accounts and access levels tested, audit trail where required.
7. **Punch-list discipline.** Define categories before testing: A (must fix before shipment/startup), B (fix before final acceptance), C (minor, agreed date). Define who can downgrade a category and how retests are recorded. No category discipline means every defect becomes a negotiation.
8. **FAT/SAT split.** Decide what FAT proves with simulation and what must be retested at SAT with real field devices: loop checks, final element direction, real interlock wiring. Anything simulated at FAT and not retested at SAT is an accepted risk and must be listed as one.

## Output format

```text
FAT/SAT plan review: <system, FAT or SAT>
Verdict: ready / ready after fixes / not ready
Coverage matrix summary: <functions mapped, unmapped items>
Findings:
  [critical] <gap> - risk: ... - required test or fix: ...
  [major] ...
  [minor] ...
Failure-mode tests present/missing: <list>
Punch-list rules assessment: <categories, downgrade authority, retest recording>
FAT/SAT split risks: <simulated now, must retest on site>
Missing inputs
```

## Common failure modes this skill must catch

- Test cases written as "verify correct operation" with no expected result or pass criterion.
- Interlocks tested only in the trip direction, never for spurious-trip behavior.
- Simulation so complete that field wiring, signal direction and final elements are never proven until startup.
- Redundancy claimed but switchover never tested under load.
- Backup procedure documented but restore never demonstrated.
- Punch items closed verbally with no retest evidence.

## Worked example

Input: vendor FAT procedure, 60 test cases, all normal operation, simulation only, no cause-and-effect traceability, punch list mentioned without categories.

Expected output summary: verdict not ready; critical: 14 interlocks from the cause-and-effect chart have no test case; critical: no failure-mode tests (sensor fail, comm loss, restart); major: expected results missing on most cases; major: no punch categories or downgrade authority; required additions listed as concrete test cases; SAT retest list defined for everything simulation cannot prove.

## Quality checks

- [ ] Coverage judged against reference documents, not the vendor's claims
- [ ] Failure modes and interlock both-direction tests explicitly checked
- [ ] Every finding names the missing test or fix
- [ ] Punch-list discipline assessed before testing starts
- [ ] Simulated items have an explicit SAT retest or accepted-risk entry

## Safety boundaries and escalation

- Testing interlocks and protective functions follows site procedures and permits at SAT; this skill plans tests, it does not authorize defeating protection.
- Bypasses applied during testing are logged, time-limited and removed under supervision.
- Acceptance sign-off, category downgrades on safety-related items, and startup decisions belong to the responsible engineer.

## References

- [`fat-sat-checklist.md`](../../templates/fat-sat-checklist.md): FAT and SAT checklists with punch-list categories
- [`alarm-management.md`](../../hmi-scada/alarm-management.md): verifying alarm configuration against the rationalized database
- [`backup-restore-recovery.md`](../../ot-cybersecurity/backup-restore-recovery.md): proving restore, not just backup
- [`management-of-change-and-bypasses.md`](../../control-systems/management-of-change-and-bypasses.md): bypass discipline during testing
- [`controller-redundancy-and-high-availability.md`](../../control-systems/controller-redundancy-and-high-availability.md): proving bumpless transfer under load, not only on an idle bench
- [`control-network-topologies-and-redundancy.md`](../../industrial-communications/control-network-topologies-and-redundancy.md): measuring network recovery against process grace time during acceptance
