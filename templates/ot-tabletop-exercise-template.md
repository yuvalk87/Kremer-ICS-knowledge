# OT Tabletop Exercise Template

- **Area:** templates
- **Purpose:** Provide a ready-to-use template for planning, running and following up a defensive tabletop exercise for operational technology (OT) incident response, so decision-making, roles, communications and recovery are tested on paper before they are tested by a real event.
- **Scope:** Discussion-based exercises for control, instrumentation, operations, maintenance, OT cybersecurity, IT, safety, management and external-support roles. Scenarios stay at the level of effects and decisions — loss of view, loss of control, suspect data, unavailable systems, manual operation, recovery sequencing. This template deliberately contains no attack technique detail and does not replace the site incident response plan, emergency procedures or regulatory notification duties.
- **When to use:** At a planned cadence set by site policy, after major architecture or staffing changes, before commissioning a significant system, and to validate corrective actions from a previous incident or exercise.
- **Owner:** Exercise sponsor (accountable manager) with a named facilitator and evaluator who are not players.
- **Last reviewed:** 2026-12-31
- **Confidence:** high for exercise structure and after-action discipline, based on the cited CISA exercise packages and NIST incident-response guidance; medium for scenario content, which must be adapted to the site's processes, hazards and plans.
- **Reviewer:** Kremer ICS Academy

## Before starting

- [ ] Sponsor, facilitator, evaluator and scribe named; facilitator and evaluator do not play
- [ ] Objectives written as testable statements (see below), agreed with the sponsor
- [ ] Participants cover every role that would decide or act in a real event, including nights/weekends deputies
- [ ] Scenario reviewed for safety and realism by operations and process safety; no live systems are touched during the exercise
- [ ] Current incident response plan, contact lists, network and architecture drawings, backup/restore procedures and manual-operation procedures available in the room — players must find answers in real documents, not memory
- [ ] Ground rules briefed: this is a no-blame test of plans and interfaces, not of individuals; fight the scenario, not the facilitator; state assumptions out loud

## Exercise identification

| Field | Entry |
| --- | --- |
| Exercise title |  |
| Date, start and end time |  |
| Location / format |  |
| Sponsor |  |
| Facilitator |  |
| Evaluator |  |
| Scribe |  |
| Plans and procedures under test (with revisions) |  |
| Previous exercise / incident actions being validated |  |

## Objectives

Write three to five objectives, each observable during play. Examples to adapt:

1. Validate that an OT cybersecurity event can be declared, classified and escalated to the right decision-makers within the time the plan assumes.
2. Validate decisions for continued operation, reduced operation, manual operation or shutdown when view or control is degraded, including who has authority for each.
3. Validate internal and external communications: management, safety, environmental, regulator, vendor and mutual-aid notifications, with approved wording owners.
4. Validate recovery sequencing: what is restored first, from which known-good backups, with what verification before return to service. See [`backup-restore-recovery.md`](../ot-cybersecurity/backup-restore-recovery.md).
5. Validate vendor and remote-access handling during an incident: who authorizes, who supervises, how access is revoked afterwards. See [`remote-access-and-vendors.md`](../ot-cybersecurity/remote-access-and-vendors.md).

| # | Objective | How success will be observed | Related plan section |
| --- | --- | --- | --- |
| 1 |  |  |  |
| 2 |  |  |  |
| 3 |  |  |  |

## Roles

| Role | Name / deputy | Responsibility in play |
| --- | --- | --- |
| Incident lead |  | Declares and classifies the incident, owns decisions and the decision log |
| Operations lead |  | Process state, operating mode decisions, manual operation readiness |
| Control / instrumentation lead |  | Control system state, degraded functions, restoration technical sequence |
| OT cybersecurity lead |  | Detection and analysis, containment options and their process impact |
| IT lead |  | Enterprise systems, identity, communications infrastructure |
| Safety / environmental |  | Hazard assessment, permit and environmental notification duties |
| Maintenance lead |  | Field verification, spares, repair and replacement readiness |
| Communications / management liaison |  | Internal updates, external notifications, media holding lines |
| Vendor / integrator representative (simulated if absent) |  | Support commitments, access needs, realistic response times |
| Facilitator |  | Delivers injects, controls pace, enforces ground rules |
| Evaluator |  | Records evidence against objectives; does not coach |
| Scribe |  | Timeline, decisions, assumptions and open questions |

## Scenario design

Build the scenario from effects and decisions, not from attack detail. A usable structure:

- **Setting:** plant area, operating mode, staffing level and time of day chosen to stress the plan honestly (for example, night shift with reduced staffing).
- **Initial condition:** normal operation with one realistic weakness already present, such as a vendor connection active for maintenance or a backup job that failed last week.
- **Progression:** three to five injects, each forcing a decision the objectives name. Typical defensive inject themes: unexplained loss of operator view in one area; historian or alarm data suspected unreliable; a support system unavailable with recovery time unknown; conflicting information between IT and OT views of the same event; a request from outside the site for status before facts are established; recovery decision with incomplete confidence in backup integrity.
- **End condition:** the exercise ends at a defined decision point — for example, approved recovery sequence and communications issued — not when the fictional event is fully resolved.

For each inject, record in advance: delivery time, exact wording, which objective it tests, expected decisions, and what the facilitator will say if players stall or take an unsafe fictional action. Keep injects short; the discussion is the exercise.

## Exercise timeline

| Time | Inject / activity | Objective tested | Decision expected | Owner of decision |
| --- | --- | --- | --- | --- |
|  | Briefing, ground rules, initial condition | — | — | Facilitator |
|  | Inject 1 |  |  |  |
|  | Inject 2 |  |  |  |
|  | Inject 3 |  |  |  |
|  | Inject 4 (optional) |  |  |  |
|  | End of play, hot debrief | All | — | Facilitator / evaluator |

## Decision log (complete during play)

| Time | Decision | Decided by | Basis / document used | Assumption stated | Follow-up needed |
| --- | --- | --- | --- | --- | --- |
|  |  |  |  |  |  |

Record also decisions *not* taken and information players needed but could not find; both are findings.

## Discussion prompts for the facilitator

- Who declares this an incident, at what threshold, and who must be informed in the first hour?
- What is the process risk of each containment option, and who accepts that risk?
- How do you know the data on screen can be trusted right now? What independent indication exists?
- Can the plant run safely in this state, at what rate, for how long, with what staffing? Who decides to shut down?
- What would you isolate, in what order, and what breaks when you do?
- Which backups would you restore from, how do you know they predate the problem, and how is restoration verified before return to service?
- Who speaks externally, with what approved wording, and what is not said yet?
- What evidence must be preserved, and what routine recovery action would destroy it?
- When vendor help is needed, how is access granted, supervised and revoked?
- What does recovery to normal operation look like, step by step, and who authorizes each step? Align terminology with the site incident response plan; NIST SP 800-61 Rev. 3 frames incident response within overall cybersecurity risk management across the CSF 2.0 functions (Govern, Identify, Protect, Detect, Respond, Recover), with preparation and improvement as continuous work rather than incident phases.

## After action

Hold a hot debrief immediately, while memory is fresh: what went well, what surprised players, where the plan helped or failed. The evaluator then produces the after-action report within the time set by site policy, separating observations with evidence from corrective actions.

### After-action report structure

1. Exercise identification, objectives and participants.
2. Scenario summary and timeline of play.
3. Observations per objective: evidence, strength or gap, and the plan section or interface involved.
4. Decisions and assumptions recorded during play.
5. Corrective actions with owners and due dates (table below).
6. Items requiring technical testing beyond discussion — for example an actual backup restore test or manual-operation drill — scheduled separately, not assumed proven by the tabletop.

### Corrective action tracker

| # | Observation (with evidence) | Corrective action | Owner | Due date | Verification method | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 1 |  |  |  |  |  |  |
| 2 |  |  |  |  |  |  |
| 3 |  |  |  |  |  |  |

## Exceptions

Record every exception to this template, its reason and its approver. Typical exceptions include a role that could not attend (simulate it and record the limitation), documents unavailable in the room, or objectives deferred to a later exercise. An objective that was not tested must be reported as not tested, not as passed.

| Exception | Reason | Risk / limitation | Approver | Closure date |
| --- | --- | --- | --- | --- |
|  |  |  |  |  |

## Completion

- [ ] Decision log and evaluator notes collected
- [ ] Hot debrief held; after-action report issued with owners and dates
- [ ] Corrective actions entered in the site action-tracking system, not left in the report
- [ ] Plan, contact-list and drawing corrections raised through document control and management of change where applicable; see [`management-of-change-and-bypasses.md`](../control-systems/management-of-change-and-bypasses.md)
- [ ] Next exercise date and objectives proposed, including validation of this exercise's corrective actions
- [ ] Asset and architecture information used in play checked against the current register; see [`ot-asset-inventory.md`](../ot-cybersecurity/ot-asset-inventory.md)

### Sign-off

| Role | Name | Signature | Date |
| --- | --- | --- | --- |
| Exercise sponsor |  |  |  |
| Facilitator |  |  |  |
| Evaluator |  |  |  |
| Operations representative |  |  |  |
| OT cybersecurity representative |  |  |  |

## Sources

- Cybersecurity and Infrastructure Security Agency (CISA), *CISA Tabletop Exercise Packages (CTEPs)*, including ICS cybersecurity scenarios and ChemLock chemical-security exercises: customizable objectives, scenarios, discussion questions, planner and facilitator/evaluator handbooks, forms and after-action materials. https://www.cisa.gov/resources-tools/programs/chemlock/chemlock-exercises
- National Institute of Standards and Technology (NIST), *Incident Response Recommendations and Considerations for Cybersecurity Risk Management*, SP 800-61 Rev. 3, 2025. https://csrc.nist.gov/pubs/sp/800/61/r3/final
