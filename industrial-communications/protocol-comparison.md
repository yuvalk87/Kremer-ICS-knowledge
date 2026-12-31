# Industrial Protocol Comparison: PROFIBUS, PROFINET, Modbus, EtherNet/IP, OPC UA and HART

- **Area:** communications
- **Scope:** Selection and lifecycle comparison of common fieldbus, industrial Ethernet, integration and instrument protocols in process and factory automation. Product capability varies by vendor, firmware and profile; verify against the specific device documentation and conformance certificate.
- **Standard or source edition:** Protocol organisation publications as cited; editions change and security profiles evolve, so check the current specification before design.
- **Last reviewed:** 2026-12-31
- **Confidence:** high for roles, topology and security posture; medium for product-level capability, which is implementation-dependent.
- **Reviewer:** Kremer ICS Academy

## Summary

These protocols are not interchangeable alternatives at one level of the plant. PROFIBUS DP/PA, PROFINET and EtherNet/IP primarily connect controllers to I/O and field devices; Modbus is a simple register-oriented client/server protocol used from serial links to Ethernet; HART carries digital device data alongside (or instead of) the 4–20 mA signal; OPC UA is principally an information-integration and interoperability layer above controllers. A sound architecture usually combines several of them deliberately, with gateways and proxies treated as engineered components, not afterthoughts. Security must be assessed per installed implementation: several classic protocols have no built-in authentication, and their secure variants only help where devices support them and they are actually enabled.

## Key concepts

### Compare by role first 

Ask what the link must do: deterministic cyclic I/O, device configuration and diagnostics, asset-management data, controller-to-controller exchange, or integration to supervisory and enterprise systems. A protocol excellent for integration (OPC UA) is not automatically the right fieldbus, and a fieldbus excellent for I/O does not provide an information model for the plant.

### Cyclic, acyclic and event data

Control I/O is normally cyclic and time-bounded. Configuration, diagnostics and asset data are acyclic and can tolerate more delay. Protocols differ in how cleanly they separate these classes and whether engineering traffic can disturb control traffic. Design and test both paths.

### Diagnostics are part of the protocol choice 

The value of a digital link is largely in diagnostics: device health, communication quality, topology discovery and time-stamped events. If diagnostics are not mapped into the control system, alarmed rationally and maintained, the plant pays for digital communication and keeps analogue-era visibility.

### Security is a property of the deployment 

Classic fieldbus and early Ethernet protocols were designed for isolated networks. Where secure variants exist (for example CIP Security for EtherNet/IP, Modbus/TCP Security, PROFINET security classes, OPC UA security profiles), protection depends on device support, certificate management and configuration. Network segmentation, access control and monitoring remain necessary in all cases, consistent with NIST SP 800-82 Rev. 3 guidance for operational technology (OT).

## Comparison table

| Aspect | PROFIBUS DP | PROFIBUS PA | PROFINET | Modbus RTU / TCP | EtherNet/IP | OPC UA | HART |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Primary role | Controller to remote I/O, drives and field devices, mainly factory and hybrid automation | Process instruments on a bus-powered segment, including hazardous areas | Industrial Ethernet for I/O, drives, safety and process devices | Simple data exchange with PLCs, drives, meters and packaged equipment | Controller to I/O, drives and devices, mainly discrete and hybrid automation | Interoperable information exchange between systems and levels | Digital device data with 4–20 mA instruments; also WirelessHART and HART-IP variants |
| Physical layer / medium | RS-485 serial or fibre | Manchester-encoded bus-powered (MBP) segment; power and data on the same pair | Ethernet; copper, fibre, wireless and Ethernet-APL for process field devices | RTU: serial, typically RS-485. TCP: Ethernet/IP | Standard Ethernet and TCP/IP / UDP | Multiple transport mappings; commonly TCP/IP client/server, also publish/subscribe variants | Frequency-shift keying superimposed on 4–20 mA; wireless mesh (WirelessHART) and IP (HART-IP) variants exist |
| Topology | Line segments with repeaters; termination is critical | Trunk-and-spur segment via coupler or link to DP/PROFINET | Line, star and ring with redundancy options; switch infrastructure is part of the design | RTU: single-client serial bus. TCP: client/server over routed or switched Ethernet | Star, linear and device-level ring topologies | Client/server sessions and publish/subscribe; routed IP networks | Point-to-point loop per instrument, or multidrop; wireless mesh for WirelessHART |
| Data model | Cyclic I/O image plus acyclic diagnostics and parameterisation; device profiles (for example PA devices, PROFIdrive) | Same PROFIBUS DP protocol over the PA physical layer; PA device profile | Cyclic real-time I/O plus acyclic services; profiles shared with PROFIBUS; device description files (GSDML) | Register/coil tables addressed by function codes; meaning defined only by each device's register map | Common Industrial Protocol (CIP) object model; explicit messaging and implicit (cyclic) I/O | Address space of nodes with types, semantics, methods, alarms and history; companion specifications define domain models | Command set: universal, common-practice and device-specific commands; device descriptions (DD/EDD and FDI packages) describe device data |
| Diagnostics | Device and bus diagnostics; physical-layer testing tools are important | Device diagnostics plus segment power/quality checks | Integrated network and device diagnostics, topology information | Limited: exception responses and communication statistics; semantics are vendor-defined | CIP diagnostics and device objects; network diagnostics via switches | Structured status, events, alarms and audit information where implemented | Rich device diagnostics and additional variables, if the host actually reads them |
| Built-in security | No cryptographic authentication in classic PROFIBUS; protect by segmentation and physical access | Same as DP; intrinsic-safety design is a safety property, not cybersecurity | Defence-in-depth concept; security classes add progressively stronger mechanisms in current specifications; support is device-dependent | Classic Modbus has no authentication or encryption. Modbus/TCP Security adds TLS with X.509 certificates and role information on a separate port | Legacy CIP has no device or user authentication. CIP Security adds device/user authentication, integrity and confidentiality using TLS/DTLS where supported and enabled | Designed-in security model: application and user authentication, signing and encryption via security policies/profiles; must be configured, not left at "None" | Wired HART security is limited; protect access to loops and hosts. WirelessHART and HART-IP include stronger security mechanisms; verify implementation |
| Typical engineering risk | Termination, shielding, segment loading and ageing copper; spare-part obsolescence | Segment power budget, coupler/link configuration, spur length discipline | Switch configuration, naming/addressing, redundancy design, engineering-access control | Register-map errors, addressing offsets, uncontrolled write access | Address management, multicast/switch configuration, mixed secure and legacy devices | Certificate lifecycle, endpoint/profile mismatch, over-permissive user rights | Diagnostics wired but never integrated; handheld/asset-tool access control |
| Lifecycle note | Large installed base; plan migration paths (proxies to PROFINET) rather than emergency replacement | Still relevant where bus power and hazardous-area design matter; Ethernet-APL is the emerging Ethernet alternative | Current growth platform in the PI ecosystem; security features are evolving by specification version | Ubiquitous and simple; treat write capability as a controlled interface | Strong in CIP ecosystems; assess CIP Security support per device | Preferred direction for secure, semantic integration; not a drop-in fieldbus replacement | Preserves 4–20 mA investment while adding device intelligence; value depends on host integration |

Numbers deliberately omitted: data rates, node counts, cable lengths and cycle times depend on profile, medium and product, and are frequently quoted out of context. The few widely defined values worth remembering are qualitative anchors only: PROFIBUS PA uses a fixed low-speed bus-powered physical layer (31.25 kbit/s), wired HART digital communication is low-speed (1200 bit/s) alongside the analogue signal, and classic Modbus/TCP and Modbus/TCP Security use different well-known ports (502 and 802 respectively). Always design from the current specification and device manuals.

## Practical guidance

### Selecting a protocol

1. Start from the installed base, vendor ecosystem and maintenance skills; a technically elegant protocol the site cannot support is a liability.
2. Separate the field level (deterministic I/O), the control level (controller exchange) and the integration level (supervisory, historian, enterprise). Choose per level; expect gateways between levels.
3. Require conformance/certification evidence and a device description file for every device type, and test device replacement before commissioning: a spare that cannot be exchanged by a technician at night is not a spare.
4. Specify diagnostics end-to-end: which device and network diagnostics reach the operator or maintenance system, with what alarm rationalisation, and who owns them.
5. Specify security explicitly: segmentation, allowed clients, write permissions, certificate management where applicable, engineering-station access, and how legacy unauthenticated segments are isolated and monitored.
6. Plan obsolescence at purchase: firmware support, configuration tool availability, proxy/gateway migration path and spare strategy.

### Diagnostics and troubleshooting discipline 

- Maintain an as-built network drawing with segments, terminations, couplers, switches, addresses/names and cable routes; most fieldbus faults are physical-layer or configuration faults. See [`physical-layer-and-network-design.md`](physical-layer-and-network-design.md) for media, topology, termination and addressing rules.
- Use protocol-appropriate test tools (physical-layer analyser for PROFIBUS, managed-switch diagnostics and capture for Ethernet protocols, register-map verification for Modbus, certificate/endpoint checks for OPC UA, loop and device-status checks for HART).
- Baseline a healthy network (error counters, signal quality, cycle behaviour) so degradation is visible before failure.
- Treat intermittent faults as physical until proven otherwise: connectors, shielding/earthing, water ingress, vibration and ageing cable cause more outages than protocol defects.

### Security guidance

- Never expose classic Modbus/TCP, legacy EtherNet/IP, PROFIBUS engineering access or OPC UA endpoints with security disabled to untrusted networks.
- Where secure variants are available, verify per-device support and enable them; a mixed network still needs segmentation for the legacy part.
- Control write access as strictly as control-system access: a Modbus write, an OPC UA method call and an engineering download are all control actions.
- Manage certificates and keys as lifecycle assets with owners, expiry monitoring and revocation/replacement procedures.
- Align the design with a recognised OT framework such as NIST SP 800-82 Rev. 3 and, where adopted, IEC 62443 zones and conduits.

## Common mistakes

- Comparing protocols only by headline speed while ignoring diagnostics, device replacement, tooling and lifecycle.
- Assuming a secure variant protects the whole network when only some devices support it or it was never enabled.
- Leaving OPC UA security at "None" for commissioning convenience and never returning to it.
- Treating Modbus register maps as self-documenting; undocumented scaling, word order and addressing offsets cause silent data corruption.
- Installing digital fieldbus or HART devices but never integrating diagnostics into maintenance workflows.
- Designing Ethernet control networks with unmanaged switches, no redundancy plan and no address/name management.
- Forgetting that gateways and proxies are single points of failure and security boundaries that need spares, configuration backup and patching.

## Limits and open questions

- This entry does not cover Foundation Fieldbus, CAN-based protocols, IO-Link, AS-Interface, DNP3, IEC 61850 or vendor-proprietary links.
- Security profiles and specification versions are evolving (notably PROFINET security classes and OPC UA profiles); the edition implemented by a specific device must be checked.
- Performance figures are intentionally excluded; they must come from the current specification, conformance class and product documentation for the actual design.

## Sources

- PROFIBUS & PROFINET International (PI), "PI Technology PROFIBUS". https://www.profibus.com/technologies/profibus
- PROFIBUS & PROFINET International (PI), "PROFINET - the leading Industrial Ethernet Standard". https://www.profibus.com/profinet-technology
- PI North America, "What Is the Difference Between PROFIBUS DP and PA?". https://us.profinet.com/what-is-the-difference-between-profibus-dp-and-pa/
- Modbus Organization, "Modbus Security: New Protocol to Improve Control System Security". https://www.modbus.org/news/modbus-security-new-protocol-to-improve-control-system-security
- Modbus Organization, *MODBUS/TCP Security Protocol Specification* (MB-TCP-Security-v36, 2021-07-30). https://www.modbus.org/file/secure/modbussecurityprotocol.pdf
- ODVA, "CIP Security". https://www.odva.org/technology-standards/distinct-cip-services/cip-security/
- OPC Foundation, *OPC Unified Architecture — Part 1: Overview and Concepts*. https://reference.opcfoundation.org/specs/OPC-10000-1/4
- OPC Foundation, *OPC Unified Architecture — Part 2: Security Model*. https://reference.opcfoundation.org/specs/OPC-10000-2/4
- FieldComm Group, "HART Technology Explained". https://www.fieldcommgroup.org/technologies/hart/hart-technology-explained
- FieldComm Group, "WirelessHART". https://www.fieldcommgroup.org/technologies/wirelesshart
- National Institute of Standards and Technology (NIST), *Guide to Operational Technology (OT) Security*, SP 800-82 Rev. 3, 2023. https://doi.org/10.6028/NIST.SP.800-82r3
