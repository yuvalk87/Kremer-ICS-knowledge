# Control Valves and Final Elements

- **Area:** control systems
- **Scope:** Valve selection, sizing judgement, installed characteristic, positioners, stiction and dead band, and field tests that separate valve faults from tuning faults.
- **Standard or source edition:** No single governing standard; terminology follows common process-control practice and the sources cited below.
- **Last reviewed:** 2026-12-23
- **Confidence:** high
- **Reviewer:** Kremer ICS Academy

## Summary

The control valve is usually the most nonlinear element in the loop and the principal source of limit cycling. Oversizing, wrong characteristic, stiction, dead band and poor positioner setup all masquerade as tuning problems. This entry gives selection and diagnostic discipline so valve faults are fixed as valve faults.

## Key concepts

### Installed characteristic and valve gain

What the controller sees is the installed characteristic: inherent trim characteristic combined with how pressure drop divides between valve and system as flow changes. If the valve takes too small a share of total system pressure drop at maximum flow, a linear trim distorts toward quick-opening, valve gain near closed becomes very high, and small output changes cause large flow changes. Ideally the installed response is near-linear over the operating range: a 5 percent output change should produce a similar process effect at 20 percent travel and at 80 percent.

Sizing therefore needs true minimum, normal and maximum flows with real pressure drops, not a single design point with margin stacked on margin. An oversized valve lives near the seat, where stiction, erosion and poor resolution are worst. An undersized valve saturates and removes control authority at high rate.

### Stiction, dead band, resolution

- **Stiction (stick-slip):** static friction exceeds sliding friction; the stem sticks while controller output ramps, then slips. Trend signature: sawtooth PV with ramping then jumping output, sustained limit cycle whose amplitude is roughly constant for given tuning.
- **Dead band / backlash:** on direction reversal, output must traverse a band before the stem moves, from linkage play, shaft windup and seal friction. Worst near closed and on rotary on-off style valves used for throttling.
- **Resolution:** smallest output change that produces stem movement in the same direction.

No tuning eliminates a stiction limit cycle; detuning only stretches its period and hides it at the cost of performance, while aggressive tuning increases travel and wear. The fix is mechanical or positioner-related: packing, actuator sizing and air supply, linkage, trim condition, positioner tuning and diagnostics.

### Positioners and accessories

A positioner closes a local loop on stem position and can overcome friction, but a badly tuned or slow positioner adds its own lag and interaction, especially in cascade secondaries. Smart positioners provide travel feedback, deviation alarms and signatures; use them for diagnosis, and verify feedback is real stem position, not only commanded output. Air supply quality, volume boosters, lock-up and fail action are part of control performance, not only safety.

### Drives and other final elements

Variable-speed drives have their own installed characteristic, dead band, resolution and slew-rate limits; static head can distort response like a valve characteristic problem. Heaters, dampers and split-range pairs need the same treatment: characterize actual response, verify direction and limits, and account for slew rate in tuning expectations.

## Practical guidance

### Selection and sizing checks

1. Demand the real operating envelope: minimum controllable, normal and maximum flow, pressures at each case, fluid properties, cavitation or flashing risk, noise and erosion limits.
2. Check travel at each case. Normal operation should sit in a controllable mid-range, minimum flow must stay above the resolution and stiction limits near the seat, maximum must retain authority without saturation.
3. Choose inherent characteristic to linearize the installed response given the valve-to-system pressure-drop ratio.
4. Specify resolution and dead-band performance appropriate to the loop duty, and require response testing where the loop is critical. Tight pH and fast pressure or surge duties need far better resolution than basic level duty.
5. Confirm fail action, actuator thrust at worst differential pressure, air supply, positioner type and diagnostics, materials and leakage class as separate requirements from controllability.

### Field diagnosis

- Trend PV, setpoint, output and, if available, valve travel together. Sawtooth PV plus ramp-and-jump output points to stiction; output moving with no travel on reversal points to dead band.
- With operations approval, small manual output steps in both directions, watching actual stem travel: measure resolution same-direction and dead band on reversal. Record signal, actuator pressure and stem position at several travels, up and down.
- Check air supply pressure and quality, positioner calibration and tuning, linkage play, packing tightness, and whether the valve is being asked to control below its controllable minimum.
- After repair or replacement, re-trend before retuning. Many loops need no tuning change once the valve moves honestly.

## Common mistakes

- Sizing from one design case with stacked margins, producing an oversized valve that hunts near the seat.
- Using on-off rotary valves with piston actuators as throttling valves and expecting resolution.
- Retuning, adding filtering or widening alarm bands to live with a sticking valve.
- Trusting commanded output as valve position when no travel feedback exists.
- Ignoring installed characteristic: blaming tuning for gain that changes several-fold across travel or rate.
- Split-range pairs with a dead zone or overlap at crossover that nobody tested.

## Limits and open questions

- Cv calculation, cavitation and noise prediction need vendor sizing tools and fluid data; this entry covers controllability judgement around those calculations.
- Safety shutoff valves and partial-stroke testing follow functional-safety requirements outside this entry.

## Sources

- International Society of Automation (ISA) Mentor Program, "Basic Guidelines for Control Valve Selection and Sizing", Automation.com. https://www.automation.com/article/basic-guidelines-industrial-control-valve-selection-sizing
- Control Global, "What's Going On with Loop Performance?" (dead band, resolution and installed characteristic). https://www.controlglobal.com/control/loop-control/article/11381481/industrial-loop-performance-whats-going-on-with-loop-performance-control-global
- Control Global, "Deadband and Resolution Limit Cycle Causes and Fixes". https://www.controlglobal.com/home/blog/11339412/deadband-and-resolution-limit-cycle-causes-and-fixes
- Emerson, *Control Valve Handbook*, sixth edition. https://www.emerson.com/en/final-control/catalog/products-and-software/valves/control-valves/control-valve-handbook
