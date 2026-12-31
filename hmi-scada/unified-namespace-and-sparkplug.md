# Unified Namespace and Sparkplug: Information Models, MQTT and OT Reality

- **Area:** HMI-SCADA
- **Scope:** The Unified Namespace (UNS) pattern for plant data, MQTT as its usual transport, and Eclipse Sparkplug as the standardised payload and session model on top of MQTT. It covers information-model design and governance, and where the pattern fits or does not fit operational technology (OT). It is not a product evaluation.
- **Standard or source edition:** Eclipse Sparkplug 3.0.0 specification (Eclipse Foundation, 2022), also published as ISO/IEC 20237:2023. UNS itself is an architectural pattern, not a standard; the UNS material cited here is a vendor webinar and is marked as a commercial secondary source.
- **Last reviewed:** 2026-12-31
- **Confidence:** high for Sparkplug's defined mechanisms; medium for UNS design guidance, which comes largely from vendor and practitioner literature rather than a neutral standard.
- **Reviewer:** Kremer ICS Academy

## Summary

A Unified Namespace is a governed, real-time, event-driven model of the plant — equipment, state, production context — published in one place so that applications subscribe to meaning instead of integrating point-to-point with every PLC, SCADA server and database. MQTT is the usual transport because publish/subscribe decouples producers from consumers. Sparkplug is what makes MQTT industrial-grade for this job: it standardises the topic namespace, a typed binary payload, and birth/death session state so a consumer always knows what exists, what its metrics mean, and whether the values are live or stale. The pattern is genuinely useful for operations data integration. It is not a control network, not a historian replacement, and not magic: without an information model and governance, a UNS is just a broker full of inconsistently named topics.

## Key concepts

### What a UNS is, and is not

In the UNS pattern, edge systems publish plant data into a shared namespace organised by meaning — typically site, area, line, equipment, then measurements and state — and any authorised consumer (MES, historian, dashboard, analytics, ERP integration) subscribes to what it needs. New consumers stop requiring new integrations with source systems, and new equipment publishes once for everyone.

Three boundaries keep the pattern honest:

- **It is an information layer, not a control layer.** Closed-loop control, safety functions and deterministic I/O stay in controllers and control networks. Commands through a UNS, where used at all, are supervisory, authenticated, authorised and interlocked in the receiving system — never a substitute for control logic.
- **It is current state and events, not the archive.** A broker holds retained last values and streams changes; long-term history, compression, quality handling and reporting belong to the historian (see [`historian-data-quality.md`](historian-data-quality.md)). UNS feeds historians; it does not replace them.
- **It is a model, not a protocol.** MQTT moves messages. The value is the agreed structure and semantics of what is published. Buying a broker is the smallest part of a UNS project.

### The information model is the project

Vendor UNS material — the HiveMQ webinar cited here is a commercial source and should be read as such — makes one point that survives neutral scrutiny: design the information model deliberately. That means deciding:

- **Physical context:** the equipment hierarchy (enterprise, site, area, work centre, equipment) that topics or payloads are organised by, aligned where possible with ISA-95 equipment hierarchy so MES and ERP conversations use the same structure.
- **Operational context:** work orders, batches, material lots, operator actions, downtime and quality events, modelled as first-class information rather than squeezed into tag names.
- **Payload semantics:** for each element, its definition, data type, engineering units, and quality or state representation. Standard payload approaches (Sparkplug metrics, OPC UA information models, or a documented JSON schema) beat per-device improvisation.
- **Governance:** who may publish what, naming rules, versioning, and how the model changes. The honest choice is between a centrally defined, strongly typed model that can be governed, and bottom-up discovery that starts fast and becomes ungovernable. Most plants need central definition with a pragmatic onboarding path for new equipment.

A UNS without this work reproduces the classic tag-list problem at higher speed: inconsistent names, unknown units, no context, and consumers reverse-engineering meaning per source.

### MQTT: the transport, with OT constraints

MQTT publish/subscribe fits the pattern because producers do not need to know consumers, report-by-exception traffic is efficient, and brokers can be clustered and bridged between plant, DMZ and enterprise or cloud tiers. OT constraints still apply: brokers are servers that must be patched, authenticated, authorised per topic, encrypted in transit, monitored and backed up; topic-level access control decides who may publish commands versus telemetry; and bridging a broker across the OT boundary is a conduit that needs the same engineering as any other boundary crossing. Retained messages and last-known values must be presented with their age and quality, or a dashboard will display a dead line as a healthy one.

### Sparkplug: the standardised layer on MQTT

Sparkplug, maintained by the Eclipse Foundation, removes the choices MQTT leaves open. Version 3.0.0 (2022) clarified ambiguities in the earlier 2.2 specification, stated normative requirements explicitly, and added a Technology Compatibility Kit for validating implementations. Its defined mechanisms include:

- **Fixed topic namespace:** `spBv1.0/<group_id>/<message_type>/<edge_node_id>[/<device_id>]`, where the group is typically a site or area, the edge node is the gateway or controller holding the MQTT connection, and devices sit behind it. The equipment hierarchy lives in metric names inside the payload, not in ever-deepening topic trees.
- **Typed payload:** metrics are published with name, data type and value in a Protocol Buffers encoding, so consumers do not guess types or parse ad-hoc text.
- **Birth and death certificates:** on connecting, an edge node publishes NBIRTH listing every node metric, then DBIRTH for each device; data messages (NDATA/DDATA) then carry changes only. The node death message (NDEATH) is delivered through the MQTT last-will mechanism, and a device death message (DDEATH) is published by the still-connected edge node when a device becomes unavailable; both tell consumers that values are stale. A primary host application publishes its own STATE so edge nodes know whether the host is listening.
- **Session discipline:** sequence numbers and birth/death sequence tracking let consumers detect missed messages and request a rebirth — a fresh full state — instead of silently drifting from reality.

The result is state awareness that plain MQTT lacks: a SCADA or UNS consumer can discover what exists, trust the types, and know the moment data stops being live. The limits are equally defined: Sparkplug models metrics and state, not rich equipment semantics, batch context or engineering metadata; that context must come from the UNS information model around it. Implementations also differ by version — the 3.0 STATE message changed topic and payload versus 2.2 — so edge and host versions must be checked as a pair.

### UNS, Sparkplug and OPC UA: complements, not religions

OPC UA provides modelled, browsable address spaces with security profiles and historical access, strong inside the plant and between control systems (see [`../industrial-communications/opc-ua-security-in-practice.md`](../industrial-communications/opc-ua-security-in-practice.md)). MQTT with Sparkplug provides efficient, decoupled distribution of state and events across tiers and sites. A common architecture uses OPC UA for collection and control-adjacent integration, Sparkplug-based MQTT for the UNS distribution layer, and the historian for record.

## Practical guidance

1. **Model first, broker second.** Define hierarchy, naming, payload semantics and governance before connecting equipment; pilot on one line with the model enforced.
2. **Place brokers by boundary:** plant broker in operations, bridged through the DMZ to enterprise or cloud consumers, with per-topic authentication and authorisation and no inbound command path by default.
3. **Use Sparkplug where state awareness matters** — edge-to-host telemetry that consumers must trust as live or stale — and verify edge and host implement compatible versions.
4. **Publish context, not only values:** equipment state, batch or work-order identity, units and quality travel with the data or are resolvable from the model.
5. **Feed the historian from the UNS** (or in parallel) for record, reporting and investigation; do not query retained broker values as history.
6. **Engineer failure:** broker clustering, edge store-and-forward behaviour, rebirth handling, and dashboards that visibly age stale data.
7. **Govern onboarding:** new equipment publishes through templates and review, or the namespace decays into the tag-list problem it was meant to solve.

## Common mistakes

- Declaring a UNS because a broker is installed, with no information model or naming governance.
- Letting every integrator invent topic structures and payload formats per machine.
- Treating retained last values as live data, with no birth/death or timestamp discipline.
- Routing control or safety-relevant commands through the UNS without authentication, authorisation and interlocks in the receiving system.
- Bridging brokers across the OT boundary as a data convenience, creating an unmonitored conduit into the plant.
- Replacing the historian with broker persistence, then discovering there is no defensible history, quality record or aggregate reporting.
- Mixing Sparkplug 2.2 and 3.0 edge and host implementations and debugging the STATE mismatch in production.

## Limits and open questions

- UNS has no neutral standard; definitions and design guidance come from vendors and practitioners, including the commercial HiveMQ source cited here. Treat UNS claims as architecture opinion, and Sparkplug claims against the Eclipse specification.
- Sparkplug's specification and TCK define interoperability for its scope; asset semantics, batch context and enterprise integration remain site modelling work.
- Broker scaling, bridging and security features are product-specific; this entry makes no product recommendation.
- Where deterministic control, safety or regulatory records are concerned, UNS and MQTT are supporting layers, not the system of record.

## Sources

- Eclipse Foundation, *Sparkplug 3.0.0* release (specification and Technology Compatibility Kit), 2022. https://projects.eclipse.org/projects/iot.sparkplug/releases/3.0.0/plan
- HiveMQ, *Designing an Information Model for Your Unified Namespace* (vendor webinar; commercial secondary source). https://www.hivemq.com/static/webinars/designing-an-information-model-for-your-unified-namespace.pdf
