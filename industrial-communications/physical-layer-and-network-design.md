# Industrial Communications: Physical Layer and Network Design

- **Area:** communications
- **Scope:** Practical design and fault-finding principles for the physical and link layers under industrial protocols: RS-232, RS-485, Ethernet copper and fibre, addressing, managed switches, and migration from serial links to Ethernet. Protocol selection itself is covered in [`protocol-comparison.md`](protocol-comparison.md).
- **Standard or source edition:** Organisation publications as cited. Cable, connector and device limits vary by profile and product; design from the current specification and the device manual, not from headline numbers.
- **Last reviewed:** 2026-12-31
- **Confidence:** high for principles and failure modes; medium for numeric limits, which are implementation-dependent.
- **Reviewer:** Kremer ICS Academy

## Summary

A communication standard is a matched pair: a medium and a language. Devices fail to communicate when either half differs: wrong cable, topology or termination on the physical side, or wrong protocol, address, baud rate, parity or device profile on the language side. Most industrial communication faults live in that pairing, not in the protocol logic. Design therefore starts by fixing, for every link, the medium, topology, electrical rules, parameters and addresses as one engineered set, and troubleshooting works layer by layer from the cable upward instead of changing settings at random.

## Key concepts

### Levels in the plant, different traffic at each level

Communication needs differ by level. Field devices and remote I/O exchange small, frequent, time-bounded data. Controllers exchange peer data and diagnostics. Supervisory systems move larger volumes to HMIs, historians and engineering stations. Enterprise systems move the largest volumes with the loosest timing. A design that is correct at one level, for example office-style Ethernet practice, can be wrong at another, where determinism, device replacement and behaviour on failure matter more than bandwidth. Choose media and protocols per level, and engineer the gateways between levels as components with spares, backups and owners.

### Parameters are part of the standard

Every standard leaves a few choices open: addresses or device names, data rate, parity and stop bits on serial links, IP addressing on Ethernet. Those choices must match on every participant and be recorded in an as-built document. Undocumented parameter choices are a leading cause of "worked until the spare was fitted" failures: the replacement device is healthy, but its address, rate or profile differs from the one it replaced.

### RS-232: point to point, short, still everywhere

RS-232 (TIA-232) is a single-ended, full-duplex, point-to-point interface between two devices. Its practical reach is short, commonly on the order of 15 m with ordinary cable and subject to cable capacitance and data rate, and it supports exactly two stations. Wiring depends on device type: data terminal equipment to data communication equipment uses a straight cable, while terminal-to-terminal links need transmit and receive crossed (null-modem), with hardware flow-control lines (RTS/CTS) or software flow control (XON/XOFF) agreed on both ends. Baud rate, data bits, parity, stop bits and flow control must be identical on both sides. Because it is single-ended, referenced to a common ground, it is sensitive to ground-potential differences and noise; that, not speed, is usually why it fails in plants. Its remaining roles are configuration ports, packaged equipment and legacy instruments, often reached through serial-to-Ethernet gateways that must themselves be engineered and secured.

### RS-485: differential multidrop bus

RS-485 (TIA-485) is a balanced differential interface: the signal is the voltage difference between two conductors, which gives it noise immunity, longer reach and multidrop capability that RS-232 cannot offer. It is the electrical layer under PROFIBUS DP and Modbus RTU, among others. Design rules that decide reliability:

- **Topology:** one linear trunk, device to device. Star, ring and mesh wiring on a shared pair create reflections and intermittent faults. Stubs are kept as short as the applicable profile allows.
- **Cable:** shielded twisted pair of the impedance the profile specifies, routed away from power cables, with shield bonding and equipotential bonding designed, not improvised. Long shield pigtails defeat the shield.
- **Termination:** exactly two terminators, at the two physical ends of each segment, matched to the cable and, where the profile requires active termination, powered whenever the segment must work, including during stops. A terminator in the middle, a missing end terminator, or an unpowered end device are classic intermittent-fault causes.
- **Biasing/polarisation:** where required, the idle bus is held in a defined state at one point only, per the profile. Multiple bias points fight each other.
- **Polarity and naming:** conductor labels differ between vendors and profiles. Verify polarity from the device manual and by measurement, never by assuming that "A" means the same thing on two brands.
- **Rate versus length:** maximum segment length falls as data rate rises. A segment that worked at a low rate may be out of specification after a rate increase; repeaters create new segments, each with its own two terminations and loading budget.
- **Loading:** each device loads the bus. Unit-load budgets and repeater counts are design values, not suggestions; exceeding them produces marginal signal levels that fail with temperature or noise.

### Ethernet: switched, full duplex, managed

Modern industrial Ethernet is switched and full duplex: each device has a point-to-point link to a switch port, collisions belong to the hub era, and the switch is part of the control system design. Common twisted-pair copper Ethernet links are limited to a 100 m channel (the applicable limit depends on the Ethernet type and cabling category); beyond that, or between buildings and cabinets with differing earth potentials, fibre is the correct medium, with connector type, single-mode versus multimode, wavelength and optical budget matched at both ends. Fibre also breaks ground loops and is immune to electromagnetic interference, which often matters more than distance.

Managed industrial switches provide the features control networks need: port diagnostics and error counters, link speed and duplex control, VLAN segmentation, multicast management (for example IGMP snooping where the protocol uses multicast), redundancy protocols such as RSTP or ring protocols, port mirroring for diagnosis, SNMP or equivalent health monitoring, redundant power and no moving parts. An unmanaged office switch in a control network removes diagnostics exactly where they are needed and adds an undocumented failure point.

Addressing discipline is part of the physical design: unique IP addresses or device names per the protocol's method, a documented subnet and gateway plan, static addressing or controlled assignment (DHCP/BOOTP with reservations) for control devices, and no duplicate addresses. Broadcast and multicast behaviour must be understood per protocol; a flat network that mixes control, supervision and office traffic invites storms and security exposure. Segmentation, consistent with IEC 62443 zones and conduits, is a design decision, not an afterthought.

### Gateways and media converters are engineered components

Serial-to-Ethernet gateways, protocol converters, repeaters and media converters translate medium, protocol or both. Each is a single point of failure and often a security boundary. Specify them like controllers: configuration backup, spare on the shelf, firmware ownership, behaviour on power loss and on link loss, and what data quality the receiving side sees when the far side fails. A gateway that silently holds last values can be worse than one that fails loudly.

### Migrating from serial to Ethernet

Migration is rarely a cable swap. A sound sequence is: inventory every serial link with its parameters, addresses and register or data maps; decide per link whether it stays serial behind a gateway, moves to an Ethernet variant of the same protocol, or is replaced; preserve data semantics, scaling and failure behaviour explicitly, because they are usually undocumented; pilot on one non-critical link with measured cycle times and error counters; then migrate in stages with rollback. Expect the failure modes to change: termination and polarity problems disappear, addressing, switch configuration, multicast and security problems arrive.

## Practical guidance

### Selecting a network

1. Start from the controller and device ecosystem already installed and the maintenance skills available; supportability beats elegance.
2. Count stations, distances, data volume and required update time per level, then check the candidate medium against rate-versus-length and loading limits with margin.
3. Check environmental constraints early: hazardous areas, noise, temperature, vibration, outdoor and buried routes. These eliminate options before protocol preference matters.
4. Require diagnostics end to end: link and error counters, device health and topology information must reach a place where someone acts on them.
5. Specify device replacement: addressing method, description files, configuration backup and the night-shift test, a technician exchanging a spare without engineering software heroics.
6. Specify security per segment: which clients may write, how legacy unauthenticated links are isolated, and how engineering access is controlled.

### Commissioning checks

- As-built drawing verified against the installed cable route, segment ends, terminators, switches and addresses.
- Termination measured and recorded; shield bonding inspected; connector assembly checked for correct pairs and strain relief.
- Parameters read back from every device, not assumed from the project file.
- Error counters and link quality baselined on the healthy network, with values recorded for later comparison.
- Failure behaviour tested: cable pulled, switch powered down, gateway stopped, device replaced. The control system must react as designed, with data quality visible to operators.

## Common mistakes

- Treating RS-485 like Ethernet: star wiring, long stubs, terminators at several devices, or none.
- Assuming conductor labels match between vendors and wiring a segment with reversed polarity that "mostly works" at low rate.
- Raising the baud rate on an existing segment without rechecking length, stubs and loading.
- Exceeding the 100 m copper Ethernet channel and blaming the protocol for intermittent link loss.
- Installing unmanaged switches, then having no counters, no VLANs and no way to locate a faulty port.
- Duplicate IP addresses or device names after a spare device is fitted with factory defaults.
- Mixing control, supervision and office traffic on one flat network because "it is all Ethernet".
- Leaving a gateway or media converter undocumented, unbacked-up and without a spare.
- Changing several parameters at once during fault-finding, so the fix, when it comes, teaches nothing and cannot be repeated.

## Limits and open questions

- This entry does not give per-profile numeric tables for length, loading or stub limits; those belong to the current profile specification and device manuals.
- WirelessHART, HART-IP and Ethernet-APL are covered in [`hart-wirelesshart-and-hart-ip.md`](hart-wirelesshart-and-hart-ip.md) and [`ethernet-apl-and-foundation-fieldbus.md`](ethernet-apl-and-foundation-fieldbus.md); other wireless and single-pair Ethernet variants are not covered in depth here.
- Time synchronisation design (NTP, PTP and protocol-specific methods) is planned coverage, not covered here.

## Sources

- Modbus Organization, *MODBUS over Serial Line Specification and Implementation Guide*, V1.02, 2006. https://www.modbus.org/file/secure/modbusoverserial.pdf
- PROFIBUS & PROFINET International (PI), "PI Technology PROFIBUS". https://www.profibus.com/technologies/profibus
- PROFIBUS & PROFINET International (PI), "PROFINET - the leading Industrial Ethernet Standard". https://www.profibus.com/profinet-technology
- ODVA, "CIP Security". https://www.odva.org/technology-standards/distinct-cip-services/cip-security/
- FieldComm Group, "HART Technology Explained". https://www.fieldcommgroup.org/technologies/hart/hart-technology-explained
- National Institute of Standards and Technology (NIST), *Guide to Operational Technology (OT) Security*, SP 800-82 Rev. 3, 2023. https://doi.org/10.6028/NIST.SP.800-82r3
- IEEE 802.3 Ethernet and TIA-232 / TIA-485 serial interface standards, current editions; verify numeric limits in the applicable edition and device documentation.
