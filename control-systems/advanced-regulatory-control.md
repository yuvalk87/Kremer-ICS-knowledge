# Advanced Regulatory Control: Cascade, Ratio, Feedforward and Multivariable Interaction

- **Area:** control systems
- **Scope:** Choosing and implementing cascade, ratio, feedforward, override and split-range structures, and recognizing multivariable interaction with the relative gain array before considering decoupling or MPC.
- **Standard or source edition:** No single governing standard; terminology follows common process-control practice and the sources cited below.
- **Last reviewed:** 2026-12-23
- **Confidence:** high
- **Reviewer:** Kremer ICS Academy

## Summary

When a single feedback loop is structurally too slow or blind, the remedy is structure, not harder tuning. Cascade adds a fast inner measurement, ratio ties flows together, feedforward acts on a measured disturbance before the PV moves, override protects a limit, and split-range spans actuators. All of them inherit the faults of the base layer: fix measurement and valve first.

## Key concepts

### Cascade

The primary (outer) controller output becomes the setpoint of a faster secondary (inner) loop, classic examples being temperature over steam flow and composition over tray temperature. Requirements: the secondary must respond clearly faster than the primary (a common rule of thumb is three to five times or more; it is not a standard requirement) and must actually respond to the manipulated variable. Disturbances entering the secondary are corrected before reaching the primary PV.

Implementation discipline: tune and verify the secondary first in local setpoint, then the primary with the secondary in cascade; clamp and track the primary output when the secondary is in manual, local or saturated, so transfer is bumpless and windup cannot accumulate; define behaviour on secondary measurement failure.

### Ratio

A wild (uncontrolled) flow is measured, multiplied by a ratio, and used as the setpoint of the controlled flow, for blending, dosing and fuel-air duties. Discipline: consistent units and bases on both flows, ratio limits validated for safety, setpoint clamping to the follower loop range, defined behaviour on wild-flow transmitter failure, and bias or minimum-flow handling at turndown. Combustion ratio needs cross-limiting logic and belongs to burner-management design, not improvisation.

### Feedforward

A measured disturbance moves the output before the PV deviates, using a steady-state gain and, where timing differs, dead-time and lead-lag dynamic compensation. Feedforward is almost always combined with feedback trim because no model is exact. It earns its keep when the disturbance is measurable, significant and predictable, and feedback is late because of dead time. Filter the disturbance signal so noise is not injected into the valve, get the sign and scaling right in engineering units, and revalidate the gain when operating conditions change; a stale feedforward model can make control worse than feedback alone.

### Override, selector and split-range

Override control lets a constraint controller take over through a high or low selector to protect a limit while normally running at target. Split-range drives two actuators from one output over different ranges. Both need anti-windup and tracking for the inactive controller, tested crossover behaviour, and clear operator indication of which controller or actuator is active.

### Multivariable interaction and the relative gain array

In a multivariable process every manipulated variable affects several controlled variables. The relative gain array (RGA) compares each loop gain with other loops open versus closed: elements near 1 indicate a well-paired, weakly interacting loop; large elements indicate strong interaction and sensitivity to actuator error; negative steady-state elements warn that closing the other loops reverses the apparent gain, so that pairing must be avoided for decentralized integral control. Check interaction before tuning neighbouring loops harder, consider re-pairing or detuning one loop deliberately, and treat full decoupling or MPC as projects needing a maintained model, constraints handling and base-layer health, not as tuning upgrades.

## Practical guidance

1. Name the structural limit first: dead time with a fast intermediate variable suggests cascade; measurable disturbance suggests feedforward; proportion duty suggests ratio; a hard limit suggests override; interacting loops suggest pairing analysis.
2. Verify base-layer health: measurement quality, valve resolution and secondary-loop tuning. Advanced structure on a sticking valve performs worse, faster.
3. Design mode management explicitly: manual, local, cascade, saturated and failed-measurement states, with tracking and bumpless return.
4. Commission in stages with trends: secondary alone, then structure closed, then disturbance tests. Record gains, ratio limits, lead-lag and clamps in the loop file.
5. Monitor structure health in operation: time in cascade or ratio, feedforward contribution size, selector activity, and secondary saturation. A structure operators keep switching off is telling the truth about its design.

## Common mistakes

- Cascading a secondary that is not faster than the primary, creating two loops fighting at similar speed.
- Feedforward without feedback trim, with wrong sign or units, or left unchanged after process modifications.
- Ratio control with mismatched flow bases or no failure behaviour for the wild-flow measurement.
- Override selectors without tracking, so the inactive controller winds up and slams the process on takeover.
- Adding MPC or decoupling on top of poor measurements and valves, then blaming the model.

## Limits and open questions

- MPC design, dynamic decoupling and inferential control need process models and project engineering beyond this entry.
- Burner cross-limiting and safety selectors must follow the applicable safety design process.

## Sources

- International Society of Automation (ISA), "Feedforward Control Enables Flexible, Sustainable Manufacturing". https://www.isa.org/web/acom/article/feedforward-control-enables-flexible-sustainable-manufacturing
- International Society of Automation (ISA), "Closed-loop control troubleshooting" (when feedback alone is not enough). https://www.isa.org/web/acom/article/closed-loop-control-troubleshooting
- International Society of Automation (ISA), *Tuning of Industrial Control Systems*, third edition (cascade design, multivariable interaction and decoupling). https://www.isa.org/book/tuning-of-industrial-control-systems-third-edition
- Control Education, "Multivariable Interaction and Ill-Conditioning" (relative gain array and pairing rules). https://control.education/lessons/multivariable-interaction-and-ill-conditioning/
