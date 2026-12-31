# Smart Instrumentation and HART Diagnostics

- **Area:** control systems
- **Scope:** Smart field instruments (transmitters, valve positioners, analysers and similar devices) using HART communication, and the engineering use of their diagnostics in operations and maintenance. It does not replace vendor manuals, loop design, calibration procedures or safety validation.
- **Standard or source edition:** HART protocol maintained by FieldComm Group; WirelessHART standardized as IEC 62591; device status classification per NAMUR NE 107 and analogue fault signalling per NAMUR NE 43, where adopted by the site.
- **Last reviewed:** 2026-12-23
- **Confidence:** high for protocol concepts and diagnostic workflow; medium for device-specific diagnostic coverage, which varies strongly by model and firmware.
- **Reviewer:** Kremer ICS Academy

## Summary

A smart instrument measures, but it also reports on itself: configuration, secondary variables, sensor and electronics health, and events that explain why a measurement should or should not be trusted. HART (Highway Addressable Remote Transducer) carries that digital information on the same two wires as the conventional 4-20 mA signal, so a plant can gain diagnostics without rewiring loops. The value is only realized when diagnostics are routed to people who act on them, classified consistently, and distinguished from process alarms. This entry explains what HART provides, how to classify device status, and how to build a diagnostic workflow that reduces field trips and unplanned failures instead of generating ignored alerts.

## Key concepts

### HART on a 4-20 mA loop

In point-to-point mode the primary variable remains the analogue 4-20 mA current, used by the control system as before. A low-level digital signal, frequency-shift keying based on Bell 202 (1200 Hz and 2200 Hz), is superimposed on the loop current at 1200 bit/s. Because the digital signal averages to zero, it does not disturb the analogue measurement. Communication is master-slave: a host (handheld communicator, asset management system, or HART-capable I/O) polls the device. Two masters are permitted in the classic arrangement, typically a primary host and a secondary handheld.

The digital channel provides, among other things:

- **Dynamic variables:** primary variable (PV) plus secondary, tertiary and quaternary variables, for example mass flow, density and temperature from one Coriolis meter.
- **Loop current and percent of range,** allowing the digital value to be compared with the analogue signal actually reaching the controller.
- **Configuration:** tag, range (lower and upper range values), units, damping, transfer function, sensor type and serial numbers.
- **Device status and diagnostics:** malfunction, configuration changed, output saturated or fixed, primary variable out of limits, and device-specific findings such as sensor drift, plugged impulse line indications or valve travel deviation, depending on the device.

### Commands and device descriptions

HART commands fall into universal commands (supported by every device, such as reading the unique identifier and the primary variable), common-practice commands, and device-specific commands. A host needs a device description to interpret device-specific data and present parameters correctly: historically DD/EDD files, DTMs under FDT technology, and newer FDI packages. A missing or mismatched device description is a common reason a device appears to have "no diagnostics" in the host while a handheld shows them.

### Access paths

Diagnostics are useless if nobody can reach them. Typical paths are:

- **HART-capable analogue I/O** in a DCS or PLC, passing HART data to an asset management system (AMS) while control continues on 4-20 mA.
- **HART multiplexer** on conventional analogue I/O, polling devices for an asset system where the I/O itself is not HART-capable.
- **Handheld communicator** as secondary master for local configuration and diagnostics; useful for field work, not a substitute for central collection.
- **WirelessHART** (IEC 62591, part of HART 7): battery devices and adapters form a self-organizing, channel-hopping mesh in the 2.4 GHz band with AES-128 security, reporting through a gateway. It carries the same HART commands and device model, and is mainly used for monitoring and asset management rather than fast closed-loop control.


### NAMUR NE 43: analogue fault signalling

NE 43 defines how a transmitter signals failure through the analogue current itself, using fault currents outside the normal 4-20 mA band (with defined saturation limits inside the extended range). The control system must be configured to recognize those currents as bad quality, not as extreme process values. A loop that clamps or rescales the input so a fault current looks like a plausible measurement defeats the purpose.

### NAMUR NE 107: classifying device status

NE 107 maps the many vendor-specific diagnostics of a smart device into four standardized status signals, shown with standard symbols, so operations and maintenance see the same meaning regardless of brand:

- **Failure:** output signal invalid; the device or its sensor has failed. Act now; the measurement must not be used as valid.
- **Function check:** output temporarily invalid because work is in progress, for example calibration, simulation or maintenance mode. Expected and time-limited; it must clear when work ends.
- **Out of specification:** the device is operating outside its specified conditions (for example process or ambient limits), so measurement uncertainty is increased even though a value is produced.
- **Maintenance required:** output still valid, but wear reserve is nearly exhausted or a predictive diagnostic asks for planned attention.


### Diagnostics are not process alarms

A device diagnostic says something about the measurement chain; a process alarm says something about the process. Routing every diagnostic to the operator alarm list floods the console and teaches operators to ignore both. Route by consequence: failure of a measurement used for control, alarming or protection needs operator visibility as bad quality plus a maintenance work order; maintenance-required and out-of-specification states normally belong in the asset management system with prioritized tasks; function check belongs to the work process that caused it.

## Practical guidance

### Design and commissioning

1. **Specify diagnostics, not only accuracy.** In procurement, state required HART version, NE 43 fault behaviour and direction, NE 107 status reporting, required secondary variables and specific diagnostics (for example impulse-line blockage detection or valve signature capability) where the application justifies them.
2. **Engineer the loop for HART.** Confirm total loop resistance, power supply, barriers/isolators and I/O HART capability; test digital communication at commissioning, not only the 4-20 mA value.
3. **Load matching device descriptions** in handhelds and asset systems, and record device type, firmware and DD/FDI revision in the instrument database.
4. **Configure failure behaviour end to end.** Transmitter fault current, input card handling, controller bad-quality response, HMI indication and historian quality must agree. Test by simulating failure where procedures permit.

### Operations and maintenance workflow

1. **Collect centrally.** Poll devices through HART I/O or gateways into an asset management system; handheld-only diagnostics depend on someone already suspecting a problem.
2. **Classify and prioritize by NE 107** and by criticality of the loop. A maintenance-required status on a custody or protection measurement outranks the same status on an indication-only point.
3. **Turn diagnostics into work.** Each actionable status creates or updates a work order with the diagnostic text, device tag and required response time. Close the loop when the status clears, and record what was found.
4. **Review trends, not only events.** Sensor drift warnings, electronics temperature, valve travel deviation and repeated out-of-specification periods are predictive signals; review them on a defined cadence.
5. **Control configuration changes.** HART makes remote re-ranging and damping changes easy. Apply management of change, record before/after values, and use device write protection and host access control according to site OT security rules.
6. **Verify after maintenance.** Confirm the device is out of function check / fixed-output mode, configuration matches the loop file, digital and analogue values agree, and status is normal before returning the loop to service.



## Common mistakes

- Installing HART devices on non-HART I/O with no multiplexer or asset system, so diagnostics exist in the field and are never seen.
- Routing every device diagnostic to the operator alarm list, flooding the console until both diagnostics and process alarms are ignored.
- Missing or mismatched device descriptions (DD/EDD, DTM, FDI) in the host, so a device appears to have no diagnostics centrally while a handheld shows them.
- Leaving a device in function check or fixed-output mode after maintenance, so the loop returns to service on a simulated or frozen value.

## Limits and open questions

- Diagnostic coverage, accuracy of predictive functions and NE 107 mapping quality are device- and firmware-specific; verify against the exact model documentation.
- This entry does not cover Foundation Fieldbus, PROFIBUS PA, Ethernet-APL device integration in depth, or safety validation of diagnostics in safety instrumented functions, which requires the applicable functional-safety assessment.

## Sources

- FieldComm Group, HART technology and WirelessHART material, including "Expanding the Possibilities: WirelessHART". https://www.fieldcommgroup.org/sites/default/files/imce_files/technology/documents/WirelessHart_Expanding_Possibilities_bro_Rev3.3.pdf
- FieldComm Group, "From Temperature Measurement to Ethernet Field Assets" (HART-IP, device status and diagnostics). https://www.fieldcommgroup.org/posts/temperature-measurement-ethernet-field-assets
- NAMUR NE 107, "Self-Monitoring and Diagnosis of Field Devices", and NAMUR NE 43, "Standardisation of the Signal Level for the Failure Information of Digital Transmitters" (recommendations; status categories summarized, no text reproduced).
- Honeywell, "Field Device Manager" product information (NE 107 harmonization, EDDL device descriptions, HART host access paths). https://prod-edam.honeywell.com/content/dam/honeywell-edam/pmt/hps/products/pas/experion-pks/instrument-asset-management/EP03-480-530-Field-Device-Manager-Product-Information-Note.pdf
