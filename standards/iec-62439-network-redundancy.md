# IEC 62439 Network Redundancy: RSTP, MRP, PRP and HSR as Standards

- **Area:** standards
- **Scope:** The standards layer of industrial Ethernet redundancy: which document defines which protocol, what recovery behaviour each standard actually guarantees, and how to specify redundancy so a claim can be tested. Topology design, failure behaviour in the plant and grace-time engineering are covered in [`../industrial-communications/control-network-topologies-and-redundancy.md`](../industrial-communications/control-network-topologies-and-redundancy.md); this entry sharpens the standards and specification side and does not repeat that design guidance.
- **Standard or source edition:** IEC 62439 series, *High availability automation networks* — part 1 (general concepts and calculation methods), part 2 (MRP), part 3 (PRP and HSR), with further parts for other redundancy methods. IEEE 802.1Q rapid spanning tree (RSTP). ODVA Device Level Ring (DLR) for EtherNet/IP. There is no free official IEC text: IEC 62439 is a purchased standard, and this entry paraphrases concepts only.
- **Last reviewed:** 2026-12-31
- **Confidence:** high for protocol roles, recovery classes and specification practice; medium for edition years and part status, which must be verified in the current IEC catalogue before contractual use.
- **Reviewer:** Kremer ICS Academy

## Summary

IEC 62439 exists because industrial Ethernet needed redundancy with a calculable worst case, not a typical case. The series standardises a family of methods that trade topology freedom against recovery time: spanning tree for general topologies, MRP for rings with bounded recovery classes, and PRP and HSR for zero recovery time through frame duplication. The engineering decision is a comparison of two numbers — the application's grace time, the longest communication interruption the process tolerates, and the protocol's worst-case recovery time under the standard's assumptions. Specifying "redundant network" without naming the protocol, the recovery class, the topology limits and the test that proves it is how plants end up with redundancy that exists on the drawing and nowhere else.

## Key concepts

### The family at a glance

| Method | Defined by | Topology | Worst-case recovery | Defining idea |
| --- | --- | --- | --- | --- |
| RSTP | IEEE 802.1Q | Any, including mesh | Not bounded by the standard in general topologies; about a second or more is possible | One active tree; blocked paths open after failure detection and reconfiguration |
| MRP | IEC 62439-2 | Ring, up to 50 devices | Parameter classes: 500, 200, 30 or 10 ms | Ring manager blocks one port, sends test frames, unblocks on failure |
| PRP | IEC 62439-3 | Two independent LANs, any topology each | Zero: no switchover | Every frame sent on both LANs; receiver keeps first copy, discards duplicate |
| HSR | IEC 62439-3 | Ring or coupled rings of dual-port nodes | Zero: no switchover | Every frame sent both ways around the ring; duplicate discard at each node |
| DLR | ODVA (EtherNet/IP) | Device-level ring | Fast ring recovery, vendor/device dependent | Supervisor-based ring for EtherNet/IP devices with embedded switch technology |

DLR is included because it is often confused with the IEC methods: it is an ODVA technology for EtherNet/IP device rings, not an IEC 62439 protocol. A specification that asks for "IEC 62439 redundancy" does not describe DLR, and a DLR ring does not become MRP because both are rings.

### RSTP: general, but not deterministic by itself

Rapid spanning tree builds one active tree and disables redundant paths. On failure it detects the change, recalculates and activates alternative paths. In a restricted ring with known switch timing, sub-second recovery may be achievable, and IEC 62439-1 gives calculation methods for such constrained cases; any numeric claim must be calculated and tested for the actual topology, not quoted as an RSTP property. In meshed topologies, recovery depends on failure location, implementation behaviour and BPDU loss, and can stretch beyond two seconds. The standard therefore does not give RSTP a single guaranteed number: determinism must be engineered per topology and proven by test. RSTP remains the right tool where topology freedom matters more than a bounded recovery — supervisory and historian traffic, dual-homed stars, mixed-vendor segments.

### MRP: bounded recovery, with classes that must be named

The Media Redundancy Protocol is specified only for rings. One node is the media redundancy manager (MRM); the rest are clients that forward the manager's test frames. While test frames return, the manager blocks normal traffic on one ring port; when they stop, it unblocks and traffic takes the long way around. IEC 62439-2 defines worst-case recovery classes of 500, 200, 30 and 10 ms depending on the parameter set and ring size (up to 50 devices). Measured recovery on a given installation may be shorter, but design and watchdog settings must use the worst case, not a typical value quoted for another installation.

The specification trap is the class: many installed switches support only the 200 ms or 500 ms class. "MRP ring" in a purchase specification must therefore state the required class, maximum ring size and device count, and require evidence that every ring device supports that class — one slow client can invalidate the class for the ring.

### PRP and HSR: zero recovery, paid for in infrastructure

PRP and HSR remove recovery instead of shortening it. In PRP, a doubly attached node (DANP) sends each frame over two independent LANs; the receiver accepts the first copy and discards the duplicate, identified by a redundancy control trailer with sequence number. The LANs themselves use ordinary switches that know nothing of PRP, and each LAN may use any topology, including MRP or RSTP internally. Single-attached nodes join through a redundancy box (RedBox) or sit on one LAN without redundancy. The cost is duplicated switches, cabling and configuration, and the two LANs must be genuinely independent — power, routes and configuration errors included.

In HSR, every node is doubly attached (DANH) and the nodes form a ring; each frame is sent in both directions with an HSR tag, forwarded by intermediate nodes, and duplicates are discarded. No parallel infrastructure is needed, but every ring node must support HSR, single-attached devices need a RedBox, usable bandwidth is constrained because each frame is sent in both directions around the ring, and coupled rings need paired coupling devices (QuadBoxes) to avoid a single point of failure. PRP suits a redundant backbone with mixed devices; HSR suits a ring of capable nodes where a second LAN is impractical. Both earn their cost only where the grace time is effectively zero — protection messaging, tightly synchronised drives, control links whose loss trips the process faster than any ring can heal.

### Recovery classes versus grace time

Selection is arithmetic, not preference:

1. Determine the grace time per traffic class from the process: how long can this communication stop before equipment trips, holds unsafe state or alarms?
2. Choose the cheapest method whose **worst-case** recovery is comfortably inside that grace time, with margin for load and ageing.
3. Set application watchdogs and I/O hold behaviour longer than worst-case recovery, or the equipment trips on a failure the network was designed to survive.
4. Verify by pulling cables at commissioning and after major changes, and record measured recovery against the specified class.

### Interoperability and conformance claims

Redundancy protocols are where multi-vendor claims go to be tested. Ring protocols from different vendors may share a name and still differ in parameter sets or failover behaviour; proprietary ring methods sit alongside the standardised ones. Require, per device: the exact standard and part, supported recovery class, maximum ring size, manager/client roles, and behaviour on manager failure and on a second fault. Test mixed-vendor rings as a system before they carry production traffic.

## Practical guidance

- Specify protocol, standard part, recovery class, topology limits and device roles — never "redundant Ethernet" alone.
- Keep rings within the standard's device limits and document the ring manager, blocked port and coupling points on the network drawing.
- Alarm degraded redundancy to operations: a ring with one break, or a PRP LAN down, is a line with no protection left, and the first fault is an urgent repair, not a note in a switch log.
- Separate redundant paths physically and electrically wherever the consequence justifies it; common-cause failure defeats every protocol in this entry.
- For EtherNet/IP device rings, specify DLR explicitly, including supervisor placement and behaviour with non-DLR devices, instead of assuming IEC terminology covers it.
- Buy the IEC 62439 text for any project that specifies against it; summaries, including this one, are not a conformance basis.

## Common mistakes

- Specifying MRP without a recovery class, then discovering the installed switches support only 500 ms.
- Designing watchdogs from a typical measured recovery instead of the specified worst case.
- Assuming RSTP recovery is bounded because it was fast in a lab ring; mesh topology and lost BPDUs change the answer.
- Calling a DLR ring "IEC 62439 compliant", or expecting MRP devices to interoperate in a DLR ring.
- Building PRP over two LANs that share power, cable trays or a configuration template with the same error in both.
- Leaving a broken ring or a dead PRP LAN unrepaired because production continued, until the second fault stops the plant.

## Limits and open questions

- This entry paraphrases a purchased standard; clause-level requirements, frame formats and conformance tests must be read in IEC 62439 itself. No free official IEC text exists.
- The Hirschmann white paper used as a secondary source is a vendor publication; its protocol descriptions align with the standards, but product-specific claims in it are not neutral evidence.
- IEC 62439 contains further parts and methods beyond MRP, PRP and HSR; check the current catalogue for the complete family and edition status.
- Time-sensitive networking (IEEE 802.1 TSN), including frame replication and elimination, applies similar duplication ideas in a different standards family and is evolving; treat TSN redundancy designs as project-specific engineering.

## Sources

- Hirschmann (Belden), *Media Redundancy Concepts: High Availability in Industrial Ethernet*, white paper WP 1003HE — vendor publication, used as a secondary source. https://www.proxis.ua/files/documents/WP_%20Media%20Redundancy%20Concepts_Original_64020.pdf
- ODVA, *EtherNet/IP Technology Overview* (Pub 138), including Device Level Ring (DLR) and PRP support per IEC 62439-3. https://www.odva.org/publication_download/ethernet-ip-technology-overview/
- International Electrotechnical Commission (IEC), IEC 62439 series, *High availability automation networks* (purchased standard). https://webstore.iec.ch/en/publication/59888
