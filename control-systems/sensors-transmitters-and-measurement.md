# Sensors, Transmitters and Process Measurement

- **Area:** control systems
- **Scope:** Selection, installation and verification of process measurements used for regulatory control: pressure, flow, level, temperature, pH and analysers. Supports control decisions; it does not replace instrument datasheets, hazardous-area rules or site standards.
- **Standard or source edition:** No single governing standard; terminology follows common process-control practice and the sources cited below.
- **Last reviewed:** 2026-12-23
- **Confidence:** high
- **Reviewer:** Kremer ICS Academy

## Summary

A controller can only be as good as its measurement. In practice, measurement error often comes not from transmitter calibration alone but from the primary element, its installation and its configuration; check the whole chain before assuming the transmitter is at fault. This entry treats measurement as a chain (process connection, sensor, transmitter, signal, scaling, filtering) and gives checks for each link before anyone blames tuning.

## Key concepts

### Accuracy, precision, repeatability, sensitivity

- **Accuracy** is closeness to the true value, including systematic error. Distinguish steady-state accuracy from dynamic accuracy when the value keeps moving.
- **Precision / repeatability** is scatter between repeated readings. A precise but inaccurate instrument is consistently wrong, which is dangerous because the trend looks trustworthy.
- **Sensitivity and resolution** describe the smallest change the chain can detect and report. Resolution lost to an oversized range or coarse scaling cannot be recovered in software.
- Accuracy quoted as percent of full scale grows, as percent of reading, when the operating point sits low in the span. Range selection is an accuracy decision, not only a safety margin.

### The measurement chain

Process tap or probe, impulse lines or thermowell, sensor, transmitter electronics, damping and diagnostics, transmission (4-20 mA, HART, fieldbus, wireless), input card scaling and engineering units, then filtering and historian compression. Every link adds error, lag or both. Sensor dynamics matter: a thermowell, a coated probe or a long sample line can dominate the loop lag and dead time.

### Typical measurements and their failure shapes

- **Pressure / differential pressure:** impulse-line plugging, pockets, leaks, wrong reference leg, density assumptions in level service, diaphragm seal temperature effects.
- **Flow:** primary-element installation (straight runs, orientation), density and viscosity compensation, pulsation, low-flow cut-off hiding real flow, square-root extraction applied twice or not at all.
- **Level:** reference-leg and density errors, coating or foam for non-contact technologies, stilling-well lag, interface confusion.
- **Temperature:** insufficient immersion, poor thermowell contact, conduction error, wrong RTD coefficient or thermocouple type, extension-wire errors.
- **pH and analysers:** electrode ageing and coating, reference junction problems, sample-system lag and conditioning, calibration drift between lab checks. Analyser dead time often makes feedback alone weak; see cascade and inferential options in [advanced-regulatory-control.md](advanced-regulatory-control.md).
- **Inferred properties:** a calculated variable (for example density-compensated level or a soft sensor) inherits every input error plus model error. Label it as inferred, monitor its inputs, and define fallback behaviour.

## Practical guidance

### Selecting a measurement for control

1. Define the control need first: required accuracy at the operating point, required speed relative to process lag and dead time, range including start-up and upset, and what happens on failure (fail high, low or hold, and who detects it).
2. Choose technology for the actual fluid and conditions: coating, corrosion, solids, temperature, pressure, hazardous area, maintenance access. A technology that is excellent in clean service can be unusable in coating service.
3. Size the range so normal operation sits in a useful part of the span, with headroom for upsets. Check accuracy and resolution at minimum controllable flow or level, not only at design point.
4. Budget the dynamics: sensor lag, thermowell lag, transmitter damping, update rate and filtering together must stay small compared with process lag, or be counted honestly in the loop model.
5. Specify diagnostics and proof testing where the measurement protects equipment or quality: NAMUR NE 107 status, deviation alarms between redundant sensors, and calibration or verification intervals based on observed drift.

### Installation and configuration checks

- Impulse lines: slope, venting and draining, no pockets, heat tracing where needed, manifold operation understood by technicians.
- Thermowells: immersion length, tip contact, wake-frequency and mechanical integrity where relevant, sensor spring loading.
- Flow elements: upstream and downstream straight runs, gasket protrusion, orientation, grounding and electrode condition for magnetic meters.
- Configuration: units, range, square-root location, damping value, RTD or thermocouple type, compensation inputs, failure direction, and scaling at the input card matching the transmitter exactly.
- Compare against an independent indication after commissioning and after maintenance. A loop that was "calibrated" can still read wrong because the process connection is blocked.

### Verification instead of blind recalibration

Modern transmitters drift slowly; unnecessary adjustment introduces error. Verify the whole measurement system (primary element, installation, configuration, loop) and adjust only on evidence. Trend deviation between redundant measurements and lab samples to set intervals from data.

## Common mistakes

- Buying accuracy on the datasheet and losing it to installation: blocked taps, short immersion, wrong reference leg.
- Oversizing the range "for safety" and then controlling in the bottom few percent of span.
- Heavy damping to calm the trend, converting a fast measurement into added dead time and hiding real fluctuations, including safety-relevant ones.
- Square-root extraction in both transmitter and control system, or in neither.
- Treating an inferred or analyser value as if it were a fast, direct measurement.
- Recalibrating on schedule while never checking the primary element.

## Limits and open questions

- Technology-specific selection (radar versus DP level, Coriolis versus magnetic flow) needs fluid data and vendor sizing; this entry gives the decision frame, not the answer.
- Safety-instrumented measurements follow IEC 61511 proof-test and failure-rate requirements, outside this entry.

## Sources

- Control Global, "Input accuracy and precision issues: Common measurement errors and solutions". https://www.controlglobal.com/control-talk-column/article/55342415/input-accuracy-and-precision-issues-common-measurement-errors-and-solutions
- Control Global, "Ensuring data integrity in process control: the critical role of signal filtering and damping". https://www.controlglobal.com/control-talk-column/article/55327625/ensuring-data-integrity-in-process-control-the-critical-role-of-signal-filtering-and-damping
- International Society of Automation (ISA), *Tuning of Industrial Control Systems*, third edition (measurement and loop dynamics context). https://www.isa.org/book/tuning-of-industrial-control-systems-third-edition
