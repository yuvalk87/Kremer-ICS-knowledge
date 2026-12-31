# HMI and SCADA

Operator-interface and supervisory-control design knowledge.

## Planned coverage

- ISA 101 HMI design
- Alarm philosophy and rationalization
- Screen hierarchy and navigation
- Trends, faceplates and abnormal-situation displays
- SCADA architecture and historian integration
- AI-generated HMI screens and human review
- Prompt-based SCADA views and their governance

The goal is one clear operational truth, even when different users need different views.

## Entries

- [`isa-101-hmi-design.md`](isa-101-hmi-design.md): operator-centered HMI design
- [`alarm-management.md`](alarm-management.md): ISA 18.2 alarm lifecycle and rationalization
- [`alarm-performance-metrics-and-audit.md`](alarm-performance-metrics-and-audit.md): alarm KPIs, bad-actor analysis, flood/chattering/stale diagnosis and audit
- [`historian-data-quality.md`](historian-data-quality.md): historian data quality, compression and trust
- [`operator-stations-servers-and-time-synchronization.md`](operator-stations-servers-and-time-synchronization.md): thin clients, server redundancy, OT virtualization, NTP versus PTP and one plant clock
- [`historian-architecture-and-security.md`](historian-architecture-and-security.md): boundaries, DMZ replication, permissions, backup and asset models
- [`unified-namespace-and-sparkplug.md`](unified-namespace-and-sparkplug.md): information models, MQTT Sparkplug and OT reality
- [`alarm-lifecycle-isa-18-2-implementation.md`](alarm-lifecycle-isa-18-2-implementation.md): alarm lifecycle implementation, ownership and operator trust
