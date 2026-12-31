---
name: review-control-network-architecture
description: Review a control network architecture for topology, redundancy, recovery time against process grace time, separation of supervisory and control traffic, single points of failure and proof testing. Use when designing, auditing or troubleshooting the structure of a plant control network, before or after a failure. Produces findings with failure behaviour and proving tests, not a live-network change procedure.
---

# Review a control network architecture

- **Area:** skills
- **Scope:** Review a control network architecture for topology, redundancy, recovery time against process grace time, separation of supervisory and control traffic, single points of failure and proof testing.
- **Last reviewed:** 2026-12-31
- **Reviewer:** Kremer ICS Academy
- **Confidence:** high as professional guidance and method; site facts, product capabilities and standard editions must be verified against primary sources at use time

## Purpose

Judge whether a plant control network fails the way the process can tolerate. The review maps topology, redundancy and traffic separation against the grace time of each traffic class, finds single points and common causes, and defines the tests that prove the design instead of trusting datasheets.

## When not to use this skill

- A live fault is in progress and devices are dropping now. Diagnose first with [`troubleshoot-industrial-communications`](../troubleshoot-industrial-communications/SKILL.md); review the architecture after the plant is stable.
- The request is to reconfigure switches, rings or redundancy on a running plant. This skill produces findings and test plans; changes follow site management of change with the responsible engineer.
- The question is only which protocol to use between two devices. Start from [`protocol-comparison.md`](../../industrial-communications/protocol-comparison.md).

## Inputs to request

Mandatory:

- Sanitized architecture description: segments, topology per segment (star, ring, dual path), redundancy protocol claimed, coupling points between segments, and which devices sit on each segment.
- Traffic classes and grace time: control, supervisory and engineering traffic; how long each class may be interrupted before the process trips, stops or alarms.
- Device behaviour on communication loss: I/O hold or fallback, watchdog and timeout settings, controller restart behaviour.
- Power and physical routing: switch power supplies, cable routes for redundant paths, cabinet locations.
- Test history: when failover was last tested, what was pulled, what recovery was measured, and how redundancy state changes are alarmed.

Desirable: switch models and configuration management practice, address plan, multicast and quality-of-service settings, time synchronization design, historian and engineering-station placement, package-system interfaces.

Anonymize: no site name, no real IP or MAC inventories, no firewall rules, no network diagram with identifiable detail. Work from a redrawn, generic structure.

## Workflow

1. **Classify traffic before judging topology.** Separate control, supervisory and engineering traffic and state the failure consequence of each, following [`supervisory-and-control-networks.md`](../../control-systems/supervisory-and-control-networks.md). Flag any device that does not belong on the control network, any flat segment where controllers and general-purpose computers are peers, and any conduit without an owner, protocol list and declared failure behaviour.
2. **Map what fails together.** For each segment, draw the failure domain: switch, power supply, cable route, configuration, coupling device. Use [`control-network-topologies-and-redundancy.md`](../../industrial-communications/control-network-topologies-and-redundancy.md) for star, ring and dual-path behaviour. A redundant path sharing power, tray or configuration error with its partner is one path drawn twice.
3. **Compare recovery time with grace time.** For each traffic class, compare the redundancy protocol's worst-case recovery with the process grace time, then check that device watchdogs, I/O hold behaviour and application timeouts are set longer than that recovery. Equipment tripping on a failure the network was designed to survive is a finding, not bad luck. Treat vendor recovery figures as claims until measured on the installed topology.
4. **Check controller and server redundancy as a system.** Where controllers, servers or operator stations are duplicated, review synchronization scope, transfer behaviour under load, and common causes, following [`controller-redundancy-and-high-availability.md`](../../control-systems/controller-redundancy-and-high-availability.md) and [`operator-stations-servers-and-time-synchronization.md`](../../hmi-scada/operator-stations-servers-and-time-synchronization.md). Include time synchronization: one disciplined plant clock, loss-of-sync alarming, and whether event order can be trusted after a failure.
5. **Hunt single points and silent degradation.** List every component whose single failure stops control, blinds operators or blocks engineering, and every redundancy state that can degrade silently: a ring running broken, a standby behind on synchronization, a second LAN down. Each needs an operator-visible alarm and a named owner for repair, or it is a finding.
6. **Define proof tests.** For each redundancy claim, specify the test that proves it: which cable, switch, controller or server is removed, under what plant state, what recovery is measured, what the process and operators should see, and the rollback if the test itself misbehaves. Tests belong in commissioning and after major changes, under site procedures.
7. **Report findings by consequence.** Order by what stops the process first, then what blinds operators, then what weakens maintainability. Separate requirement from good practice, and mark every unverified claim.

## Output format

```text
Architecture summary: <segments, topologies, traffic classes>
Grace time per traffic class: <stated values or gap>
Findings table: finding | evidence | failure consequence | severity | recommended action | proving test
Single points of failure: <component, what it stops, mitigation state>
Common-cause risks: <shared power, routing, configuration, firmware>
Separation assessment: <control vs supervisory vs engineering, conduits>
Redundancy proof-test plan: <test, plant state, measured quantity, pass criterion>
Unverified claims and missing inputs
Open questions and what a human engineer must verify
```

## Common failure modes this skill must catch

- Redundant paths in the same tray, on the same power supply, or carrying the same configuration error.
- Recovery time quoted from a datasheet for a smaller ring or different topology than installed.
- Watchdogs and I/O timeouts shorter than network recovery, so equipment trips during a designed-for failure.
- A broken ring or dead second path running for months because the state change alarms nowhere operators look.
- Historian backfill, office traffic or a misbehaving laptop sharing the control segment.
- Engineering laptop with email and web access plugged directly into the control network.
- Coupling points between rings or segments with no documented role or tested failover.
- Redundant controllers or servers never forced to transfer under load.
- Clocks drifting per device, so event order after an incident cannot be trusted.

## Worked example

Input: one production area, ring of managed switches carrying controller-to-I/O and supervisory traffic together, ring protocol claimed at 200 ms recovery, I/O watchdog at 100 ms, both ring directions in one cable tray, no failover test since commissioning, ring break alarm only in the switch log.

Expected output summary: grace time missing for control traffic and requested; watchdog shorter than claimed recovery flagged as the top finding because a single cable break trips I/O the ring was bought to survive; shared tray recorded as common cause; mixed traffic classes flagged with a separation recommendation; silent degradation finding for the unalarmed ring break; proof-test plan to pull one ring cable under controlled conditions and measure actual recovery and I/O behaviour before any setting is changed.

## Quality checks

- [ ] Traffic classes and grace times stated, or their absence reported as a gap
- [ ] Every redundancy claim matched to a proving test with a measured quantity
- [ ] Watchdog, hold and timeout settings compared with worst-case recovery
- [ ] Single points and common causes listed explicitly
- [ ] Separation of control, supervisory and engineering traffic assessed
- [ ] No live-network change instructed; changes routed to management of change
- [ ] Unverified vendor figures labelled as claims

## Safety boundaries and escalation

- This skill supports a qualified engineer; it does not replace site procedures, hazard analysis, vendor documentation or the responsible engineer's judgment.
- Never instruct pulling cables, forcing transfers or reconfiguring redundancy on a running plant outside an approved test plan and permit process.
- Findings that affect protective functions or safety systems escalate to the functional-safety process.

## References

- [`control-network-topologies-and-redundancy.md`](../../industrial-communications/control-network-topologies-and-redundancy.md): star, ring, PRP and HSR behaviour, recovery classes and grace time
- [`supervisory-and-control-networks.md`](../../control-systems/supervisory-and-control-networks.md): traffic classes, zones, conduits, historian and engineering-station placement
- [`controller-redundancy-and-high-availability.md`](../../control-systems/controller-redundancy-and-high-availability.md): hot standby, bumpless transfer, common-cause failure and proof testing
- [`operator-stations-servers-and-time-synchronization.md`](../../hmi-scada/operator-stations-servers-and-time-synchronization.md): server redundancy, thin clients and one plant clock
- [`physical-layer-and-network-design.md`](../../industrial-communications/physical-layer-and-network-design.md): media, addressing and physical design discipline
- [`iec-62443.md`](../../standards/iec-62443.md): zones and conduits as segmentation boundaries
- [`troubleshoot-industrial-communications/SKILL.md`](../troubleshoot-industrial-communications/SKILL.md): layered diagnosis when a fault is live
