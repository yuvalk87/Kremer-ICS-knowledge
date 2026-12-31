# Control Network Topologies and Redundancy: Rings, Dual Paths and Recovery Time

- **Area:** industrial communications
- **Scope:** Star, ring and dual-path control network topologies, redundancy protocols under IEC 62439 and IEEE spanning tree, failure behaviour, and matching recovery time to what the process can tolerate.
- **Standard or source edition:** IEC 62439 high availability automation networks, including part 2 (MRP) and part 3 (PRP and HSR); IEEE 802.1Q rapid spanning tree.
- **Last reviewed:** 2026-12-31
- **Confidence:** high
- **Reviewer:** Kremer ICS Academy

## Summary

A control network topology is a decision about what fails together. A star concentrates risk in its switch, a ring survives one break by healing around it, and duplicated paths under PRP or HSR lose no frames at all when one path fails. The engineering quantity is recovery time: the interval after a fault during which frames are lost or delayed. Choose the protocol whose worst-case recovery time is comfortably inside the grace time of the application, then test the failure you designed for, because an untested redundant network is a hope, not a design.

## Key concepts

### Star: simple, and honest about its single point

In a star, every device connects to a central managed switch. Fault isolation is easy, a broken cable affects one device, and bandwidth is predictable. The switch itself, its power supply and its configuration are single points of failure for everything behind it. Stars are correct engineering for non-critical areas, for small cells, and wherever a switch failure consequence is acceptable and a configured spare is on the shelf. Dual-homing critical devices to two switches turns the star into a redundant design only if the end device, its drivers and the protocol above it actually fail over cleanly.

### Ring with recovery: MRP and spanning tree

A ring connects switches or devices in a loop and deliberately blocks one point so frames do not circulate forever. When a cable or switch fails, the block opens and traffic takes the long way around. The Media Redundancy Protocol, MRP, defined in IEC 62439-2, is the standardized ring protocol for industrial Ethernet and the usual choice in PROFINET networks. One device is ring manager, the rest are clients; the manager sends test frames around the ring and unblocks its second port when they stop returning. IEC 62439-2 defines worst-case recovery classes of 500, 200 and 30 ms for rings of up to 50 devices, and 10 ms for rings of up to 14 devices; the 200 ms class is commonly encountered, but support varies, so check what the installed switches actually implement.

Rapid spanning tree, RSTP under IEEE 802.1Q, solves the same loop problem generically and works in any topology, including dual-homed stars and meshes. Its recovery is typically sub-second for a direct link failure and can stretch to several seconds when failure is detected only through missed hello messages. That is fine for supervisory traffic and historian collection, and usually too slow and too variable for tightly coupled controller-to-controller or motion traffic. Spanning tree also punishes improvisation: one unmanaged switch or one undocumented patch cable can reshape the tree for the whole segment.

### Zero recovery time: PRP and HSR

IEC 62439-3 defines two protocols that avoid recovery altogether by sending every frame twice. The Parallel Redundancy Protocol, PRP, connects each node to two completely independent LANs; the sender transmits on both, the receiver keeps the first copy and discards the duplicate. The High-availability Seamless Redundancy protocol, HSR, places dual-port nodes in a ring and sends each frame in both directions, with the same duplicate-discard rule. A single network failure loses no frames and costs no recovery time.

The price is real. PRP doubles switches, cabling and configuration, and both LANs must be genuinely independent, including power and cable routes, or the redundancy is fictional. HSR needs every ring node to support it, every node forwards traffic for its neighbours, and ring size and usable bandwidth are constrained because each frame is sent in both directions around the ring. These protocols earn their cost where interruption is not tolerable: protection messaging in substations, tightly synchronized drives, and control links whose loss trips the process faster than any ring can heal. Frame replication and elimination in time-sensitive networking, IEEE 802.1CB, applies the same duplicate-and-discard idea in TSN networks.

### Grace time decides, not habit

IEC 62439 compares recovery time with the application's grace time: the longest communication interruption the process tolerates before it trips, stops or alarms. Work backwards from the process. A supervisory screen freezing for two seconds is an annoyance. A controller losing its remote I/O for 200 ms may hold last outputs and recover, or may fault the rack, depending on configuration. A protection relay or a coordinated drive may tolerate nothing. Specify the grace time per traffic class first, then select topology and protocol, then verify that device watchdogs, I/O hold behaviour and application timeouts are set longer than the network's worst-case recovery, or the equipment will trip on a failure the network was designed to survive.

### Redundancy that fails together

Most redundant networks that fail in practice fail from common cause, not from two independent breaks. Both paths in the same cable tray, cut by the same excavator. Both switches on the same power supply. Both configurations carrying the same error, pushed by the same engineer on the same afternoon. A ring that was never tested, so the first real break reveals a misconfigured manager. Redundancy also hides faults: a ring running with one break is a line with no protection left, and it will stay that way for months unless the break alarms loudly and someone owns the repair.

Design rules follow directly. Separate paths physically where the consequence justifies it. Feed redundant switches from independent supplies. Alarm every redundancy state change to the operator, not only to a switch log nobody reads. Test by pulling cables during commissioning and after major changes, and record the measured recovery, not the datasheet value.

### Coupled rings and areas

Large plants use several rings or redundant segments joined at defined coupling points, often with redundancy boxes that connect single-attached devices or whole segments to a PRP or HSR backbone. Coupling points are where topologies, protocols and failure domains meet, and they deserve the same engineering as controllers: documented roles, tested failover, and a clear answer to what happens when the coupling device itself fails. Keep each ring or segment small enough to understand, to load-test and to troubleshoot at 3 a.m.

## Practical guidance

1. Write the grace time for each traffic class before choosing hardware: supervisory, controller-to-I/O, controller-to-controller, protection and motion.
2. Use stars with configured spares where a switch failure is tolerable; use MRP rings where a bounded 200 ms class recovery is inside the grace time; reserve PRP and HSR for zero-loss requirements.
3. Check the recovery profile the installed switches actually support. Many support only the 200 or 500 ms MRP classes.
4. Set I/O watchdogs and application timeouts longer than worst-case network recovery, and prove it by test.
5. Separate redundant paths physically and electrically, alarm degraded redundancy to operations, and repair the first break as an urgent defect.
6. Document ring manager roles, coupling points and spanning-tree roots on the network drawing; undocumented redundancy cannot be maintained.

## Common mistakes

- Specifying a redundant ring, then setting I/O timeouts shorter than the ring recovery time, so the process trips on every cable break anyway.
- Running both redundant paths in one tray, one conduit or one switch power supply.
- Leaving a broken ring unrepaired because production continued, until the second break stops the plant.
- Mixing unmanaged switches or undocumented patch cables into a spanning-tree segment.
- Buying PRP or HSR for traffic that tolerates seconds, while the truly critical link remains a single cable.
- Never testing failover after commissioning, configuration changes or switch replacement.

## Limits and open questions

- Proprietary ring protocols exist alongside the IEC 62439 family; interoperability claims must be verified per device and firmware.
- Time-sensitive networking profiles for industrial automation are still being adopted; treat TSN redundancy designs as project-specific engineering, not commodity practice.
- Wireless links do not inherit wired redundancy behaviour; their failure modes need separate analysis.

## Sources

- International Electrotechnical Commission (IEC), IEC 62439 series, High availability automation networks, including part 2 (MRP) and part 3 (PRP and HSR). https://webstore.iec.ch/en/publication/59888
- Analog Devices, HSR and PRP frequently asked questions, duplicate-and-discard behaviour and MRP recovery profiles. https://ez.analog.com/industrial-ethernet/embedded-ethernet-switches/a/documents/DO35164/adin3310-adin6310-hsr-and-prp-and-ptp-frequently-asked-questions
- Institute of Electrical and Electronics Engineers (IEEE), 802.1Q bridging and rapid spanning tree. https://standards.ieee.org/ieee/802.1Q/6844/
