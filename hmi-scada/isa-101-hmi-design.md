# ISA-101 HMI Design: Hierarchy, Colour, Navigation and Abnormal-State Operation

- **Area:** HMI-SCADA
- **Scope:** Operator displays for process automation (continuous, batch and discrete) in DCS/SCADA systems. Covers design philosophy and display practice; alarm-system management itself is covered by ISA-18.2 and the companion entry `alarm-management.md`.
- **Standard or source edition:** ANSI/ISA-101.01-2015, *Human Machine Interfaces for Process Automation Systems*; supporting guidance ISA-TR101.02-2019, *HMI Usability and Performance*. Note: ISA has initiated work on a national adoption related to IEC 63303:2024; verify the current edition before contractual use.
- **Last reviewed:** 2026-12-23
- **Confidence:** high for lifecycle and design principles; medium for specific layout choices, which belong in the site HMI philosophy and style guide.
- **Reviewer:** Kremer ICS Academy

## Summary

ISA-101 is a lifecycle standard, not a colour palette. It requires an HMI philosophy, a style guide and a toolkit from which displays are built consistently, maintained under change control and tested with operators. The practical goal is situational awareness (מודעות מצבית): an operator should see at a glance what is normal, what is abnormal (מצב חריג), and where to go next — especially during an upset, when there is no time to hunt through decorative graphics. A quiet normal state is what makes the abnormal state visible.

## Key concepts

### Philosophy, style guide, toolkit (פילוסופיה, מדריך סגנון, ערכת רכיבים)

- **HMI philosophy:** the owner's principles — who operates what, display hierarchy, colour and alarm presentation rules, navigation model, performance expectations and roles.
- **Style guide:** the philosophy made concrete — colours, fonts, symbols, faceplates, trend conventions, naming and layout rules.
- **Toolkit:** pre-built, tested graphic objects implementing the style guide, so every display is assembled from the same parts.

Without these three, each engineer draws a personal HMI and operators must relearn every unit. With them, consistency itself becomes a safety feature.

### Display hierarchy (היררכיית מסכים)

Displays are organised by progressive disclosure, commonly in four levels:

| Level | Purpose | Typical content |
| --- | --- | --- |
| 1 — Overview | Is my whole area all right? | Key indicators and abnormal conditions for the operator's full span of responsibility; designed for a glance, not for routine control |
| 2 — Unit / process | What is this unit doing and what needs attention? | The main operating display: process values, states, trends and routine controls |
| 3 — Detail | What exactly is happening with this equipment or loop? | Detailed equipment and loop information for non-routine work and troubleshooting |
| 4 — Support / diagnostics | How do I diagnose, configure or get help? | Faceplates, diagnostics, procedures, alarm documentation and help |

Every value should have a defined home level. Duplicating everything everywhere destroys the hierarchy; hiding operating-critical information at level 4 forces hunting during upsets.

### Colour discipline (משמעת צבע)

Colour is a scarce signalling resource. Reserve saturated colour, especially red and yellow, for abnormal and alarm conditions according to the site philosophy, coordinated with ISA-18.2 priority presentation. Normal operation should be visually quiet: muted backgrounds, consistent equipment rendering, and values that stand out by position and context rather than decoration. Do not use colour as the only carrier of meaning — combine it with text, shape, position or flashing rules defined in the philosophy, and consider colour-vision deficiency. A display that is colourful when everything is normal has no visual headroom left for an emergency.

### Navigation (ניווט)

Operators navigate under time pressure, often from an alarm to the affected equipment. Provide:

- a consistent navigation structure mirroring the process hierarchy, with visible location context (where am I, how do I get back);
- direct links from alarm lists and overview indications to the relevant unit/detail display;
- consistent placement of navigation controls on every display;
- fast access to the displays used in defined abnormal scenarios, tested with operators rather than assumed.

Measure navigation performance in testing: time and clicks from alarm annunciation to the display needed for the first correct action.

### Trends as operating tools (מגמות)

Trends (trend displays) are for decision-making, not decoration. Embed relevant trends in unit displays where operators judge direction and rate of change, with sensible default time spans and scales, setpoint and limit references where useful, and consistent colours per variable type. Provide easy access to longer history without leaving the operating context. A value without its recent history forces the operator to guess whether the process is recovering or deteriorating.

### Abnormal-state design (תכנון למצב חריג)

Design and test for the upset, not only for steady operation:

- The overview must show the highest-priority abnormal conditions across the operator's span without scrolling or acknowledgement gymnastics.
- Alarm presentation on displays must match the alarm philosophy: priority, shelving/suppression state and out-of-service state must be distinguishable, never silently hidden.
- Degraded data (bad quality, frozen value, communication failure, manual substitution) must look different from good data. An operator acting on a stale value presented as live is an HMI design failure.
- Operating limits and safe operating envelopes should be visible where decisions are made, not only in procedures.

### Consistency and human factors

Consistent symbol behaviour, faceplate layout, engineering units, decimal places, tag naming and interaction patterns reduce errors when operators move between units or shifts. Text must be legible at the actual viewing distance and lighting; touch targets and confirmation steps for consequential actions must suit gloved, hurried use where applicable. Access levels must prevent unauthorised changes without locking operators out of actions they legitimately need in an emergency.

## Practical guidance

### Building or revising an HMI

1. Write or update the HMI philosophy with operations, process, control and safety stakeholders before drawing displays.
2. Derive the style guide and toolkit; build displays only from toolkit objects.
3. Define the display hierarchy and assign every display a level, owner and purpose. Remove or merge displays without a purpose.
4. Design level 1 and 2 displays around operator tasks and abnormal scenarios, not around P&ID geometry alone. A P&ID is an engineering document; an operating display is a task tool.
5. Coordinate alarm colours, priorities and states with the alarm philosophy (ISA-18.2); do not invent a parallel scheme on graphics.
6. Prototype and test with the operators who will use the displays, including upset simulations. Record findings and close them under change control.
7. Train operators on the hierarchy and navigation model; an untaught HMI is an untested HMI.
8. Maintain under management of change: display changes, toolkit changes and philosophy changes are reviewed, versioned and communicated like other control-system changes.

### AI-generated HMI content (תוכן HMI שנוצר בידי AI)

AI tools can draft layouts, generate graphic objects, convert P&IDs to display skeletons, check style-guide compliance and summarise tag lists. Used well, this accelerates engineering. The boundary is accountability:

- AI output is a draft, never an approved display. A qualified engineer reviews every tag binding, unit, range, limit, alarm state, interlock indication and navigation link against source documents.
- Check specifically for plausible-but-wrong content: invented tags, swapped equipment, wrong units or scaling, missing bad-quality indication, colour use that violates the philosophy, and controls that write to the wrong target.
- Keep AI generation inside the toolkit: generate from approved objects and the style guide, not free-form graphics that bypass consistency.
- Test generated displays with operators and in simulation exactly like hand-built ones; record in the change documentation that AI assistance was used and who verified the result.
- Never feed confidential plant graphics, tag databases or network details to external AI services without authorisation under site policy.

This subsection is professional guidance, not a requirement of ISA-101.01-2015, which predates current generative-AI practice. The lifecycle and change-control principles of the standard apply to AI-assisted work unchanged.

## Common mistakes

- Photorealistic equipment graphics with saturated colours in normal operation, leaving no visual signal for abnormal conditions.
- Copying the P&ID onto the screen and calling it an operating display.
- Alarm colours on graphics that contradict the alarm philosophy or reuse red/yellow for decoration and status.
- Bad-quality, substituted or stale values rendered identically to live values.
- Deep navigation with no location context and no direct path from alarm to equipment.
- Trends with auto-scaling that hides the size of a deviation, or no trend access from the operating display.
- Each unit designed by a different engineer with different symbols, faceplates and conventions.
- Deploying AI-generated displays after a visual check only, without tag-by-tag verification against source documents.
- Changing displays without management of change, training or updating the style guide, so the installed HMI drifts from its philosophy.

## Limits and open questions

- This entry summarises principles; it does not reproduce ISA-101.01-2015 requirements. Contractual or audit use requires the standard itself.
- A newer international edition path (IEC 63303 and related ISA adoption work) may change terminology and requirements; check status before citing editions in specifications.
- Mobile/remote HMI, augmented reality and control-room ergonomics (for example ISO 11064) are outside this entry's scope.
- Quantitative performance targets (navigation time, display density) should be set in the site philosophy and validated by usability testing, not copied from generic sources.

## Sources

- International Society of Automation (ISA), ANSI/ISA-101.01-2015, *Human Machine Interfaces for Process Automation Systems* (catalogue entry). https://www.isa.org/standards/catalog?delta=20&start=5
- International Society of Automation (ISA), ISA-TR101.02-2019, *HMI Usability and Performance* (preview). https://www.isa.org/documents/d/isa-public/tr101-02-preview
- American National Standards Institute (ANSI), "ANSI/ISA 101.01-2015: HMIs for Process Automation Systems". https://blog.ansi.org/ansi/ansi-isa-101-01-2015-hmi-for-process-automation/
- International Society of Automation (ISA), "ANSI Project Initiation" (status of ISA-101.01 adoption work). https://www.isa.org/standards/standards-news/ansi-project-initiation
