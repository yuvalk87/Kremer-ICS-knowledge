# Glossary

Technical terms for control systems, OT and industrial cybersecurity. English only.

| Term | Meaning |
| --- | --- |
| AIC triad | OT priority shorthand: availability and integrity before confidentiality, with safety above all three |
| Alarm rationalization | Reviewing alarms for purpose, priority, operator response and validity |
| Asset inventory | Maintained record of OT hardware, software, firmware and connections |
| Batch | Quantity of material produced in one execution of a recipe (ISA 88) |
| Bumpless transfer | Controller or output changeover designed to avoid a step disturbance to the process |
| Bypass / override | Authorized, documented, time-limited defeat or forcing of a function |
| Cause and effect chart | Matrix linking initiating causes to automatic actions, used to specify and test interlocks |
| Common-cause failure | Failure of redundant elements from a shared cause, such as power, network, software or environment |
| Conduit | Controlled communication path between security zones (IEC 62443) |
| Control loop | Sensor, controller and final element working to keep a process variable at its setpoint |
| Control network | Network carrying controller-to-controller, controller-to-I/O or safety-related control traffic, often with deterministic timing and high-availability requirements |
| Dead time | Delay between a controller output change and the first measurable process response |
| Device Level Ring (DLR) | EtherNet/IP ring topology for device-level network resilience |
| Distributed control system (DCS) | Control system architecture commonly used in process plants |
| Engineering workstation | Hardened computer used to configure controllers, HMI, safety systems or network devices |
| Execution control chart (ECC) | State machine inside an IEC 61499 basic function block that invokes algorithms on events |
| Extended OT (xOT) | Vendor framing for systems beyond labelled OT that can still affect physical operations; use as a scoping lens, not a standard |
| Factory acceptance test (FAT) | Testing of a system at the supplier or integrator site before shipment |
| Fault Tolerant Ethernet (FTE) | Honeywell redundant Ethernet architecture for Experion control communication |
| Final element | Device that manipulates the process, typically a control valve or motor drive |
| Function block | Reusable software unit implementing a control or logic function |
| GEMMA | Operating-mode framework describing production, stop and fault states of a machine or process |
| HART | Highway Addressable Remote Transducer protocol: digital communication superimposed on a 4-20 mA signal |
| High availability | Design property that keeps a function operating through defined component failures, within stated limits |
| Historian | System that records and retrieves process and event history |
| Hot standby | Redundant controller or server synchronized and ready to take over without a cold start |
| HSR | High-availability Seamless Redundancy, IEC 62439-3 ring protocol with duplicate frames and zero recovery time for a single failure |
| Human-machine interface (HMI) | Interface through which an operator monitors and controls a process |
| Industrial DMZ (IDMZ) | Buffer zone (Purdue Level 3.5) where IT/OT services terminate instead of passing through |
| Interlock | Logic that prevents an action or forces a safe action when conditions are not met |
| Jump host | Hardened intermediate system in a DMZ from which approved remote work is done |
| Layer of protection analysis (LOPA) | Semi-quantitative method for allocating risk reduction to independent protection layers |
| Lifecycle state | Manufacturer-defined support stage for a product or component, verified per exact item and date |
| Limited-variability language (LVL) | Restricted programming language subset used to reduce failure probability, e.g. in safety software |
| Management of change (MOC) | Formal process for reviewing, approving and documenting changes |
| Media Redundancy Protocol (MRP) | IEC 62439-2 ring redundancy protocol with defined recovery-time classes |
| Operational technology (OT) | Hardware and software that monitor or control physical processes |
| Operator station | Workstation used by operators to monitor and control a process through HMI displays, alarms and trends |
| P&ID | Piping and instrumentation diagram |
| PC-based control | Control architecture where runtime, engineering and often HMI, motion or safety functions run on industrial PC platforms |
| Precision Time Protocol (PTP) | IEEE 1588 time synchronization protocol for sub-microsecond to microsecond-class alignment when designed correctly |
| Process grace time | Time a process can tolerate loss or degradation of control, visibility or communication before unacceptable consequences |
| Process variable (PV) | Measured value being controlled |
| Program organization unit (POU) | IEC 61131-3 code container: function, function block or program |
| Programmable logic controller (PLC) | Industrial controller executing discrete and regulatory logic |
| Proof test | Periodic test that reveals hidden failures in a safety instrumented function |
| PRP | Parallel Redundancy Protocol, IEC 62439-3 duplicate-frame redundancy over two independent networks |
| Purdue model | Functional level model (0-5, plus IDMZ at 3.5) for placing ICS assets and finding boundaries |
| Recipe | Set of instructions and parameters defining how a batch product is made (ISA 88) |
| Redundancy | Duplication of components or paths so a defined failure does not lose the function; effectiveness depends on independence and proof testing |
| Ring topology | Network layout forming a loop, often with a redundancy protocol to restore communication after a single break |
| SAFEBOOL | PLCopen safety Boolean type whose safe value is FALSE |
| Safety instrumented function (SIF) | Instrumented function that brings a process to a safe state on demand |
| Safety instrumented system (SIS) | Independent protection system implementing one or more safety instrumented functions |
| Safety integrity level (SIL) | Discrete level (1-4) of risk reduction provided by a safety instrumented function |
| Security level (SL) | IEC 62443 measure of protection strength, SL 0 (no specific requirements) through SL 4: target (SL-T), capability (SL-C) and achieved (SL-A) |
| Sequence of events (SOE) | Time-ordered record of discrete changes used to reconstruct trips and first-out causes |
| Setpoint | Desired value of a controlled process variable |
| Site acceptance test (SAT) | Testing of an installed system at site before handover |
| Supervisory control and data acquisition (SCADA) | System for supervisory monitoring, control and data collection |
| Supervisory network | Network carrying operator, historian, alarm and supervisory traffic above the direct control layer |
| Tag | Unique identifier of an instrument, loop or data point (ISA 5.1) |
| Thin client | Operator terminal that mainly displays and inputs, while applications run on central servers |
| Topology | Physical and logical arrangement of network nodes and links, including failure behaviour |
| Unified namespace (UNS) | Architecture pattern with one structured, real-time data model for the plant |
| Vnet/IP | Yokogawa control network used by CENTUM VP and ProSafe systems |
| xOT | See Extended OT (xOT) |
| Zone | Grouping of assets sharing common security requirements (IEC 62443) |

Add terms only with a clear definition and, where needed, a source.
