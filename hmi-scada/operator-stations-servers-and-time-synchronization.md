# Operator Stations, Servers and Time Synchronization: Thin Clients, Virtualization and One Plant Clock

- **Area:** HMI and SCADA
- **Scope:** Operator station and server architectures, thin clients, virtualization in OT, backup and recovery of supervisory computers, and NTP versus PTP time synchronization for events, historians and sequence-of-events records.
- **Standard or source edition:** IEEE 1588 precision time protocol; NTP per IETF RFC 5905. Supervisory architecture guidance follows common OT practice and the sources cited below.
- **Last reviewed:** 2026-12-31
- **Confidence:** high for NTP/PTP accuracy classes; medium for station and server architecture practice, which is professional guidance rather than a standard requirement
- **Reviewer:** Kremer ICS Academy

## Summary

Operator stations and servers are where the plant becomes visible, and their clocks decide whether the record of an incident can be believed. Architecture choices here, thick clients or thin, physical or virtual servers, one time source or many, determine how the control room behaves during failures, patching and recovery. The goals are simple to state: operators keep a trustworthy view, any single computer can fail or be rebuilt without drama, and every timestamp in the plant means the same thing.

## Key concepts

### Thick clients, thin clients and where the application lives

In a thick-client design, each operator station runs the full HMI application locally and connects to controllers or servers itself. Stations are independent: one failure loses one screen position, and the rest of the control room continues. The cost is maintaining identical application versions, graphics and configuration on every station.

In a thin-client design, the application runs on central servers and stations only display it, locally or over the network. Maintenance concentrates on the servers, stations become cheap and interchangeable, and a failed station is replaced in minutes. The risk concentrates too: server or display-network failure can blank every position at once. Thin-client plants therefore need redundant servers, redundant display paths, and a drilled answer to the question operators will ask during the first total screen loss: what do we watch, and what do we do, while control continues underneath?

Hybrid designs are common and often sensible: full operator stations in the main control room, thin clients for remote viewing, engineering and management displays, and local panels at critical equipment that owe nothing to either.

### Servers: redundancy, roles and the patching problem

Supervisory servers carry alarm and event handling, historian collection, reporting, domain services and application hosting. Redundant server pairs with automatic failover are standard where loss of view or history is costly, but failover must be tested like controller transfer: an untested standby server is a second computer, not redundancy. Separate roles where practical, so that a reporting load or a failed update on one service cannot take alarm handling with it.

Patching and antivirus on OT computers follow OT rules, not office rules: tested updates, staged rollout, maintenance windows aligned with operations, and rollback images ready before starting. The alternative, never patching, converts a manageable maintenance task into an accumulating security and reliability debt. Either way, every supervisory computer needs a known-good image or rebuild procedure, configuration backups stored off the machine, and a recovery test that proves a rebuilt station returns to service with correct graphics, alarms and permissions.

### Virtualization in OT

Virtualizing supervisory servers consolidates hardware, simplifies snapshots and recovery, and makes redundant pairs easier to stage. It also concentrates risk: one host failure or one hypervisor patch can affect every virtual machine on it, and performance contention from a neighbouring workload can delay alarm and historian services. Sound OT virtualization keeps redundant partners on separate hosts, reserves resources for critical services, treats hypervisor patching as plant maintenance, and keeps time synchronization of virtual machines under explicit control, because a virtual clock that drifts or jumps corrupts trends and event order. Controllers and safety systems are a different matter; virtualizing basic control or safety functions requires vendor support and a safety case, not enthusiasm.

### One plant clock: NTP for most, PTP where physics demands

Every alarm, trend, batch record, protection event and security log carries a timestamp, and investigations assume those timestamps are comparable. They are comparable only if every device shares one disciplined time source. The practical design is a local time server, typically referenced to satellite navigation signals, distributing time inside the plant so that loss of internet or enterprise services does not stop plant clocks. Devices then synchronize by the protocol their accuracy class requires.

NTP, and its simplified client SNTP found in many controllers, delivers millisecond-class agreement on a healthy local network: low single-digit milliseconds against a good local source, degrading to tens of milliseconds with poor clients, congested paths or distant servers. That is entirely sufficient for operator displays, historian trends, batch records, alarm lists and security logs, where the underlying data already carries scan and polling delays of similar or larger size.

PTP, IEEE 1588, is a different mechanism: hardware timestamping at the network interface and switches that measure and correct their own transit delay deliver sub-microsecond to low-microsecond agreement, but only when the whole path supports it. PTP run through ordinary switches that do not participate degrades toward NTP-class results while still reporting itself locked. PTP earns its complexity where event order must be resolved inside a millisecond: protection sequence-of-events recording across relays, sampled values in substations, and tightly synchronized motion. Utility practice targets about 1 ms sequence-of-events resolution, and trusting the order of events stamped by different devices requires clocks agreeing well inside that millisecond, which NTP cannot promise.

### Clock drift, jumps and the historian

Unsynchronized device clocks can drift by seconds or more per month depending on oscillator quality, and the damage is subtle: cause appears after effect in the event list, batch phases misalign between units, and historian data from two systems cannot be merged. Worse than drift is the jump, when a device finally synchronizes and its clock steps, creating duplicated or missing intervals in trends and records. Configure synchronization to slew rather than step where the platform allows, alarm on loss of synchronization and on excessive offset, and monitor offset as a health value, not as a one-time commissioning check. Timestamp at the source where the device supports it, and record timestamp quality with the value, so later analysis knows which times were trustworthy.

## Practical guidance

1. Decide thick, thin or hybrid per position by failure consequence, and drill the total-screen-loss case before it happens.
2. Test server failover and station rebuilds on schedule; keep images, configuration backups and licence recovery procedures off the machines they protect.
3. Virtualize supervisory services with redundant partners on separate hosts, reserved resources and controlled virtual-machine time.
4. Install one local, satellite-referenced time source for the plant and distribute from it; do not let plant clocks depend on internet time.
5. Use NTP for displays, historians, alarms and logs; reserve PTP, with a fully PTP-aware network path, for protection sequence-of-events and sub-millisecond needs.
6. Alarm loss of synchronization and clock offset, prefer slewing over stepping, and store timestamp quality with historian data.

## Common mistakes

- Thin-client control rooms with a single server and a single display network, discovered during the first server failure.
- Redundant servers that have never failed over, with standby databases quietly out of date.
- Every device synchronizing to a different source, or to nothing, so event order across units is fiction.
- Buying PTP grandmasters while leaving ordinary switches in the path, then trusting microsecond claims the network cannot deliver.
- Virtual machines whose clocks drift or jump after host maintenance, corrupting trends and batch records.
- No tested rebuild procedure for operator stations, so a disk failure becomes a multi-day graphics reconstruction.

## Limits and open questions

- Time synchronization for safety systems, metering and regulated records may carry specific legal or standard requirements beyond this entry.
- Satellite time references have their own failure and interference modes; holdover behaviour during signal loss should be specified and tested.
- Cloud-hosted supervisory and historian services change failure and time-distribution analysis and need site-specific assessment.

## Sources

- Institute of Electrical and Electronics Engineers (IEEE), IEEE 1588 precision clock synchronization protocol for networked measurement and control systems. https://standards.ieee.org/ieee/1588/6825/
- Internet Engineering Task Force (IETF), RFC 5905, Network Time Protocol version 4. https://www.rfc-editor.org/rfc/rfc5905
- National Institute of Standards and Technology (NIST), SP 800-82 Rev. 3, Guide to Operational Technology (OT) Security, supervisory system architecture. https://csrc.nist.gov/pubs/sp/800/82/r3/final
