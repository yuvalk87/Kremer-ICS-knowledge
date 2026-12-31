# Ethernet-APL and FOUNDATION Fieldbus

- **Area:** communications
- **Scope:** Engineering practice for two generations of digital process field networks: FOUNDATION Fieldbus H1 and HSE, with the Link Active Scheduler, function blocks and control in the field, and Ethernet-APL, the two-wire, loop-powered Ethernet physical layer based on 10BASE-T1L, with trunk and spur topologies, power classes and the 2-WISE intrinsic-safety concept. Migration paths from 4-20 mA loops and from fieldbus segments are covered; smart-instrument diagnostics in general are in [`smart-instrumentation-and-hart-diagnostics.md`](../control-systems/smart-instrumentation-and-hart-diagnostics.md), and physical-layer design in general is in [`physical-layer-and-network-design.md`](physical-layer-and-network-design.md).
- **Standard or source edition:** FieldComm Group, *FOUNDATION Fieldbus Technology Explained*, and *Engineering Guideline Ethernet-APL*, Version 1.0, 7 June 2021, published jointly by FieldComm Group, ODVA, OPC Foundation and PI, as cited. Later guideline revisions exist (revision 1.14 is dated 2022), and APL port profiles are specified in IEC TS 63444; check the current revision before design. Hazardous-area verification remains subject to the applicable IEC 60079 standards and site rules; the guideline does not replace them.
- **Last reviewed:** 2026-12-31
- **Confidence:** high for the H1 architecture and the Ethernet-APL physical layer, topology and 2-WISE concepts; medium for migration effort and device availability, which depend on the installed base and vendor roadmaps.
- **Reviewer:** Kremer ICS Academy

## Summary

FOUNDATION Fieldbus and Ethernet-APL answer the same process-industry question twenty years apart: how to connect field instruments digitally, with power on the same pair of wires, over long distances and into hazardous areas, without home-running every signal to a marshalling rack. H1 answered it with a purpose-built, scheduled fieldbus and a standard user layer of function blocks that can execute control in the field devices themselves. Ethernet-APL answers it with Ethernet: a 10 Mbit/s, full-duplex, two-wire physical layer that carries standard IP-based protocols to the instrument. Understanding both matters because plants will run them side by side for years, and because migration from one to the other, or from 4-20 mA, is a cabling, power, hazardous-area and host-integration project, not a protocol swap in a configuration tool.

## Key concepts

### FOUNDATION Fieldbus H1: scheduled, publisher-subscriber, bus-powered

H1 is a bidirectional, digital, serial publisher-subscriber network designed for the field level, suitable for hazardous areas including intrinsic-safety applications. A segment supports up to 1,900 metres and up to 32 field devices depending on the environment, with bridges extending those limits, and topologies include point-to-point, bus with spurs, daisy chain, tree and mixed forms; the trunk is the main pathway and typically carries power to the spurs. Determinism comes from the data-link layer's Link Active Scheduler (LAS), a centralized bus scheduler that schedules deterministic transmissions and authorizes data exchange between devices. Cyclic, scheduled communication carries control data; unscheduled communication carries configuration, diagnostics and other acyclic traffic in the time the schedule leaves free.

### Function blocks and control in the field

The defining feature of FOUNDATION Fieldbus is its standard user layer. A Function Block Application Process is built from resource blocks, which describe the device as a whole, transducer blocks, which interface to sensors and actuators, and function blocks, which encapsulate control functions such as analogue input and PID. Device Descriptions describe device attributes to host tools, and FDI packages carry that integration forward in a unified form. Because function blocks can reside in field devices and communicate directly, a control loop can execute in the field, control in the field, minimizing the effect of losing supervisory control and removing I/O conversion subsystems. Every block parameter carries value and status together, so the system can distinguish good, bad and uncertain measurements instead of treating every number as equally true. The engineering price is real: loop design must decide where each block executes, what happens on device or segment failure, how backup LAS and block shedding behave, and how the host's view of a loop split across devices is maintained through device replacement. H1 and its Ethernet counterpart HSE, a 100 Mbit/s-class control and integration backbone using standard Ethernet and IP, are included in IEC 61158, and the specifications align with IEC 61804 for function blocks and device description language.

### Ethernet-APL: Ethernet to the instrument

Ethernet-APL is a physical layer, not a new application protocol. It is built on IEEE 802.3cg 10BASE-T1L single-pair Ethernet, extended for process plants: 10 Mbit/s full-duplex communication and device power over one twisted pair, long reach, and suitability for hazardous areas under the IEC 60079 framework. An APL trunk segment can run up to 1,000 metres between APL power switches and field switches, and spurs from a field switch to individual field devices up to 200 metres, subject to cable type, power budget and the applicable length calculations. Above the physical layer, standard Ethernet and IP run unchanged, so the protocols the plant already uses at higher levels, for example PROFINET, EtherNet/IP, OPC UA or HART-IP, can reach the field device directly. That convergence is the strategic point: one network technology, one set of diagnostic tools and skills, from the control room to the transmitter, instead of a separate fieldbus stack with its own host integration.

### Trunk, spur, switches and power classes

APL topologies are built from a small set of components whose power behaviour must be understood exactly. An APL power switch converts industrial Ethernet to Ethernet-APL and supplies power to the subordinate APL network. Field switches connect to a trunk or directly to industrial Ethernet and feed powered spurs to field devices; variants differ in whether they take power from the trunk or from auxiliary supply, and whether the trunk itself is powered or unpowered. Ports have defined power classes, and only permitted combinations of source and load classes may be connected; a load port may support more than one class, but compatibility on paper does not by itself prove intrinsic safety. Planning therefore includes a power budget per trunk and spur, spare ports and power reserves for later additions, a diagnostic access point such as a mirror port or TAP, network-load estimation for the 10 Mbit/s segments, and availability decisions about switch redundancy and power-supply backup. Bonding, shielding and surge protection have their own APL concepts and must be designed with the plant earthing system, not copied from office Ethernet practice.

### 2-WISE: intrinsic safety by construction

For explosive atmospheres, APL uses 2-WISE, the two-wire intrinsically safe Ethernet concept standardized in IEC TS 60079-47 and based on the IEC 60079-11, 60079-14 and 60079-25 principles. Its purpose is to simplify verification: an intrinsically safe powered spur consists of one certified 2-WISE power source port, typically in a switch, one 2-WISE load port in a field device, and at most two auxiliary devices such as surge protectors, with cable parameters inside defined limits. The protection level, equipment group and temperature class of the segment follow from the weakest element, and each 2-WISE segment requires a descriptive system document recording devices, certificates and cable data. The practical consequence is that hazardous-area APL design is mostly disciplined selection and documentation rather than entity-parameter calculation per loop, but only while every element, including auxiliary devices and replacement spares, is genuinely 2-WISE certified and the descriptive document is kept current. An unpowered 2-WISE port must never be connected to a powered 2-WISE source, and similar port-compatibility rules are safety rules, not wiring preferences.

### Migration from 4-20 mA and from fieldbus

The APL engineering guideline treats migration as a first-class topic, with paths from central I/O and marshalling, from remote I/O, from FOUNDATION Fieldbus H1 and from PROFIBUS PA. Reuse of existing cable installations is possible depending on cable type, which is often what makes a brownfield business case work, but reuse must be proven by cable measurement and acceptance testing, not assumed from the cable schedule. Migration design answers, per area: which instruments are replaced with APL devices and which stay on loops or fieldbus behind gateways or remote I/O, where power and field switches can physically be installed and maintained, how hazardous-area documentation changes, how the host system integrates the new devices and their diagnostics, and how cutover is staged so production keeps running. Control that executed in H1 field devices must be re-homed deliberately, usually into the controller, with loop performance re-verified; assuming the new network reproduces the old execution model by itself is a design error.

## Practical guidance

1. For existing H1 segments, document the schedule: LAS and backup LAS, macrocycle, block execution locations, segment loading and spare capacity, and keep device descriptions and FDI packages under the same change control as controller logic.
2. Decide control-in-the-field loops explicitly, with failure behaviour for device, segment and host loss tested, not inferred.
3. For APL design, start from topology and power: trunk type, switch locations, power class combinations, power budget with reserves, spur lengths, and diagnostic access, before selecting instruments.
4. Prove cable reuse by measurement. Acceptance testing, visual inspection, cable measurements and a basic check without the control system, comes before commissioning, for new and reused cable alike.
5. Build the 2-WISE descriptive system document as part of design, and control spares and auxiliary devices so a like-for-like replacement cannot silently break intrinsic safety.
6. Estimate network load on 10 Mbit/s APL segments with realistic device counts and acyclic traffic, including firmware updates and diagnostic bursts, and keep headroom.
7. Plan migration per area with a cutover and rollback sequence, re-homing of field-executed control, host integration and operator-display changes, and training for maintenance staff whose test equipment and fault-finding change completely.

## Common mistakes

- Loading an H1 segment to its device limit and leaving no schedule room for diagnostics, configuration or a future device.
- Using control in the field without defining and testing what the loop does when the device, the segment or the host fails.
- Treating Ethernet-APL as ordinary Ethernet: ignoring power classes, port compatibility, bonding and shielding concepts, and hazardous-area rules.
- Assuming existing fieldbus or loop cable can be reused for APL without measurement and acceptance testing.
- Installing non-2-WISE auxiliary devices or spares in an intrinsically safe spur because the connector fits.
- Forgetting that APL extends the IP network, and its security boundary, into the field; segmentation and device security must follow it there.
- Migrating the network and discovering afterwards that control executed in field devices has no defined new home.

## Limits and open questions

- This entry does not reproduce segment design tables, APL length and power calculations, or 2-WISE parameter limits; use the cited guideline and the IEC 60079 series.
- Device availability, host support and protocol support over APL vary by vendor and change over time; verify against current conformance and registration listings before design freeze.
- FOUNDATION Fieldbus host classes and registration ensure interoperability of registered devices, but they do not guarantee that a given host exposes every diagnostic a device offers; test with the actual host.

## Sources

- FieldComm Group, *FOUNDATION Fieldbus Technology Explained*. https://www.fieldcommgroup.org/technologies/foundation-fieldbus/foundation-technology-explained
- FieldComm Group, ODVA, OPC Foundation and PI, *Engineering Guideline Ethernet-APL*, Version 1.0, 2021. https://www.fieldcommgroup.org/sites/default/files/imce_files/technology/documents/Ethernet_APL_Engineering_Guideline_v1.0.pdf
