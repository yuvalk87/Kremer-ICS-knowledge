# PROFIBUS Commissioning and Migration to PROFINET

- **Area:** communications
- **Scope:** Engineering practice for commissioning, acceptance testing and troubleshooting PROFIBUS DP and PA installations, and for migrating PROFIBUS segments toward PROFINET without discarding a working installed base: installation quality, termination, address and configuration verification, diagnostic telegrams and signal measurement, acceptance documentation, and proxy-based migration. PROFINET design itself is covered in [`profinet-design-diagnostics-and-security.md`](profinet-design-diagnostics-and-security.md); Ethernet-APL as the longer-term field-level direction is in [`ethernet-apl-and-foundation-fieldbus.md`](ethernet-apl-and-foundation-fieldbus.md).
- **Standard or source edition:** PROFIBUS Nutzerorganisation / PI, *PROFIBUS Commissioning Guideline*, Version 1.0.9, Order No. 8.032, May 2015, and PI PROFIBUS technology pages, as cited. The guideline assumes PROFIBUS planning and assembly knowledge and experience with PROFIBUS systems; it supports commissioning and service personnel and does not replace device documentation or site safety rules.
- **Last reviewed:** 2026-12-31
- **Confidence:** high for commissioning, acceptance and diagnostic practice; medium for migration sequencing, which depends on controller, device and shutdown constraints at each site.
- **Reviewer:** Kremer ICS Academy

## Summary

PROFIBUS remains deeply installed in factory and process automation, and most PROFIBUS problems in operating plants are not protocol problems. They are installation problems that were never measured: wrong or missing termination, damaged or misrouted cable, duplicate addresses, undocumented topology changes and diagnostics nobody reads. The PI commissioning guideline exists to close exactly that gap, with visual inspection, acceptance measurements and a staged commissioning sequence that proves the physical layer before blaming configuration or devices. The same discipline decides migration quality. Moving to PROFINET, usually stepwise through proxy technology that keeps PROFIBUS PA segments and DP devices working behind a PROFINET interface, succeeds when the existing segments are first brought to a known, measured state; migrating an undocumented, marginal segment just relocates its faults behind a gateway.

## Key concepts

### DP and PA: one protocol, two physical layers

PROFIBUS uses a single, standardized, application-independent communication protocol, PROFIBUS DP, across factory automation, process automation, motion control and safety-related tasks, standardized in IEC 61158. DP connects controllers to decentralized I/O and intelligent devices such as drives, typically over RS-485 copper or optical fibre, with station addresses 0 to 125 (126 addresses in total, including masters; 126 and 127 are reserved) and at most 32 stations on one RS-485 segment, repeaters joining segments. PROFIBUS PA adds the process-automation profile and the Manchester-encoded, bus-powered physical layer of IEC 61158-2, often called MBP: power and data on a shielded two-wire cable, intrinsically safe design for hazardous environments, and configuration over the bus. PA segments connect upward through a coupler or linking device to DP, or through proxy technology directly to PROFINET, while the controller itself may connect to PROFINET as the system bus. The PA device profile standardizes device behaviour, including device exchange, in which a replacement device takes over the role of its predecessor, with newer profile versions allowing new devices to adopt predecessor functionality temporarily.

### Installation quality is the commissioning input

The guideline separates assembly acceptance from commissioning for a reason: a segment should be proven as installed before it is energized and configured. Visual inspection covers copper and fibre cable routing, separation from power cables, shielding and earthing practice, connector assembly and labelling. Acceptance measurements then verify the RS-485 cabling, the MBP (PA) segment and optical fibre, including attenuation measurement and, where appropriate, OTDR measurement for fibre. Termination is the classic single point of failure: terminators belong only at the segment ends, a maximum of two terminations per segment, with supply voltage present for the terminators, whether they are switched in connectors, built into devices or provided by a separate active terminator. Too many terminators and a missing terminator both produce reflections that overlay telegrams, and both are visible in signal measurements long before they are obvious from device diagnostics. Resistance measurements per segment, performed in the guideline's staged steps with terminators disconnected and reconnected as specified, catch shorts, crossed wires and termination errors while the segment is still de-energized and safe to work on.

### Staged commissioning and acceptance

Commissioning follows a sequence rather than a single switch-on: bus test, system configuration, verification of station addresses, commissioning stations one by one, testing signal inputs, testing signal outputs, and finally creating the acceptance checklist. Each stage has a purpose. Address verification before stations are brought online prevents duplicate-address faults that masquerade as intermittent device failures. Bringing stations up individually localizes configuration and device-description mismatches to the station that introduced them. Input and output testing proves the engineering mapping against the physical plant, which no bus diagnostic can do. The acceptance checklist, with the visual-inspection and measurement records, becomes the baseline for the segment's life: future troubleshooting compares against it, and future migration design trusts it. A segment accepted without records will be re-measured under time pressure during its first serious fault, or worse, modified without anyone knowing its original state.

### Diagnostics: statistics, telegrams and waveforms

PROFIBUS diagnostics work at three levels. Communication statistics and handheld test devices give a first view: which stations are present, error and retry behaviour, and signal quality indications. The diagnostic telegram carries structured device diagnostics from stations to the master, covering device, module and channel faults, and its value depends on the master and engineering system mapping it into alarms and maintenance workflow with station identity and location, exactly as with any other fieldbus. Oscilloscope measurement is the physical-layer court of last resort: ideal RS-485 and MBP waveforms are documented, and characteristic distortions identify cable that is too long, stations not connected, excessive or missing termination, and potential shifts between stations. Fibre segments use attenuation and OTDR measurements instead. The practical rule is to diagnose in order: statistics to localize, diagnostic telegrams to identify, waveform or fibre measurement to prove. Replacing devices at random because a station drops out occasionally is how plants accumulate a shelf of healthy spares and one still-faulty segment.

### Migration to PROFINET: proxy first, replacement by plan

PI's migration architecture is deliberately stepwise. Proxy technology integrates existing plant sections into PROFINET: a proxy represents the PROFIBUS devices behind it as structured PROFINET devices, so PA segments, with their bus power, intrinsic safety and long distances, continue unchanged while the system bus becomes PROFINET. Remote I/O and motor control centres that were on DP are common early candidates for direct PROFINET connection, while PA field instrumentation typically stays behind a proxy until device replacement, turnaround scope or Ethernet-APL design justifies changing the field level itself. FDI provides uniform device integration across the old and new segments, so asset-management and configuration workflows do not split in two during the transition. Migration design therefore answers, per segment: proxy or direct replacement, controller and engineering-system support, device-description and profile compatibility, diagnostic mapping into the new system, network segmentation and security for the new Ethernet level, spares strategy for the remaining PROFIBUS population, and the shutdown windows in which each step can be executed and rolled back. See [`profinet-design-diagnostics-and-security.md`](profinet-design-diagnostics-and-security.md) for the PROFINET-side design duties that arrive with the proxy.

## Practical guidance

1. Before commissioning or migration, assemble the segment dossier: topology drawing, cable types and lengths, station list with addresses, device descriptions and profile versions, termination locations, and previous acceptance records if they exist.
2. Perform visual inspection and acceptance measurements per segment, RS-485, MBP and fibre as applicable, and record results against the guideline checklists before energizing stations.
3. Verify termination explicitly: only at segment ends, maximum two per segment, supply voltage present, and active terminators documented where used.
4. Commission in stages: bus test, configuration, address verification, stations individually, then input and output testing against the physical plant, closing with a signed acceptance checklist.
5. Map diagnostic telegrams into HMI and maintenance workflow with station name and location, baseline normal error statistics, and review recurring diagnostics as early warnings.
6. Keep handheld test equipment and oscilloscope measurement competence available for the installed base; budget for it in the migration plan instead of assuming PROFIBUS skills can be retired at proxy installation.
7. Migrate stepwise: bring each segment to a measured, documented state first, integrate through proxy technology where the field level stays, replace directly only where lifecycle or performance justifies it, and define rollback for every cutover.

## Common mistakes

- Energizing a segment and debugging configuration for days when acceptance measurement would have shown a termination or cabling fault in an hour.
- Leaving terminators switched on at intermediate stations, or removing an end terminator during maintenance and never restoring it.
- Duplicate station addresses after device replacement, diagnosed as an intermittent device failure.
- Ignoring diagnostic telegrams and error statistics until a station fails outright, losing the early-warning value of the protocol.
- Replacing healthy devices repeatedly instead of measuring signal quality and waveforms on the segment.
- Migrating an undocumented, marginal segment behind a PROFINET proxy and inheriting its faults with worse visibility.
- Retiring PROFIBUS test equipment, spares and skills while PA segments behind proxies still carry production.
- Accepting a segment, or a migration step, without records that the next engineer can compare against.

## Limits and open questions

- This entry does not reproduce the guideline's checklists, resistance-measurement steps, waveform references or fibre attenuation limits; use the cited guideline and device documentation.
- The commissioning guideline edition cited is from 2015; check PI for newer editions and for current profile versions before design or acceptance work.
- Migration sequencing, proxy capability and profile support vary by controller and device generation; verify against the exact installed versions and test diagnostic mapping before cutover.

## Sources

- PROFIBUS Nutzerorganisation / PI, *PROFIBUS Commissioning Guideline*, Version 1.0.9, Order No. 8.032, May 2015. https://www.profibus-profinet.com/images/Dokumenty/PROFIBUS/19704_Guideline_Commissioning_8032_V109_May15.pdf
- PROFIBUS and PROFINET International, *PI Technology: PROFIBUS*. https://www.profibus.com/technologies/profibus
