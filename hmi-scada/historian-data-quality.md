# Historian Data Quality: Quality Flags, Compression and Time

- **Area:** HMI-SCADA
- **Scope:** Process historians collecting time-series data from DCS, PLC and SCADA systems, and the use of that data for operations review, reporting, investigations and analytics. It supports data-engineering decisions; it does not replace vendor configuration manuals, regulatory record requirements or site data-governance rules.
- **Standard or source edition:** ISA-95 / IEC 62264 functional levels for system context; OPC UA status codes (OPC 10000-4) and classic OPC quality for value quality semantics; historian vendor documentation for exception and compression behaviour.
- **Last reviewed:** 2026-12-23
- **Confidence:** high for quality, time and compression concepts; medium for vendor-specific settings and defaults, which must be verified per product and version.
- **Reviewer:** Kremer ICS Academy

## Summary

A historian does not store the process; it stores a reduced, time-stamped representation of what the control system reported, filtered by scan class, exception deadband and compression, and annotated with quality. Most "historian problems" in investigations and analytics are actually quality problems: bad values averaged as if real, flat lines that are really lost communication, spikes removed by compression, or clocks that disagree so cause and effect appear reversed. This entry explains the minimum data model — value, timestamp, quality, engineering units and tag context — and how to configure collection so the archive remains defensible for operations, reporting and engineering analysis.

## Key concepts

### Where the historian sits

In ISA-95 terms, control and supervision operate at Levels 1-2, manufacturing operations management at Level 3, and business planning at Level 4. Historians typically collect from Level 2 systems and serve Level 3 users and applications, with replicated or aggregated data passed upward. That position makes the historian a boundary system: collection must not burden control networks, and access from higher levels must follow site OT security architecture.

### The minimum record: value, time, quality

Every stored point should carry at least:

- **Value** in defined engineering units, with known range and scaling.
- **Timestamp** from a defined clock, ideally the source timestamp, with a known time zone convention (store in UTC, display in local time).
- **Quality / status** stating whether the value may be used, used with caution, or must not be used.
- **Tag context:** description, equipment hierarchy, units, limits and data source, maintained as metadata rather than tribal knowledge.

OPC UA formalizes this: a data value carries a StatusCode whose severity distinguishes **Good** (result may be used), **Uncertain** (result might not be suitable for some purposes; use with care) and **Bad** (result cannot be used). Sub-codes add meaning, for example last usable value after communication failure, substitute value entered manually, initial value, or local override. Classic OPC DA quality uses the same Good / Uncertain / Bad idea with sub-status and limit flags. Whatever the protocol, the rule for consumers is identical: quality is part of the measurement, and calculations, averages, KPIs and models must respect it.

### Exception reporting and compression

Historians stay affordable by discarding data under a defined rule. Two filters are typical:

1. **Exception (deadband) filtering at the collector/interface.** A new value is forwarded only if it differs from the last reported value by more than a configured deadband, or when a maximum time between reports expires. Values inside the deadband never reach the archive.
2. **Compression at the archive.** Many historians use a swinging-door type algorithm: a point is stored only when a straight line from the last stored point would misrepresent intermediate values by more than a configured compression deviation. The trend is later reconstructed by interpolation within that tolerance.

The combined effect is a bounded representation error, roughly the sum of exception and compression deviations, plus the effect of scan interval. Settings are therefore engineering decisions per tag class, not global defaults: a wide deadband on a fast pressure signal deletes exactly the spike an investigation later needs, while storing every noise wiggle of a slow temperature wastes archive and obscures trends. Discrete states, trip and event signals, counters and totalizers, and values feeding regulatory or custody calculations generally need no compression, or a specifically justified setting, and state changes must be captured on change rather than by slow polling.

### Scan, polling and report-by-exception

Collection is either polled at a scan interval or driven by change from the source. The scan must be fast enough for the signal dynamics and the intended use: a one-minute scan cannot reconstruct a ten-second pressure excursion, no matter how good the compression settings are. Conversely, scanning thousands of slow tags every second loads controllers, networks and interfaces for no information gain. Define scan classes by signal type and purpose, and record them in the tag database.

### Time synchronization

Sequence-of-events analysis, batch records and cross-system correlation all assume one clock. Controllers, HMI/SCADA servers, historian collectors, MES and laboratory systems must synchronize to a common, monitored time source. Decide and document: source versus collector timestamping, UTC storage, daylight-saving handling in displays and reports, and behaviour when a source clock drifts or jumps. A historian that silently accepts future timestamps or out-of-order data will produce trends that cannot be trusted in an investigation.





## Practical guidance

1. **Classify tags by purpose:** protection/event, regulatory or custody, control performance, operations review, analytics. Set scan, exception, compression, retention and quality handling per class.
2. **Preserve quality end to end.** Map source quality (for example OPC Good/Uncertain/Bad and sub-status) into the historian without flattening it, and require reports and analytics to filter or flag non-good data explicitly.
3. **Set deadbands from instrument performance and use.** A deadband smaller than measurement noise stores noise; a deadband larger than the change that matters deletes evidence. Document the basis per tag class.
4. **Protect fast and critical signals.** Short scan or on-change collection, minimal or no compression, and verified capture of state changes for trips, alarms and sequence-of-events points.
5. **Synchronize and monitor time.** One time source, drift alarms, UTC storage, and a written convention for displays and reports.
6. **Engineer buffering and recovery.** Size store-and-forward for credible outages; test backfill; make unrecovered gaps visible in trends and reports.
7. **Maintain metadata.** Units, range, description, hierarchy and source for every tag; review after MOC, device swaps and range changes. A correct value with wrong units is wrong data.
8. **Validate with known signals.** At commissioning and after major changes, inject or simulate steps, ramps, bad quality and communication loss, and confirm what the archive and reports actually show.
9. **Govern changes.** Scan, deadband, compression, scaling and retention changes go through management of change; record before/after settings so historical data can be interpreted in context.
10. **Audit data quality routinely.** Report percent good quality, stale tags, gap duration, collector outages and tags with excessive point counts. Assign owners and review trends.

## Common mistakes

- Averaging bad, substituted or last-known values as if they were live measurements.
- Interpreting a flat trend as a stable process when it is a dead collector, a frozen value or an oversized deadband; check quality and update time first.
- Applying one global compression setting to every tag, including trips, counters and regulatory values.
- Polling fast signals slowly, then blaming compression for missing excursions.
- Mixing local time, UTC and daylight-saving shifts between systems, so events appear in the wrong order.
- Drawing interpolated lines across outages and presenting them as measured behaviour.
- Changing range, units or scaling in the control system without updating historian metadata and reports.

## Limits and open questions

- Exception and compression algorithms, quality mapping and retrieval functions differ between historian products; verify behaviour in the exact vendor version in use.
- This entry does not cover validated/GMP electronic records, cybersecurity architecture for historian replication, or advanced analytics methods; each needs its dedicated standard and site procedure.
- Retention periods and regulatory reporting rules are jurisdiction- and industry-specific and are not prescribed here.

## Sources

- International Society of Automation (ISA), "ISA-95 Standards for Enterprise-Control System Integration" (functional levels). https://www.isa.org/standards/isa-95-series-of-standards
- OPC Foundation, "OPC Unified Architecture — Part 4: Services", section 7.38 StatusCode (Good / Uncertain / Bad severity and historian bits). https://reference.opcfoundation.org/specs/OPC-10000-4/7.38
- OPC Foundation, "ISA-95 — OPC Unified Architecture Common Object Model" (levels and time frames). https://reference.opcfoundation.org/specs/OPC-10030/4.2.3
- Canary Labs, "Understanding Quality Codes" (classic OPC quality, sub-status and limit flags as stored by a historian). https://helpcenter.canarylabs.com/t/g9y8gfh/understanding-quality-codes-version-24
