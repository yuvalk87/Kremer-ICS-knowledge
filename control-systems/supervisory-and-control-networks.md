# Supervisory and Control Networks: What Belongs Where, and Why Separation Pays

- **Area:** control systems
- **Scope:** Separating control, supervisory and engineering traffic in a plant network, placing historians and engineering stations, and keeping operator visibility alive without putting control at risk.
- **Standard or source edition:** Functional levels follow ISA 95; zone and conduit concepts follow IEC 62443. This entry is engineering guidance, not a security standard summary.
- **Last reviewed:** 2026-12-31
- **Confidence:** high
- **Reviewer:** Kremer ICS Academy

## Summary

A plant network carries at least three kinds of traffic with different failure consequences: control traffic that moves the process, supervisory traffic that informs and commands, and engineering traffic that changes configuration. When all three share one flat network, a historian backfill, a misbehaving office laptop or a broadcast storm can delay the traffic that keeps the plant running. Separation is not bureaucracy. It is how you guarantee that losing visibility never means losing control, and that maintaining the system never requires stopping it.

## Key concepts

### Three traffic classes, three consequences

Control traffic connects controllers to I/O, drives, analysers and each other. It is cyclic, time-bounded and intolerant of delay and jitter; its failure moves outputs to fallback states. Supervisory traffic connects operator stations, SCADA servers and historians to controllers. It is mostly reads, alarms and occasional commands; its failure blinds operators but should not move the process. Engineering traffic downloads logic, firmware and configuration. It is rare, privileged and dangerous; its failure mid-download can leave a controller in an undefined state, and its misuse can change the process permanently.

Design each class for its own consequence. Control networks get determinism and redundancy. Supervisory networks get availability and clear failure indication. Engineering access gets control, logging and deliberate enablement.

### Levels are a map, not a wiring diagram

The ISA 95 and Purdue functional levels describe roles: field devices and controllers at the bottom, supervisory control above them, operations management above that, and enterprise systems at the top. The levels tell you which systems should talk to which, and in which direction data should normally flow. They do not require one physical network per level, and small plants often combine levels on shared infrastructure with logical separation. What they forbid, in spirit, is the flat network where a controller, an operator station, a printer and an office PC are peers, because then every device inherits the failure and attack surface of every other.

IEC 62443 expresses the same idea as zones and conduits: group assets with common requirements into zones, and allow communication between zones only through defined, engineered conduits. A conduit is a decision with an owner, a protocol list and a failure behaviour, not a cable someone ran during a shutdown.

### What belongs on the control network

Controllers, remote I/O, drives, protection relays, safety system interfaces where permitted, and the network devices that serve them. Nothing that browses, prints, patches itself or runs general-purpose office software. Time synchronization sources for control devices belong here or reach here through a defined conduit. If a device does not need to exchange cyclic or interlock traffic with a controller, it does not belong on this network, however convenient the spare switch port looks.

### What belongs on the supervisory network

Operator stations, SCADA and DCS servers, alarm and event servers, and the historian collection interfaces. Supervisory systems read from controllers through defined interfaces, ideally through a server or gateway that limits what can be written back. Operator stations should be able to fail, reboot and be patched without any controller noticing. Where thin clients serve operator displays from central servers, the supervisory network carries display traffic, and its failure mode, frozen or blank screens with control continuing underneath, must be understood and drilled.

### Historian and engineering station placement

The historian collects from the supervisory layer and serves data upward to operations and business users. Placing collection so that business queries can never load the control network is the classic reason for a replicated historian or a demilitarized zone between plant and enterprise networks: data flows up through a controlled path, queries stop at the replica, and the plant keeps its history even when the enterprise network is down. Buffering matters as much as placement; collectors that store and forward through outages prevent the permanent data gaps that make incident investigation guesswork.

Engineering stations are the most powerful computers in the plant and should be treated that way: dedicated machines, on the supervisory or a separate engineering segment, reaching controllers through defined conduits, with downloads requiring deliberate action and leaving records. An engineering laptop that also reads email and browses the web, plugged directly into the control network during every troubleshooting session, quietly defeats the entire architecture.

### Traffic engineering inside the segments

Separation is necessary and not sufficient. Within each segment, cyclic control traffic should not compete with bulk transfers. Managed switches with quality-of-service queues, multicast control so cyclic publisher traffic does not flood every port, broadcast storm protection, and port security against unknown devices are ordinary engineering, not advanced features. Address planning belongs in the same discipline: documented subnets per area and function, no overlapping ranges between package systems, and a register that survives staff changes. Undocumented addresses, duplicated IPs and unrecorded switch configurations are a recurring cause of plant "network problems"; the share varies by site and is not quantified here.

### Failure behaviour, stated in advance

For each segment, write down what the plant does when it fails. Control network segment fails: affected controllers hold, fall back or trip, by design. Supervisory network fails: operators lose view, control continues, local panels and field rounds take over, and the loss of view itself alarms. Historian path fails: collection buffers, operations continue, data backfills. Engineering path fails: nothing in production changes. If any of these sentences is not true in your plant, the architecture, not the operators, needs work.

## Practical guidance

1. Classify every connected device as control, supervisory or engineering, and remove or relocate anything that fits none of them.
2. Draw zones and conduits on one page: each conduit lists protocols, direction, owner and failure behaviour.
3. Keep operator stations and servers patchable and rebootable without controller impact; prove it during a planned test.
4. Replicate historian data upward so business users never query through the control network, and verify store-and-forward buffering by disconnecting the path.
5. Dedicate engineering stations, control their controller access, and log downloads as management-of-change events.
6. Maintain the address register and switch configuration backups with the same discipline as controller programs.

## Common mistakes

- One flat network for controllers, operator stations, cameras, printers and office PCs because it was easy to commission.
- Historian or reporting queries reaching directly into controllers, so a month-end report can load a control network.
- Engineering laptops with email and web access plugged into control segments as routine practice.
- Supervisory failure that also stops control, because setpoints or interlocks were implemented in the SCADA server.
- Logical separation claimed on a drawing, while undocumented cables and dual-homed computers bridge the segments in reality.
- No buffering in historian collection, so every network outage becomes a permanent hole in the record.

## Limits and open questions

- This entry covers architecture and failure behaviour. Security requirements, target security levels and conduit protection belong to IEC 62443 based design.
- Small plants may combine segments on shared managed infrastructure; the traffic-class discipline still applies even when the cables are shared.
- Wireless and remote-access paths into any segment need their own engineered conduits and are not covered here.

## Sources

- International Society of Automation (ISA), ISA 95 enterprise-control system integration and functional hierarchy. https://www.isa.org/standards-and-publications/isa-standards/isa-95-standard
- International Electrotechnical Commission (IEC), IEC TS 62443-1-1:2009, terminology, concepts and models for IACS security (zones and conduits concepts). https://webstore.iec.ch/en/publication/7029
- International Electrotechnical Commission (IEC), IEC 62443-3-2:2020, security risk assessment for system design. https://webstore.iec.ch/en/publication/30727
- National Institute of Standards and Technology (NIST), SP 800-82 Rev. 3, Guide to Operational Technology (OT) Security, network architecture guidance. https://csrc.nist.gov/pubs/sp/800/82/r3/final
