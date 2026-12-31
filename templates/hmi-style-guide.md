# HMI Style Guide Template

- **Area:** HMI/SCADA
- **Scope:** Fill-in template for a plant or project HMI style guide implementing a site HMI philosophy; it records display, navigation, colour, faceplate and acceptance decisions and does not replace ISA 101 or the site alarm philosophy.
- **Last reviewed:** 2026-12-31
- **Confidence:** medium; structure follows ISA 101 guidance, while site-specific choices must be decided with operators and validated on the installed platform.
- **Reviewer:** Kremer ICS Academy

A fill-in template for a plant or project HMI style guide, derived from the site HMI philosophy. It records decisions; it does not make them. Replace every placeholder, delete guidance notes, and keep the finished guide under change control with the philosophy and the graphics toolkit.

Background: [`hmi-scada/isa-101-hmi-design.md`](../hmi-scada/isa-101-hmi-design.md). Alarm presentation decisions must match the site alarm philosophy; see [`hmi-scada/alarm-management.md`](../hmi-scada/alarm-management.md).

## Document control

- **Site / project:** <name>
- **Owner:** <role accountable for this guide>
- **Version / date:** <version, date>
- **HMI philosophy reference:** <document and version this guide implements>
- **Platform(s):** <DCS/SCADA platform and version>
- **Change process:** <how changes are proposed, reviewed, approved and communicated to operators>

## 1. Display hierarchy

Define what each level shows, and what it must not show.

| Level | Purpose | Content allowed | Content forbidden | Owner |
| --- | --- | --- | --- | --- |
| 1 Overview | <whole span of responsibility at a glance> | <key indicators, highest-priority abnormal conditions> | <routine control actions> | <role> |
| 2 Unit / process | <main operating display> | <values, states, trends, routine controls> | <tuning and raw diagnostics> | <role> |
| 3 Detail | <equipment/loop troubleshooting> | <full detail, permissives, interlocks> | <> | <role> |
| 4 Support / diagnostics | <help, procedures, diagnostics> | <faceplates, alarm documentation> | <only place an operating-critical condition appears> | <role> |

- Display inventory rule: <every display has a level, owner and stated purpose; displays without a purpose are removed>
- Naming convention for displays: <pattern>

## 2. Standard display template

- Screen resolution(s) and viewing distance: <values>
- Header zone contents and position: <title, area, user/access level, time, system health>
- Alarm zone position and behaviour: <always visible; popups must not cover it>
- Navigation zone position: <same place on every display; current location marked how>
- Process zone grid, symbol sizes, margins: <rules>
- Status/footer zone contents: <communications, redundancy, data quality, links to trends/alarm list/help>
- Permitted deviations and approval: <who may approve, how recorded>

## 3. Colour and state presentation

Colour is reserved for meaning. Record the full palette; anything not listed is not used.

| Meaning | Colour | Shape/symbol | Text | Notes |
| --- | --- | --- | --- | --- |
| Normal / running | <> | <> | <> | <quiet presentation> |
| Stopped / closed | <> | <> | <> | <> |
| Alarm priority 1 (highest) | <> | <> | <> | <flashing rule until acknowledged> |
| Alarm priority 2 | <> | <> | <> | <> |
| Alarm priority 3 | <> | <> | <> | <> |
| Acknowledged, still active | <> | <> | <> | <steady state, never looks normal> |
| Shelved / suppressed | <> | <> | <> | <visibly silenced, not absent> |
| Out of service / bypassed | <> | <> | <> | <> |
| Bad quality / stale / substituted | <> | <> | <> | <unmistakably different from live data> |
| Manual / cascade / auto mode | <> | <> | <> | <> |

- Background colour and equipment rendering: <neutral, low-saturation rule>
- Colours forbidden for decoration: <list, coordinated with alarm philosophy>
- Colour-vision deficiency check: <how verified; meaning never carried by colour alone>

## 4. Navigation model

- Hierarchy path: <overview to unit to detail to support, and back>
- Alarm path: <from banner/list entry to the display showing the equipment in context>
- Equipment path: <selecting equipment opens faceplate/detail without losing context>
- Lateral path: <sibling and upstream/downstream units without returning to overview>
- Return action: <one obvious action back to previous display>
- Performance budget: <maximum clicks/time from alarm to first-action display, verified in testing>

## 5. Faceplates and object library

- Equipment types with standard faceplates: <motor, valve, PID loop, discrete device, ...>
- Faceplate contents per type: <identity, mode, state, values with units/limits, alarms, authorised controls, permissives/interlocks, reason command unavailable>
- Faceplate opening position and size: <never covers alarm zone or controlled equipment>
- Symbol library source and version: <toolkit name/version>
- Rule for one-off graphics: <forbidden for standard equipment; exception process>
- Library change control: <versioning, regression check on existing displays>

## 6. Values, text and trends

- Text styles: <title, equipment label, value, alarm text, help: font, size, case for each>
- Equipment naming and abbreviations: <operator terminology source, consistency rule>
- Engineering units and decimal places: <per variable type, matched to instrument resolution>
- Limits and deviation indication: <how margin to limit is shown>
- Embedded trends: <which variables, default time span and scale, setpoint/limit references>
- Trend colours per variable type: <consistent assignment>
- Access to long history: <without leaving operating context>

## 7. Interaction and access

- Setpoint/output entry: <shows limits and current value; confirmation for consequential actions>
- Commands that need confirmation or two-step action: <list>
- Access levels and who holds them: <operator, supervisor, engineer, maintenance>
- Emergency actions that must never be locked out: <list>
- Touch target size and gloved use, if applicable: <requirement>

## 8. Performance expectations

- Display call-up time: <target, measured on installed hardware>
- Value refresh and alarm annunciation delay: <targets>
- Behaviour under alarm flood and server failover: <visible system state, degraded-mode indication>
- Graphic complexity budget: <animation/image rules>

## 9. Testing and acceptance

- Task walkthroughs with operators: <scenarios, pass criteria>
- Upset simulations: <scenarios including sensor failure and alarm flood>
- Style-guide compliance check: <display-by-display, punch list with owners>
- Performance measurement: <method and load conditions>
- Training before go-live: <who, on what version>
- Close-out: <findings fixed or formally accepted; guide updated where testing proved it wrong>

## 10. Decisions log

| Date | Decision | Rationale | Approved by |
| --- | --- | --- | --- |
| <> | <> | <> | <> |

## Sources

- International Society of Automation (ISA), ANSI/ISA-101.01-2015, *Human Machine Interfaces for Process Automation Systems*. https://www.isa.org/standard/isa-101-01 — confirm the edition the project requires; ISA has initiated adoption of IEC 63303:2024 as the successor to ISA-101.01.
- Rockwell Automation, *Process HMI Style Guide*, publication PROCES-WP023A-EN-P, May 2019. Vendor starting point for a site style guide; obtain the current edition from Rockwell Automation.
