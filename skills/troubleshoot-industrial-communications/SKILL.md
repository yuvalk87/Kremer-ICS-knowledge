---
name: troubleshoot-industrial-communications
description: Diagnose industrial communication faults layer by layer - physical medium, parameters, protocol, application - and produce a ranked-cause report with safe next tests. Use when devices drop offline, data freezes, error counters climb, or a serial or Ethernet link is intermittent. Do not use to access, scan or test a live plant network without site authorization.
---

# Troubleshoot industrial communications

- **Area:** skills
- **Scope:** Diagnose industrial communication faults layer by layer - physical medium, parameters, protocol, application - and produce a ranked-cause report with safe next tests.
- **Last reviewed:** 2026-12-23
- **Reviewer:** Kremer ICS Academy
- **Confidence:** high as professional guidance and method; site facts, product capabilities and standard editions must be verified against primary sources at use time

## Purpose

Find which layer is failing before anyone changes settings. Industrial communication faults are usually physical or configuration faults wearing a protocol costume: termination, polarity, cable damage, mismatched parameters, duplicate addresses, a failing switch port. This skill produces a layered diagnosis that ranks causes by evidence and proposes the smallest safe test that separates them, instead of random parameter changes that destroy the evidence.

## When not to use this skill

- The request is to scan, probe or test a live plant network. That requires site authorization and procedures; this skill works from drawings, configurations, counters and observations.
- The link carries a safety function and its failure state is unclear. Escalate to the responsible engineer and functional-safety review first.
- The process is in an unsafe state because of the communication loss. Operations stabilizes first; diagnosis follows.

## Inputs to request

Mandatory. If any is missing, stop and ask; do not diagnose without it.

- Symptom in plain language: which devices, since when, constant or intermittent, correlated with what (starts, stops, weather, shift, a specific machine).
- Network sketch, anonymized: medium (RS-232, RS-485, Ethernet copper or fibre), topology, segment ends, switches, gateways, repeaters, approximate lengths and data rate.
- Protocol and parameters as configured: addresses or device names, baud rate, parity, stop bits, IP/subnet/gateway where relevant, read back from devices if possible, not only from the project file.
- What changed: new device, replaced spare, rate change, cabinet work, firmware, a cable moved.
- Available diagnostics: error counters, link LEDs, switch port statistics, protocol diagnostic buffers, historian data-quality flags.

Desirable: as-built drawing, cable type and route, termination locations and measurements, shield bonding method, baseline counters from when the network was healthy, spare-device configuration records.

Anonymize first: generic device names, no site name, no real addresses or asset identifiers in an external AI tool.

## Workflow

1. **Classify the symptom.** One device, one segment, everything behind one switch or gateway, or everything. The shape of the outage points at the layer: a single device suggests its cable, address or configuration; a whole segment suggests termination, power, a repeater or a switch; intermittent faults correlated with machine starts suggest noise, grounding or marginal signal levels.
2. **Physical layer first.** Cable type and route, connector assembly, damaged or waterlogged sections, shield bonding, separation from power cables. On RS-485: terminators at the two physical ends of the segment (exactly two in the usual topology), powered if active, stubs within profile limits, polarity verified per vendor manual, biasing at one point only unless fail-safe receivers make external bias unnecessary, loading within budget. On conventional four-pair Ethernet copper: channel within 100 m (single-pair and other profiles have their own limits — check the profile, do not apply 100 m universally), correct pairs, link speed and duplex as expected. On fibre: type, wavelength and connector match, optical budget, dirty or damaged end faces. On RS-232: straight versus null-modem wiring, flow-control agreement, length and ground-potential differences.
3. **Parameters second.** Read back and compare every participant: address or name uniqueness, baud rate, parity, stop bits, data format, IP address, subnet mask, gateway, device profile and description-file version. A replaced spare with factory defaults is a parameter fault until proven otherwise.
4. **Protocol layer third.** Master/client configuration, polling list and timeouts, register or data-map correctness including scaling and word order, cyclic versus acyclic load, multicast behaviour and switch configuration (IGMP, VLANs, redundancy state), gateway mapping and its failure behaviour. Check whether engineering traffic or a misbehaving client can starve control traffic.
5. **Application layer last.** Data quality flags, stale-value handling, HMI and historian interpretation, alarm rationalisation on communication diagnostics. Confirm the process symptom is really communication, not a frozen sensor or a stopped device reporting honestly.
6. **Use counters as evidence.** Compare error counters, retries, timeouts and link-quality values against the healthy baseline. Rising errors on one port or segment localize the fault; clean counters with wrong data point at mapping or application, not the cable.
7. **Rank causes.** For each candidate give evidence, what would disprove it, and the smallest safe test: for example measure termination resistance with power off per site procedure, swap one patch lead, move one device to a known-good port, read back one device's parameters, compare counters before and after a single change. One change at a time, recorded.
8. **Decide and document.** Fix the highest-ranked cause, re-measure counters, and update the as-built drawing and parameter record. A fault fixed without documentation will be re-diagnosed from zero next time.

## Output format

```text
Communication fault report: <link or segment, anonymized>
Symptom shape: <one device / segment / behind gateway / all; constant or intermittent; correlations>
Layer assessment:
  Physical: <evidence, verdict>
  Parameters: <evidence, verdict>
  Protocol: <evidence, verdict>
  Application: <evidence, verdict>
Ranked causes:
  1. <cause> - evidence: ... - disproved by: ... - test: ...
Ruled out: <causes checked and why they do not fit>
Recommended next step: <one action, owner, precondition, rollback>
Do not do yet: <for example raise baud rate, replace switch, change several parameters>
Missing data: <gaps that limit confidence>
Confidence: high / medium / low, and why
```

## Common failure modes this skill must catch

- RS-485 terminators missing, duplicated, mid-segment, or unpowered when the end device is switched off.
- Reversed A/B polarity between vendors whose labels mean opposite things.
- Star wiring or long stubs on a shared serial pair, working at low rate and failing after a rate increase.
- Conventional four-pair Ethernet copper channel over 100 m, or a damaged pair that links at low speed and drops under load.
- Duplicate IP address or device name after fitting a spare with factory defaults.
- Unmanaged switch with no counters, hiding which port is generating errors.
- Gateway holding last values silently, so operators trust stale data.
- Shield bonded with long pigtails or to a painted surface, providing no noise protection.
- Several parameters changed at once during fault-finding, masking the real cause.
- Blaming the protocol while error counters show a physical layer in distress.

## Worked example

Input: eight Modbus RTU meters on one RS-485 segment, intermittent timeouts on the last three devices, worse when a large drive runs, fault began after a ninth meter was added at the far end.

Expected output summary: symptom shape points at the far end of the segment plus noise correlation; ranked cause 1 termination now in the wrong place, because the segment end moved when the ninth meter was added and the terminator likely stayed at the old end; cause 2 marginal signal from added loading and stub length; cause 3 shield bonding disturbed during the addition. Tests: verify terminator locations against the new physical ends, measure with power off per procedure, compare timeout counters before and after one change. Do not raise baud rate or replace the master.

## Quality checks

- [ ] Symptom shape classified before causes proposed
- [ ] Physical layer assessed before protocol settings
- [ ] Parameters compared from read-back values, not assumed
- [ ] Every ranked cause has evidence and a disproving observation
- [ ] Tests are single-change, reversible and need site authorization where they touch the plant
- [ ] Missing mandatory inputs stopped the diagnosis instead of being invented

## Safety boundaries and escalation

- Never instruct disconnecting, re-terminating or reconfiguring a live control network without site authorization and an operations-approved plan. Propose tests; the site decides.
- Communication loss can hide process state. If operators cannot see or control the process reliably, escalate immediately and treat data as untrusted until quality is proven.
- No network scanning, probing or credential use is part of this skill.
- Escalate to the responsible engineer when the link supports safety functions, when containment would blind operators, or when evidence cannot separate causes with available data.
- No confidential plant data, real addresses or network diagrams in inputs or output.

## References

- [`physical-layer-and-network-design.md`](../../industrial-communications/physical-layer-and-network-design.md): media, topology, termination, addressing and migration principles
- [`protocol-comparison.md`](../../industrial-communications/protocol-comparison.md): protocol roles, diagnostics and security posture
- [`modbus-rtu-and-tcp.md`](../../industrial-communications/modbus-rtu-and-tcp.md): addressing offsets, word order, polling timing, exception versus silence
- [`iec-62443.md`](../../standards/iec-62443.md): zones and conduits for segmentation decisions
- Modbus Organization, *MODBUS over Serial Line Specification and Implementation Guide*, V1.02. https://www.modbus.org/file/secure/modbusoverserial.pdf
- PROFIBUS & PROFINET International (PI), "PI Technology PROFIBUS". https://www.profibus.com/technologies/profibus
- [`control-network-topologies-and-redundancy.md`](../../industrial-communications/control-network-topologies-and-redundancy.md): ring and dual-path recovery behaviour when a redundant network degrades silently
- [`review-control-network-architecture/SKILL.md`](../review-control-network-architecture/SKILL.md): architecture review after the live fault is stable
