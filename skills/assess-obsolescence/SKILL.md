---
name: assess-obsolescence
description: Assess obsolescence risk of installed control-system components (controllers, I/O, HMI/SCADA stations, networks, engineering tools, software and licences) by verifying lifecycle state against official manufacturer sources, rating risk per component, and producing a structured register with mitigation options. Use when planning spares, upgrades, migration timing or lifecycle budgets. Do not use to quote prices, recommend a purchase, or state a lifecycle date that has not been verified against the manufacturer.
---

# Assess control-system obsolescence

- **Area:** skills
- **Scope:** Assess obsolescence risk of installed control-system components by verifying lifecycle state against official manufacturer sources, rating risk per component, and producing a structured register with mitigation options. No prices and no purchase recommendation.
- **Last reviewed:** 2026-12-31
- **Reviewer:** Kremer ICS Academy
- **Confidence:** medium as a repository method, not as a standard — the method is built from this repository's control-system family entries and migration skill; there is no dedicated external obsolescence standard in the source base, its rating logic is suggested logic to adapt and state explicitly, and every lifecycle fact must be verified against the manufacturer at assessment time.

## Purpose

Obsolescence risk can stay hidden until a component fails and the spare, the repair service, the engineering tool or the operating system it depends on turns out to be gone. This skill turns a vague worry — "the system is old" — into a per-component register: what is installed, what lifecycle state the manufacturer says it is in, what evidence supports that, how exposed the plant is if it fails, and what options exist. The register, not an opinion about age, is the product. Age alone is not obsolescence: for example, an older component still sold and supported can be lower risk than a newer one whose support has ended. The rating thresholds in this skill are its own suggested method, not a manufacturer or standard requirement.

## When not to use this skill

- The request is for prices, quotations or a buy/do-not-buy recommendation. This skill produces risk evidence and options; commercial decisions belong to the site's procurement and investment process.
- Lifecycle facts cannot be checked against any manufacturer source and the requester wants them stated anyway. Produce the register with those components marked UNVERIFIED and stop there; never fill dates from memory, distributor listings or forum posts.
- A component has already failed and the plant needs an emergency replacement decision. That is incident and maintenance management first; run this assessment afterwards for the remaining estate.
- Safety instrumented system components are in scope for change decisions. Their lifecycle handling follows the functional-safety process; flag them in the register and escalate, do not rate-and-recommend inside this skill.

## Inputs to request

Mandatory:

- Installed inventory at component level: vendor, family, exact type/catalogue or article number, firmware or software version where relevant, quantity installed, and where each type is used (unit, function, criticality).
- What depends on each component: process function, redundancy, whether failure stops production, degrades operation or is merely inconvenient.
- Spares actually held: quantity, location, condition, and whether spares are tested or assumed good.
- Engineering dependencies: engineering tool versions, licence type and expiry behaviour, operating systems for stations and servers, and whether program source and backups exist and are current.
- Any lifecycle notices already received from manufacturers or integrators, with dates.

Desirable: failure history per component type, repair/exchange arrangements in force, known successor or migration path statements, shutdown-window pattern, and budget-cycle timing the assessment must inform.

Anonymize: no site name, no real tag database, no network addresses in external AI tools. Work from component types, counts and criticality classes.

## Workflow

1. **Build the audit unit list.** Convert the inventory into one row per component type — controller, I/O module type, communication module, power supply, operator station hardware, server, network switch type, engineering tool, historian and HMI software, licence. Vendors may publish lifecycle at different granularity (for example per article number, per catalogue number or per system release); record the granularity the manufacturer actually uses, and normalize the register to the installed component type. Read the relevant family entry and [`comparing-control-system-families.md`](../../control-systems/comparing-control-system-families.md) for context on generations and migration paths, but treat family entries as orientation, not evidence.
2. **Ask the exposure questions before checking dates.** For each component type: What stops if it fails tonight? Is there redundancy, and is the redundant partner the same obsolete type? How many spares exist, are they tested, and how long does replacement take? Can the function be operated manually or bypassed safely, and for how long? Who on site can still configure or repair it? A component with no spare, no redundancy and production-stopping consequence is high risk at any lifecycle state.
3. **Verify lifecycle against the official manufacturer source only.** For each component type, find the manufacturer's own lifecycle or product-phase-out notice, support page or official lifecycle database entry. Record: lifecycle state in the manufacturer's own terms, announced dates (for example end of sale, end of support, end of repair), named successor if the manufacturer states one, the source itself, and the verification date. Distributor stock listings, marketplace availability, third-party repair offers and AI recollection are not lifecycle evidence; they may be noted separately as market observations, clearly labelled, and never converted into a manufacturer commitment. Components that cannot be verified stay UNVERIFIED.
4. **Check the dependency chain, not just the headline component.** Obsolescence can bite one layer away: the controller is supported but the engineering tool version that configures it needs an unsupported operating system; the I/O is available but the backplane or power supply is not; the software is current but the licence dongle or activation server is end-of-life. Rate the chain by its weakest verified link and name that link in the register.
5. **Rate risk per component.** Combine verified lifecycle state with exposure from step 2. Suggested rating logic, to be adapted and stated explicitly in the output:
   - **Critical:** manufacturer support or repair ended or announced to end before the next realistic intervention window, *and* failure stops or endangers production, with no tested spare or no workable manual fallback.
   - **High:** end of sale/support announced within the planning horizon, or UNVERIFIED with production-stopping consequence, or spares exist but are untested, single, or themselves obsolete.
   - **Medium:** lifecycle state healthy but dependency chain has a weak link, spares are thin relative to installed count and failure history, or skills/tooling are concentrated in one person or one workstation.
   - **Low:** verified active lifecycle, tested spares proportionate to exposure, current backups and tooling, successor path stated by the manufacturer.
   Every rating must cite its evidence rows; a rating without a verified source or a stated UNVERIFIED flag is an opinion and must be labelled as such.
6. **State options, not instructions.** For Critical and High rows, list mitigation option classes with their preconditions: increase or test spares while still obtainable, repair/exchange arrangements, last-time-buy evaluation through procurement, staged upgrade of the weak link only, full migration planning via [`plan-control-system-migration`](../plan-control-system-migration/SKILL.md), or consciously accepting the risk with a documented fallback. If a target family must be chosen, run [`compare-control-system-families`](../compare-control-system-families/SKILL.md) first. Do not attach prices or a purchase recommendation.
7. **Set the review trigger.** Lifecycle states change on the manufacturer's schedule, not the plant's. Record for each row the next check date or trigger event (announced date approaching, spare consumed, failure, new notice), and who owns re-verification.

## Output format

```text
Obsolescence assessment: <scope, date, assessor>
Inventory basis: <component types, counts, criticality classes, spares basis>
Register:
  <component type> | installed qty | function/criticality | spares (tested?) |
  manufacturer lifecycle state | announced dates | named successor |
  source + verification date (or UNVERIFIED) | weak dependency link |
  risk rating + evidence | option classes | next review trigger
Summary counts: <Critical / High / Medium / Low / UNVERIFIED>
Top exposures: <the few rows that dominate risk, and why>
Dependency-chain findings: <tooling, OS, licence, power, network weak links>
Unverified items and what is needed to verify them
Assumptions and missing inputs
Explicitly out of scope: prices, purchase recommendation
```

## Common failure modes this skill must catch

- Rating by age instead of verified lifecycle state and exposure.
- Family-level reassurance ("the vendor still supports that platform") applied to a specific module the manufacturer has already phased out.
- Lifecycle dates copied from memory, brochures, distributor pages or AI output without an official manufacturer source and verification date.
- Spares counted from a spreadsheet that nobody has physically verified or tested; shelf spares with dead batteries, wrong firmware or missing configuration.
- Redundancy credited as protection when both partners are the same obsolete type with the same failure exposure.
- The dependency chain ignored: engineering tool, operating system, licence activation, backplane, power supply or network component ends support first.
- Program source or backups missing, so even an available spare cannot be loaded and proven.
- Skills obsolescence: one person or one ageing engineering workstation holds all configuration capability.
- A register produced once and never re-verified, while manufacturers keep issuing phase-out notices.

## Worked example

Illustrative only: the inventory and findings below are invented to show the output shape. They are not a real site, a real manufacturer finding or evidence for any lifecycle date.

Input: one production line, 6 controllers of an older PLC generation, 40 I/O modules across 5 types, 2 operator stations on an old operating system, 1 engineering workstation, spares list from stores, no lifecycle notices on file.

Expected output summary: register rows per component type; controllers verified against the manufacturer's phase-out notice as end-of-sale with repair support ending on a stated date, successor named by the manufacturer; one I/O type UNVERIFIED because only distributor listings were found, flagged with the exact manufacturer query needed; operator-station operating system identified as the weakest dependency link even though HMI software is current; ratings driven by exposure — controller row Critical because failure stops the line, the single spare is untested and both redundant partners are the same type; options listed as test-and-prove the spare, evaluate spares increase through procurement while obtainable, and scope staged migration with the migration skill; no prices, no purchase recommendation; review triggers set to the announced repair-end date and to any spare consumption.

## Quality checks

- [ ] One register row per installed component type, with quantity, function and criticality
- [ ] Every lifecycle state and date verified against an official manufacturer source, with source and verification date recorded, or marked UNVERIFIED
- [ ] Spares stated as tested or untested, not merely counted
- [ ] Dependency chain checked: tooling, operating system, licence, power, backplane, network
- [ ] Each risk rating cites its evidence; UNVERIFIED production-critical items rated at least High
- [ ] Options given as classes with preconditions; no prices and no purchase recommendation anywhere in the output
- [ ] Safety instrumented components flagged and escalated, not decided inside this assessment
- [ ] Next review trigger and owner recorded per row

## Safety boundaries and escalation

- Never state a lifecycle date, successor or support commitment that was not read in an official manufacturer source during this assessment. UNVERIFIED is an acceptable answer; a confident guess is not.
- This assessment informs timing and risk; it does not authorize running beyond manufacturer support where site safety, environmental or regulatory duties require otherwise. Escalate Critical rows affecting safety or environmental protection to the responsible engineer and site management.
- Migration, upgrade and last-time-buy decisions follow site management of change and investment processes; see [`management-of-change-and-bypasses.md`](../../control-systems/management-of-change-and-bypasses.md).

## References

- [`comparing-control-system-families.md`](../../control-systems/comparing-control-system-families.md)
- [`plan-control-system-migration/SKILL.md`](../plan-control-system-migration/SKILL.md)
- [`compare-control-system-families/SKILL.md`](../compare-control-system-families/SKILL.md)
- Family entries in [`control-systems/`](../../control-systems/README.md): orientation only, each lifecycle fact to be re-verified against the manufacturer
- [`control-system-investment-business-case.md`](../../control-systems/control-system-investment-business-case.md)

## Sources

- No dedicated external obsolescence standard is cited: this skill is built from the repository family entries and migration skill above. All lifecycle facts in any assessment produced with it must be verified against the official manufacturer source for the exact component at assessment time.
