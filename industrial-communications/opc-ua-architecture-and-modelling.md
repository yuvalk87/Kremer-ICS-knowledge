# OPC UA Architecture and Information Modelling

- **Area:** communications
- **Scope:** Engineering practice for the OPC UA information model and address-space design: nodes and references, types and instances, namespaces, companion specifications, modelling conventions and backward compatibility, and Historical Access including aggregates, bounding values, modified values and data gaps. Deploying OPC UA security, certificates and user authentication is covered separately in [`opc-ua-security-in-practice.md`](opc-ua-security-in-practice.md); protocol selection is in [`protocol-comparison.md`](protocol-comparison.md).
- **Standard or source edition:** OPC Foundation, *OPC 11030: UA Modelling Best Practices*, a whitepaper rather than a formal specification (release 1.00.00 in 2020; version 1.03.03 was published on 2026-03-23, so use the current release), and *OPC Unified Architecture, Part 11: Historical Access* (OPC 10000-11), online reference edition as cited. The address-space model, services and information model it builds on are Parts 3, 4 and 5 of the same series; aggregates are defined in Part 13.
- **Last reviewed:** 2026-12-31
- **Confidence:** high for the modelling model and Historical Access concepts; medium for product-level support of companion specifications, history functions and aggregates, which varies by server implementation.
- **Reviewer:** Kremer ICS Academy

## Summary

OPC UA is more than a tag-reading protocol. A server exposes an address space: a graph of nodes connected by typed references, in which objects, variables, methods, object types, variable types, data types, reference types and views describe both the plant and the meaning of its data. That information model is the real interface contract between server and clients. When it is designed deliberately, with stable namespaces, consistent naming, companion-specification types where they exist, and history semantics that preserve timestamps, status and gaps, clients can browse, subscribe, trend and analyse without a side spreadsheet explaining every tag. When it is generated as a flat dump of controller addresses, OPC UA becomes Modbus with better marketing, and every integration project pays for the missing semantics again.

## Key concepts

### Nodes, references and the address space

Everything in an OPC UA server is a node with attributes, of which the NodeId, BrowseName and DisplayName matter most to integrators. The NodeId, qualified by a namespace, is the stable identity clients should store; the BrowseName is the machine-readable name used in browse paths; the DisplayName is for humans and may be localized. References connect nodes with defined meaning, for example an object organizing its components, a variable having properties, or an object having an event source. Because references are typed and can be browsed in both directions, a client can start at a plant area, walk to equipment, and from a measurement reach its engineering units, limits and alarm configuration, provided the model actually contains those relationships. Address-space design is therefore an engineering deliverable: decide the hierarchy, the reference types used, and which properties every measurement carries, before the server is configured.

### Types first, instances second

The model separates type definitions from instances. An object type defines the components an equipment instance will have; a variable type defines the structure and properties of a class of variables; data types define value structures, including enumerations and structured types; instance declarations inside a type state what is mandatory, optional, or a placeholder for repeated components. Modelling equipment as types, for example a pump type with motor state, run hours, suction and discharge pressure and a start method, and then instantiating it per physical pump, gives consistent browse paths, consistent client configuration and a place to add a property once for the whole fleet. The alternative, hand-building each instance, guarantees drift between supposedly identical equipment.

### Namespaces and companion specifications

Model elements are qualified by a namespace identified by a URI. The base OPC UA model, each companion specification and the vendor or plant model live in their own namespaces, and a node's identity is the combination of namespace and identifier. Companion specifications define standard types for a domain or device class so that clients can recognize, for example, a standard analyser, machine tool or energy-management structure instead of learning a new proprietary layout per vendor. Engineering practice is to prefer a published companion specification where one fits, extend it in a plant namespace rather than modifying it, and record the namespace URIs and model versions in the interface document. Renaming a namespace URI is not a cosmetic change: applications treat the same name under a new namespace as a completely different node.

### Naming and backward compatibility are contract rules

The OPC Foundation modelling whitepaper gives conventions that exist because clients are written against them: BrowseNames in upper camel case, object and variable type names suffixed with "Type", reference types named as verbs or "Has" phrases with an inverse name for asymmetric references, and uniqueness of type names within a namespace. It also warns against relying on case sensitivity for uniqueness, since servers may treat BrowseNames case-insensitively; properties named "Id" and "ID" on one type are a defect waiting for a client. The deeper point is backward compatibility. An information model is a contract: clients rely on its mandatory parts. Adding optional components is compatible; adding new mandatory components to an existing type, removing or adding enumeration values, changing structure fields, changing a variable's data type or redefining reference semantics breaks existing clients. Where a breaking change is unavoidable, the whitepaper's strategies apply: create a subtype or a new type, or move to a new namespace and accept that it is a new model.

### Historical Access: history as part of the model

Part 11 defines how historical data and historical events are represented in the address space and accessed. A historical data node is a variable or property whose past values can be read; a historical event node is an object or view whose past events can be read. A historian may be built into a server, stand alone collecting from other servers, or aggregate several underlying historians behind one address space. Requests specify a time domain and can ask for raw values, bounding values at the start and end of the interval, annotations, modified values, or processed values computed with aggregates such as minimum, maximum and average, whose exact behaviour Part 13 defines. Every stored value carries a timestamp and status, and the values returned for raw history should match what a subscription would have observed at that time. Source timestamp and server timestamp are distinct, and a history read is anchored on the source timestamp; a server that only historized one of them must say so rather than silently substituting.

Three history behaviours decide whether trend data can be trusted in an investigation. First, gaps: when collection is interrupted and data may have been lost, the historian reports the gap with a Bad_DataLost status instead of interpolating a plausible line. Second, modification: correcting a stored value, for example after a sensor fault or with laboratory results, is tracked with the original value, who changed it, and an audit event, rather than overwriting history invisibly. Third, event history: events carry fields defined by their event type hierarchy, the fields a historian stores for the event types it claims to support must be defined and tested, and event identity is preserved so alarm acknowledgement and later analysis refer to the same event. A historian that flattens all of this into value-only tables has discarded exactly the evidence needed after an incident. See also [`historian-data-quality.md`](../hmi-scada/historian-data-quality.md).

### Aggregation servers and model governance

Aggregation servers that republish several underlying servers under one address space are a common architecture pattern, including in an industrial DMZ. They concentrate modelling decisions: whether underlying namespaces and NodeIds are preserved or remapped, whether history is aggregated or only current values, and how status and timestamps survive the hop. Preserve source identity, timestamp and status through aggregation, document any remapping, and test that a bad-quality or stale value at the source is still visibly bad or stale at the client. Model governance then keeps the contract stable: version the plant information model, review changes against the compatibility rules, publish NodeSet files or equivalent exports under change control, and test new server versions against the clients that actually consume them.

## Practical guidance

1. Write the information model before configuring the server: hierarchy, types, mandatory properties per measurement (units, range, alarm limits where relevant), methods, events, and which nodes are historized.
2. Use companion-specification types where they exist; extend in a plant namespace; never edit a standard namespace locally.
3. Store NodeIds with namespace URIs in client configuration and interface documents, not browse paths alone and never display names.
4. Apply the naming conventions from the start, including the "Type" suffix and case-insensitive uniqueness, because renaming later is a breaking change.
5. Decide history semantics per node class: raw retention, aggregate support, bounding-value behaviour, annotation and modification policy, and who may write or correct history.
6. Test the failure cases with a real client: collection gap and Bad_DataLost reporting, bad and uncertain status in trends, source versus server timestamp, aggregate over an interval containing a gap, and a corrected value with its audit trail.
7. Version the model, keep exports under change control, and treat any mandatory-component, enumeration or structure change as a new model version with client regression tests.

## Common mistakes

- Exposing a flat list of controller tags with cryptic names and no types, units or relationships, then documenting the meaning in a spreadsheet that drifts.
- Modelling every equipment instance by hand so identical machines expose different structures.
- Inventing a proprietary model where a companion specification already defines the types clients expect.
- Renaming nodes, changing data types or adding mandatory components in a server update and breaking historian and dashboard clients silently.
- Storing history as values only, without status, source timestamp or gap indication, so trends look continuous through outages.
- Correcting historical values by overwriting them, with no original value, no author and no audit event.
- Aggregating through a gateway that remaps identities and drops quality, so the client cannot tell stale or bad data from live data.

## Limits and open questions

- This entry does not reproduce node-class attribute tables, service definitions or aggregate algorithms; use Parts 3, 4, 5, 11 and 13 of the OPC UA specification series.
- The modelling whitepaper is guidance, not a formal specification, and it is a living document; check the current release before starting a new model.
- Support for companion specifications, history update, annotations and specific aggregates varies by product; verify against the exact server and version in use.

## Sources

- OPC Foundation, *OPC 11030: UA Modelling Best Practices*, Release 1.00.00, 2020. https://newwebsite.opcfoundation.org/wp-content/uploads/2020/09/OPC-11030-Whitepaper-UA-Modeling-Best-Practices-1.00.00.pdf
- OPC Foundation, *OPC Unified Architecture, Part 11: Historical Access*. https://reference.opcfoundation.org/specs/OPC-10000-11/full
