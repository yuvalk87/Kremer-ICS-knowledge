# ANSI/ISA-5.1 — Instrumentation and Control Symbols and Identification

- **Area:** standards
- **Scope:** Identification and graphic symbols for instrumentation and control functions on P&IDs, loop diagrams, functional diagrams and related engineering documents in process industries. This entry teaches how to read and specify tags and symbols; it does not replace the purchased standard or the project legend sheet.
- **Standard or source edition:** ANSI/ISA-5.1-2024, *Instrumentation and Control — Symbols and Identification*, which supersedes the 2022 edition and retitles the standard from *Instrumentation Symbols and Identification*. Companion guidance moved to ISA-TR5.1.02-2024 (identification system guidelines) and ISA-TR5.1.03-2024 (graphic symbol guidelines). Many operating plants still cite the 2009 edition on their legends; always cite the edition a project actually uses.
- **Last reviewed:** 2026-12-31
- **Confidence:** high
- **Reviewer:** Kremer ICS Academy

## Summary

ISA-5.1 is the grammar of the P&ID. It answers three questions for every bubble on a drawing: what variable is involved, what function is performed, and where the function lives — field, panel / control room, shared display/control system such as a DCS or SCADA, computer function, or PLC / alternate system. A tag such as `FIC-101` is therefore not an arbitrary asset name: the first letter names the measured or initiating variable, the succeeding letters name the functions, and the number ties every element of one loop together. When tags, symbols and signal lines follow one cited edition and one project legend, a reader can move from P&ID to loop diagram, instrument index, datasheet, DCS database and field nameplate without translation. When they do not, every handover becomes guesswork.

## Key concepts

### Anatomy of a tag

A functional identification is built as:

`[first letter = variable][modifier, if any][succeeding letters = functions]-[loop number][suffix, if any]`

- **First letter — measured or initiating variable**: for example `F` flow, `P` pressure, `T` temperature, `L` level, `A` analysis, `W` weight, `S` speed/frequency, `V` vibration, `Z` position/dimension, `E` voltage, `I` current. The first letter follows the loop variable, not the device type: a control valve in a flow loop is `FV`, even though a valve measures nothing.
- **Modifier letters** refine the variable, for example `D` for differential in `PDT` (differential-pressure transmitter) or `F` for ratio in `FFC` (ratio flow controller). Modifiers sit immediately after the first letter.
- **Succeeding letters — readout or output functions**: `E` sensor / primary element, `T` transmit, `I` indicate, `C` control, `R` record, `A` alarm, `S` switch, `V` valve / final element, `Y` relay, computing or converting function, `Z` driver/actuator. Thus `PT` is a pressure transmitter, `PIC` a pressure indicating controller, `LAH` a level alarm high, `XV` an on/off (solenoid-operated) valve in a position/unclassified loop, and `ZSC` a closed-position switch.
- **Loop number** is shared by all elements of the loop: `FT-101`, `FIC-101` and `FV-101` belong together. Projects often add an area/unit prefix and a suffix letter (`PT-101A/B`) for redundant or multiple devices in one loop. Prefix and suffix rules are project conventions, not universal law — define them on the legend.
- **User's-choice letters** exist so a project can assign a needed meaning, but only if the legend defines it. An undefined user's-choice letter is an ambiguity exported to every future reader.

### Symbols: shape is function class, line is location/access

In the long-established ISA-5.1 symbol set, the bubble shape tells the class of function and a horizontal line (or its absence) tells location and operator accessibility. A plain circle is a discrete instrument; a circle inscribed in a square is shared display / shared control (DCS/SCADA, in newer editions described as the basic process control system); a hexagon is a computer / software function; and a diamond inscribed in a square denotes a programmable logic controller function in the classic symbol set and, in editions from 2009 onward, a safety instrumented system or alternate control system — the project legend must state which meaning applies. No line generally means field-mounted; a solid line means a primary location normally accessible to the operator; a double line means an auxiliary location normally accessible; and a dashed line means not normally accessible, for example behind a panel. Exact symbol forms, including newer symbols added in 2024 and the loop-diagram symbol table, must be taken from the cited edition — do not redraw them from memory into a project legend.

### Signal lines

Signal lines between bubbles encode the transmission medium by their pattern: for example dashed for electric signal, double-slashed for pneumatic, and distinct patterns for hydraulic, capillary, electromagnetic/wireless, and internal software/data links. On modern DCS P&IDs many connections are software links inside one system; drawing them as if they were field wiring misleads maintenance, while omitting them hides cause-and-effect. The legend must state which line types the project uses and what an internal (software) link means.

### What ISA-5.1 is not

ISA-5.1 covers instrumentation and control depiction and identification. It is not, by itself, a complete P&ID standard: equipment, piping, line numbering, valve types and drawing-sheet rules come from the project legend and other applicable standards or company practices. International projects may instead, or additionally, use IEC 62424 / ISO conventions, whose letters and symbols are not interchangeable with ISA-5.1 letter-for-letter. State the governing convention on every drawing set.

## Practical guidance

1. **Cite edition and legend together.** A drawing note such as "Instrumentation symbols and identification per ANSI/ISA-5.1-2024 and project legend [document no.]" is actionable; "per ISA" is not.
2. **Build the instrument index from the same tags.** P&ID tag, index entry, datasheet, loop diagram, cable schedule, DCS/PLC tag and field label should be one identifier, or have a documented one-to-one mapping. Never let the DCS database invent a parallel naming scheme silently.
3. **Keep one loop, one number.** If a transmitter feeds two controllers, or a controller drives two valves, decide explicitly whether they share a loop number with suffixes or receive separate loops, and apply the rule consistently.
4. **Show function, not vendor product.** The P&ID bubble states the function and location; manufacturer and model belong in the index/datasheet. A shared-display bubble should exist for every operator-visible indication, alarm and controller the operator is expected to use.
5. **Alarm and switch letters must match the cause-and-effect.** If `PAHH` appears on the P&ID, the alarm list, logic diagram and operating procedure should carry the same tag and setpoint reference.
6. **Review checklist:** first letter = loop variable; modifiers before function letters; every valve/actuator tagged to its loop; redundant devices suffixed; user's-choice letters defined on the legend; signal-line types defined; field vs. shared-display vs. PLC symbols match where the function is actually implemented; safety-instrumented functions identified per the project safety convention and traceable to the safety requirements specification, not disguised as ordinary control loops.

## Common mistakes

- **Tagging by device instead of variable** — for example calling every valve `XV` even in flow/pressure loops, which destroys loop traceability.
- **Reading `T` only as temperature.** As a succeeding letter `T` means transmit; `TT` is a temperature transmitter, `FT` a flow transmitter.
- **Mixing editions or conventions** — ISA-5.1 bubbles with IEC 62424 letters, or 2009 legend symbols silently replaced by 2024 forms.
- **Undefined user's-choice letters and prefixes**, so `C` means conductivity on one unit and something else on the next.
- **Drawing software links as field wiring**, or omitting interlocks and shared signals so the P&ID no longer explains why equipment trips.
- **Renumbering loops late** without updating index, datasheets, loop diagrams and the control-system database in the same revision.

## Limits and open questions

- This entry paraphrases the identification grammar at orientation level. The full letter table, symbol forms and application notes are in the purchased standard and its two 2024 technical reports.
- Project legends legitimately deviate (area prefixes, safety tagging, package-unit boundaries). A deviation is acceptable when documented; it is a defect when undocumented.
- ISA-5.1 does not decide control philosophy, alarm rationalisation, SIL allocation or network architecture. It makes those decisions readable and traceable once taken elsewhere.

## Sources

- International Society of Automation (ISA), *Widely Used Engineering Symbols and Drawings Standard ISA-5.1 Updated by ISA*, 2024, https://www.isa.org/article/widely-used-engineering-symbols-and-drawings-stand
- ISA, *ANSI/ISA-5.1-2024 and New Accompanying Technical Reports Published*, 2024, https://www.isa.org/article/ansi-isa-5-1-2024-and-new-accompanying-technical-reports-published-isa-standards-news-csv-026
- ISA, *ISA-TR5.1.03-2024, Instrumentation and Control — Graphic Symbol Guidelines*, 2024, https://www.isa.org/standard/isa-tr5-1-03
- American National Standards Institute (ANSI), *ANSI/ISA 5.1-2024: Instrumentation Symbols & Identification*, 2024, https://blog.ansi.org/ansi/ansi-isa-5-1-2024-instrumentation-symbols/
