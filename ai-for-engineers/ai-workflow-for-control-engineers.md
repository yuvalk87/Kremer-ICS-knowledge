# AI workflow for control engineers

- **Area:** AI / control systems / HMI-SCADA / OT cybersecurity
- **Scope:** Using generative AI assistants and AI agents as engineering support for control-system design, standards work, code, testing, HMI/SCADA work, documentation and troubleshooting. It does **not** cover AI that directly manipulates a live process; that is a separate design problem with its own hazard analysis, validation and safeguards.
- **Standard or source edition:** NIST AI Risk Management Framework 1.0 (NIST AI 100-1, 2023) and its Generative AI Profile (NIST AI 600-1, 2024) for AI risk; ANSI/ISA-5.1-2024, ANSI/ISA-101.01-2015 and ANSI/ISA-18.2-2016 for identification, HMI and alarms; IEC 61131-3:2025 for PLC programming languages; IEC 61511-1:2016+A1:2017 for safety instrumented systems; ISA/IEC 62443 series for OT cybersecurity. Always confirm the edition required by the project before relying on any of these.
- **Last reviewed:** 2026-12-23
- **Confidence:** medium — the standards and AI-risk sources below are authoritative, but AI tooling practice changes quickly and the workflow itself is professional guidance, not a standard requirement.
- **Reviewer:** Kremer ICS Academy

## Summary

AI is most useful to a control engineer (מהנדס בקרה) as a fast, fallible junior colleague: it drafts, enumerates, translates and checks, while the engineer defines the boundaries, supplies verified inputs and remains accountable for every result. The safe pattern is the same across design, code, testing, HMI work and troubleshooting:

1. Give the AI a bounded task with explicit inputs, constraints and acceptance criteria.
2. Require it to show its assumptions and to separate fact, interpretation and guess.
3. Verify the output against a primary source, a calculation, a simulation or a test — never against the AI's own confidence.
4. Record what was accepted, what was rejected and why, so the decision is auditable.

A smart system without boundaries is a smart risk. AI may propose; only an independent safeguard may stop the process.

## Key concepts

- **Generative AI / large language model (LLM):** a model that produces plausible text or code by statistical prediction. NIST's Generative AI Profile names *confabulation* — confidently stated but erroneous content — as a characteristic risk of this technology, alongside information-security and data-privacy risks. In control engineering, a confabulated standard clause, function-block parameter or alarm limit looks exactly like a correct one. Treat every AI statement about a standard, a product or a limit as unverified until checked in the source.
- **Grounding (ביסוס במקורות):** supplying the AI with the actual documents it must work from — the project specification, the cause-and-effect chart, the tag list, the relevant standard edition — and requiring citations to them, instead of letting it answer from general training data.
- **Human accountability:** NIST AI RMF 1.0 organises AI risk management into Govern, Map, Measure and Manage functions and stresses accountability and transparency as trustworthiness characteristics. Translated to engineering practice: a named engineer owns each deliverable, and "the AI wrote it" is never an acceptable design record.
- **Deterministic safeguard:** protection that does not depend on the AI being right — hardwired trips, safety instrumented functions (SIFs) designed under IEC 61511, interlocks (חסימות בטיחות) in the basic process control system (BPCS), mechanical relief, and operating procedures. AI output must never be the only barrier between a hazard and its consequence.
- **Data boundary:** the line between information that may leave the site (generic questions, anonymised examples) and information that must not (network diagrams, addresses, credentials, asset inventories, process recipes, setpoints that reveal production know-how). ISA/IEC 62443 and CISA OT guidance both rest on segmentation and least-privilege access; pasting site detail into an external AI service crosses that boundary in a way no firewall can undo.

## Practical guidance

### 1. Planning and design

- Use AI to enumerate options, draft a functional design specification (FDS) outline, build a control narrative (תיאור בקרה) skeleton from a P&ID description, and generate a checklist of interfaces, failure modes and open questions.
- Require a table of assumptions. Every assumption the AI makes about ranges, fail states (מצב כשל), materials, area classification or operating modes must be visible so the engineer can strike the wrong ones.
- Ask for alternatives with trade-offs, not a single answer. A single confident answer hides the decision; a comparison exposes it.
- Keep the hazard analysis (HAZOP, LOPA) human-led. AI can prepare worksheets and suggest deviation prompts, but risk ranking, safeguard adequacy and SIL determination are engineering judgements with legal weight.

### 2. Working with standards

- State the exact standard and edition in the prompt, for example "ANSI/ISA-5.1-2024" rather than "ISA 5.1". Editions differ: ISA-5.1 was revised in 2024, IEC 61131-3 reached its fourth edition in 2025 (Structured Text, Ladder Diagram and Function Block Diagram, plus Sequential Function Chart elements; Instruction List is no longer in the suite), and alarm and HMI standards have newer IEC counterparts in adoption. An AI answering from memory will happily mix editions.
- Never accept a clause number, table value or quoted requirement from an AI without opening the standard. Standards are copyrighted and usually paywalled, so models often reconstruct them from secondary summaries.
- Use AI for orientation — "which standard governs this, and what does it generally require?" — then read the governing document itself for the requirement.
- Record in the design file which edition was applied. That single line prevents most future disputes.

### 3. Code generation

- Generate code against a written specification: inputs, outputs, execution period, initial and retentive behaviour, fail state, alarm behaviour and test cases. Code generated from a vague prompt encodes the AI's guesses about all of these.
- Prefer small, reviewable units: one function block (בלוק פונקציה), one sequence step, one calculation. Review AI code line by line as you would a contractor's code — because that is what it is.
- Watch the classic silent errors: direct- versus reverse-acting PID, engineering-unit scaling, integer overflow and truncation, timer behaviour on restart, first-scan initialisation, divide-by-zero, and outputs that hold last value when the design requires a defined fail state.
- Keep generated code under the same version control, naming convention and change management as hand-written code. No unreviewed AI code reaches a controller, and none reaches a safety system outside the IEC 61511 lifecycle.

### 4. Testing and simulation

- AI is strong at generating test cases from a specification: normal operation, boundary values, bad-quality inputs, sensor failure, communication loss, restart and power recovery. Require expected results with each case, derived from the specification — not from the code under test.
- Use simulation to close the loop: run the generated logic against a process model or I/O simulation and compare behaviour with the control narrative before any factory acceptance test (FAT).
- Ask the AI to attack its own design: "list ways this sequence can deadlock, double-start a motor, or leave a valve in the wrong state." Adversarial review finds different faults than confirmatory review.
- A passing AI-generated test proves only that code and test agree. If both came from the same wrong assumption, both pass and the plant still fails. Independent derivation of expected results is the control that matters.

### 5. HMI and SCADA

- Generate display drafts from the HMI philosophy and style guide, not from taste. ANSI/ISA-101.01-2015 covers the HMI lifecycle — philosophy, design, implementation, operation and maintenance — and consistency across displays is what reduces operator error. AI-generated screens that ignore the site style guide create a second, competing interface language.
- Alarms are a designed system, not a by-product of tag creation. ANSI/ISA-18.2-2016 defines an alarm lifecycle (identification, rationalisation, design, implementation, operation, monitoring, management of change, audit) and the principle that an alarm requires a timely operator response. Use AI to draft rationalisation tables, then have operations and process engineering approve priority, limit, deadband and response procedure for each alarm (התראה).
- Prompt-based SCADA and historian queries ("show me every time this loop was in manual last month") are useful only with a defined tag list, engineering units, time range and data-quality handling. Require the AI to show the query it ran and the tags it used, so the result can be reproduced without it.
- Never let an AI assistant write directly to a live SCADA system, change a setpoint or acknowledge alarms on the operator's behalf outside an approved, risk-assessed design. Read-only analysis and write access are different risk classes.

### 6. Documentation

- Draft as you go: control narratives, loop descriptions, test records and operating notes generated during engineering, then corrected by the engineer, are far better than documentation reconstructed at handover.
- Require traceability: each documented claim should point to its source — P&ID revision, datasheet, standard edition, test record. AI text without traceability is decoration.
- Keep Hebrew and English terminology consistent with the site glossary. Standard technical Hebrew (for example חוג בקרה for control loop, ערך רצוי for setpoint, מעקף for bypass) should be defined once and reused, not re-invented per document.

### 7. Troubleshooting (איתור תקלות)

- Give the AI structured facts: symptoms, timestamps, what changed recently, trend descriptions, alarm sequence, and what has already been ruled out. Structured input produces structured hypotheses; a vague complaint produces a vague list.
- Require ranked hypotheses with the test that would confirm or refute each one, cheapest and safest test first. The engineer chooses and performs the test; the AI does not direct work on live equipment.
- Sanitise before sharing: replace real tag names, addresses and production figures with generic equivalents when using an external service, and never paste credentials, network detail or screenshots that reveal them.
- Record the confirmed root cause in the maintenance history. An AI chat that solved a fault but left no record guarantees the fault will be re-diagnosed from zero next time.

### 8. Safety and cybersecurity boundaries

- AI advice never overrides site procedures, permit-to-work, lockout/tagout, or the responsible engineer's judgement.
- Do not use AI to design bypasses (מעקפים) of safety functions, defeat interlocks, or silence alarms to keep production running. If a safeguard is a nuisance, the answer is management of change, not a workaround.
- Treat AI tools as part of the OT attack surface: know where prompts and uploaded files go, who can access them, and how long they are retained. Apply the same least-privilege thinking ISA/IEC 62443 requires for any other external connection, and follow CISA's baseline OT mitigations — no direct internet exposure of OT, segmented IT/OT networks, secured remote access, and maintained ability to operate manually.
- Beware prompt injection and poisoned inputs: text inside documents, web pages or tag descriptions that an AI agent reads can contain instructions. An agent with tool access must treat retrieved content as data, not as commands, and state-changing actions need human approval.

### 9. Prompt pattern that works

A bounded engineering prompt contains: role and task; the governing specification or standard edition; the exact inputs; constraints (fail state, units, naming, style guide); required output format; and the instruction to list assumptions and open questions instead of guessing. Example skeleton:

> You are assisting a control engineer. Task: draft a cause-and-effect table for [unit]. Inputs: [sanitised P&ID description, equipment list]. Constraints: fail-closed valves unless noted; alarm philosophy per ANSI/ISA-18.2-2016; tag format per site convention [format]. Output: table with cause, effect, action, alarm, and a separate list of assumptions and missing information. Do not invent limits; mark unknown values as TBD.

## Common mistakes

- **Accepting fluent output as verified output.** Fluency is what the model optimises; correctness is the engineer's job.
- **Asking about a standard without naming the edition**, then designing to a mixture of two revisions.
- **Pasting site detail into an external AI service** — drawings, addresses, credentials, recipes — because it was faster than sanitising.
- **Generating code and its tests from the same prompt**, so the tests certify the code's assumptions instead of the specification.
- **Letting AI create alarms tag by tag** with no rationalisation, producing alarm floods (מבול התראות) that operators learn to ignore.
- **Using AI to justify bypassing a safeguard** or extending operation beyond a proven limit.
- **Losing the record.** Decisions made in a chat window, with no entry in the design file or management-of-change system, do not exist for the next engineer or for an incident investigation.
- **Confusing assistance with autonomy.** An assistant that drafts well has not demonstrated that it can control a process; direct AI control needs its own validation, constraints and independent safeguards.

## Field experience

Professional interpretation, not a standard requirement: the highest-value early uses are usually documentation drafts, test-case generation, standards orientation and troubleshooting hypotheses — work where verification is cheap and errors are visible. Code generation pays off when the specification is already written; when it is not, AI code mainly reveals that the specification is missing. The workflow above is deliberately conservative where verification is expensive or consequences are irreversible.

## Limits and open questions

- This entry covers AI as engineering support. It does not cover reinforcement-learning or model-predictive AI in closed-loop control, predictive-maintenance model validation, or digital-twin fidelity; each needs its own entry.
- AI tool capabilities, data-retention terms and model behaviour change without notice. Re-check the data boundary whenever the tool or its terms change.
- Regulation of AI in industrial settings is still developing and varies by jurisdiction; this entry is not legal advice.
- Open question: what evidence should a design file contain when AI materially contributed to a safety-related deliverable? Until standards answer this, record the tool, the inputs, the verification method and the accepting engineer.

## Sources

- National Institute of Standards and Technology, *Artificial Intelligence Risk Management Framework (AI RMF 1.0)*, NIST AI 100-1, 2023. https://www.nist.gov/publications/artificial-intelligence-risk-management-framework-ai-rmf-10
- National Institute of Standards and Technology, *Artificial Intelligence Risk Management Framework: Generative Artificial Intelligence Profile*, NIST AI 600-1, 2024. https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.600-1.pdf
- International Society of Automation, *ANSI/ISA-5.1-2024, Instrumentation and Control – Symbols and Identification* (publication notice, 2024). https://www.isa.org/article/ansi-isa-5-1-2024-and-new-accompanying-technical-reports-published-isa-standards-news-csv-026
- International Society of Automation, *ISA-101.01-2015, Human Machine Interfaces for Process Automation Systems*. https://www.isa.org/standard/isa-101-01
- International Society of Automation, *ANSI/ISA-18.2-2016, Management of Alarm Systems for the Process Industries* (revision notice, 2016). https://www.isa.org/web/acom/article/revised-isa-alarm-management-standard-approved-by
- International Electrotechnical Commission, *IEC 61131-3:2025, Programmable controllers – Part 3: Programming languages*. https://webstore.iec.ch/en/publication/68533
- International Electrotechnical Commission, *IEC 61511-1:2016+AMD1:2017, Functional safety – Safety instrumented systems for the process industry sector – Part 1*. https://webstore.iec.ch/en/publication/61289
- International Society of Automation, *ISA/IEC 62443 series of standards* (series overview). https://www.isa.org/standard/isa-iec-62443-bundle
- Cybersecurity and Infrastructure Security Agency (CISA) et al., *Primary Mitigations to Reduce Cyber Threats to Operational Technology*. https://www.cisa.gov/resources-tools/resources/primary-mitigations-reduce-cyber-threats-operational-technology
