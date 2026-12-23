# Control-system migration with AI assistance

- **Area:** AI / control systems
- **Scope:** Migrating control logic between vendors or generations of PLC, DCS or SCADA platforms, with AI used for inventory, logic mapping, code translation drafts and test generation. It covers like-for-like migration and migration with deliberate improvements; it does not cover safety-system migration, which must follow the IEC 61511 lifecycle, or process redesign.
- **Standard or source edition:** IEC 61131-3:2025 (programming languages) and IEC 61131-10:2019 (PLC open XML exchange format); IEC 62381:2024 (FAT, FIT, SAT and SIT for process-industry automation systems); IEC 61511-1:2016+A1:2017 where safety functions are affected; ANSI/ISA-5.1-2024 for identification. Vendor manuals for the specific source and target platforms remain the authority for block behaviour.
- **Last reviewed:** 2026-12-23
- **Confidence:** medium — the standards references are authoritative, but migration method is professional practice that must be adapted to the platforms, contract and shutdown window of each project.
- **Reviewer:** Kremer ICS Academy

## Summary

Migration fails when it is treated as translation. Two vendors' blocks with the same name rarely have identical behaviour, and the old system's undocumented behaviour — scan order, retentive values, first-scan states, alarm timing — is part of how the plant actually runs. AI can accelerate the mechanical work: inventorying logic, mapping blocks, drafting translated code and generating equivalence tests. It cannot decide what the migrated system *should* do. The engineer's job is to define equivalence, prove it by test, and decide explicitly where the new system will differ from the old.

## Key concepts

- **Logic mapping (מיפוי לוגיקה):** a complete, reviewable table from every source element — function block, rung, sequence step, alarm, totaliser, communication link — to its target implementation, with behaviour differences noted per row. If an element is not in the map, it does not exist in the migration.
- **Semantic equivalence (שקילות התנהגותית):** the target produces the same outputs for the same input history, within stated tolerances and timing, including edge cases: restart, bad-quality input, mode change, limit saturation. Syntactic similarity of code is not equivalence.
- **Golden reference:** a recorded set of input sequences and the source system's outputs, captured by simulation or historian replay, against which the target is tested. Without a golden reference, "equivalent" is an opinion.
- **Undocumented behaviour:** logic that exists because of a past incident, a workaround, or a quirk of the old platform. Migration is often the first time anyone reads it. Deleting it because it looks redundant can delete the reason the plant runs.
- **Cutover (הסבה / מעבר):** the planned moment control passes from old to new, including rollback criteria. AI has no role in deciding to cut over; it can prepare checklists and compare live values during parallel running.

## Practical guidance

### 1. Inventory before translation

- Extract everything machine-readable first: program exports, tag databases, alarm lists, HMI graphics, historian configuration, communication maps. IEC 61131-10:2019 defines an XML exchange format for IEC 61131-3 projects (configuration, data types and program organisation units in IL, ST, LD, FBD and SFC), which can move project structure between tools — but vendor libraries, system functions and I/O mapping do not become portable just because the file format is standard.
- Use AI to cluster and summarise the inventory: repeated block patterns, orphaned tags, alarms with no rationalisation record, logic that references decommissioned equipment. Verify counts against the source system; AI summaries drop items silently.
- Freeze a baseline. Record source firmware, software versions, and a dated export. Logic that changes during migration without change control invalidates every test built on it.
- Sanitise before using an external AI service: generic tag names and block types are usually enough for mapping work. Real network detail, credentials and production recipes are not needed and must not be shared.

### 2. Map behaviour, not names

For each recurring block type, write a behaviour sheet comparing source and target before translating instances. The differences that bite in practice:

| Element | Behaviour to compare explicitly |
| --- | --- |
| PID controller | Algorithm form (parallel / series / ISA), direct vs reverse action, anti-windup method, bumpless transfer, setpoint tracking in manual, output limits and rate limits, behaviour on bad PV quality |
| Motor / valve blocks | Start permissives (תנאי התנעה), interlock (חסימה) priority vs operator command, feedback timeout and discrepancy alarm, restart after power loss, maintenance override (מעקף תחזוקה) handling |
| Timers and counters | Retentive vs non-retentive, behaviour on scan overrun and restart, preset change while running, reset priority |
| Totalisers | Integration method, rollover, reset conditions, behaviour during bad quality or communication loss |
| Selectors and calculations | Bad-quality propagation, divide-by-zero, overflow and data-type truncation, engineering-unit scaling |
| Alarms | On/off delay, deadband, shelving, priority mapping, first-out capture, timestamp source and resolution |
| Sequences (SFC / batch) | Step timeout, hold/restart/abort behaviour, transition evaluation order, retained step on restart |
| Communications | Update period, stale-data detection, fail state of received values, time synchronisation |

AI can draft these sheets from vendor manuals, but every cell must be verified against the manual edition for the actual firmware in use. A plausible-but-wrong cell, copied across hundreds of instances, is the classic AI-assisted migration defect.

### 3. Translate in reviewable batches

- Translate by pattern, not by plant area alone: prove one instance of each block type, review it, lock the pattern, then apply it to the rest. AI is good at applying a locked pattern consistently; it is bad at inventing the pattern.
- Keep a difference log: every place the target intentionally differs from the source — improved alarm handling, removed dead logic, corrected scaling — with reason and approver. "Like-for-like" that silently improves things destroys the ability to diagnose cutover problems.
- Preserve naming and identification discipline. If tags are renamed, keep a cross-reference table; operations, maintenance history and historian data all key on tag identity. ANSI/ISA-5.1-2024 provides the identification framework; the site convention provides the actual format.
- Generated code goes through the same review, version control and change management as hand-written code. No exceptions for volume.

### 4. Prove equivalence by test

- Build differential tests: drive source (simulated or recorded) and target with identical input sequences and compare outputs, including timing. Cover normal operation, boundaries, bad quality, mode changes, restart and communication loss.
- Use historian replay where available: real operating data exercises combinations no test designer invents. Sanitise or keep replay inside the site boundary as data policy requires.
- Generate test cases with AI from the behaviour sheets and difference log, but derive expected results from the source system's recorded behaviour or the specification — not from the translated code.
- Test the HMI and alarm system as part of equivalence: faceplates, alarm priorities and shelving, trend and historian configuration, and operator workflows. A migration that is logically equivalent but operationally foreign will be rejected by the control room, correctly.
- Structure acceptance using IEC 62381:2024, which defines requirements and checklists for factory acceptance test (FAT), factory integration test (FIT), site acceptance test (SAT) and site integration test (SIT) for process-industry automation systems, and helps owner, buyer and vendor agree scope and responsibilities for each. Equivalence evidence belongs in FAT; SAT proves the installed system against the real plant; neither replaces the other.

### 5. Cutover and rollback

- Define cutover criteria and rollback triggers in advance, in writing, with named decision-makers. Criteria are measured (loop checks complete, parallel-run deviation within tolerance, alarm rate acceptable), not impressions.
- Parallel running, where feasible, is the strongest equivalence evidence: both systems see the same inputs, only one controls, deviations are logged and explained before cutover.
- Plan the first hours and days after cutover: staffing, trend and alarm monitoring, a punch-list process, and a freeze on unrelated changes.
- Keep the old system recoverable until the new one has survived representative operation, including at least one significant disturbance or grade change where the process allows.

### 6. What AI must not decide

- Whether undocumented logic is safe to delete.
- Alarm limits, priorities and rationalisation outcomes.
- Safety-function design, SIL, proof-test intervals, or any change inside the IEC 61511 lifecycle.
- Acceptance of FAT/SAT, cutover go/no-go, or rollback.
- Risk acceptance: schedule pressure, shutdown scope, or operating with known defects.
- Anything requiring knowledge of the actual plant that is not in the supplied documents. If the AI has not seen the P&ID revision, the cause-and-effect chart and the operating procedure, its answer is a draft, not a decision.

## Common mistakes

- **Name-based mapping:** assuming same-named blocks behave identically across vendors, especially PID, totaliser and motor blocks.
- **Translating code without its context:** scan order, task periods, retentive memory and first-scan behaviour left behind in the old platform.
- **Deleting "redundant" logic** that encoded an incident lesson, without asking operations why it exists.
- **Testing against the new code's own logic** instead of a golden reference from the old system.
- **Renaming tags casually**, breaking historian continuity, maintenance history and operator memory in one move.
- **Treating FAT as a formality** and discovering integration faults at SAT, when the shutdown clock is running. IEC 62381 exists precisely to allocate scope between these tests in advance.
- **Letting AI volume outrun review capacity.** Generating a thousand translated blocks is easy; reviewing them is the project. If review cannot keep up, generation must slow down.
- **No rollback plan** because the migration was declared low-risk. Rollback criteria are cheapest to write before they are needed.

## Field experience

Professional interpretation, not a standard requirement: AI assistance pays best in inventory clustering, first-draft mapping tables, pattern application and test-case generation — high-volume work with cheap verification. It pays worst in behaviour-sheet authorship for unfamiliar blocks, where fluent errors are expensive. The single most protective artefact is the difference log: projects that maintain it can explain every cutover anomaly; projects that do not, debug by folklore.

## Limits and open questions

- This entry does not cover migration of safety instrumented systems, fire-and-gas systems, or machinery safety; those follow their own lifecycles and competence requirements.
- Vendor migration tools and AI features change quickly; verify current capability against the specific source and target versions rather than general claims.
- Equivalence tolerances (how much deviation, for how long, in which loops) are project decisions. This entry requires that they be stated; it cannot state them for a given plant.
- Open question: how to preserve long-term readability of AI-translated code so the next migration, in fifteen years, starts from understanding rather than archaeology. Comments that record intent and source behaviour are the current best answer.

## Sources

- International Electrotechnical Commission, *IEC 61131-3:2025, Programmable controllers – Part 3: Programming languages*. https://webstore.iec.ch/en/publication/68533
- International Electrotechnical Commission, *IEC 61131-10:2019, Programmable controllers – Part 10: PLC open XML exchange format*. https://webstore.iec.ch/en/publication/33034
- International Electrotechnical Commission, *IEC 62381:2024, Automation systems in the process industry – Factory acceptance test (FAT), site acceptance test (SAT), and site integration test (SIT)*. https://webstore.iec.ch/en/publication/67572
- International Electrotechnical Commission, *IEC 61511-1:2016+AMD1:2017, Functional safety – Safety instrumented systems for the process industry sector – Part 1*. https://webstore.iec.ch/en/publication/61289
- International Society of Automation, *ANSI/ISA-5.1-2024, Instrumentation and Control – Symbols and Identification* (publication notice, 2024). https://www.isa.org/article/ansi-isa-5-1-2024-and-new-accompanying-technical-reports-published-isa-standards-news-csv-026
- National Institute of Standards and Technology, *Artificial Intelligence Risk Management Framework: Generative Artificial Intelligence Profile*, NIST AI 600-1, 2024 (confabulation and information-security risks of generative AI). https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.600-1.pdf
