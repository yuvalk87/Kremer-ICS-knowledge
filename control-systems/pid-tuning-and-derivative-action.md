# PID Tuning Criteria and Derivative Action

- **Area:** control systems
- **Scope:** Choosing tuning objectives, identifying loop dynamics, applying model-based tuning judgement, and deciding when derivative action helps or harms. Builds on control-loop-dynamics.md.
- **Standard or source edition:** No single governing standard; terminology follows common process-control practice and the sources cited below.
- **Last reviewed:** 2026-12-23
- **Confidence:** high
- **Reviewer:** Kremer ICS Academy

## Summary

Good tuning is a stated objective met robustly across the operating range, not a set of numbers copied from another loop. This entry covers tuning criteria (speed, overshoot, robustness, valve movement), identification from step tests, model-based rules such as IMC/lambda thinking, and a disciplined answer to when derivative action earns its place.

## Key concepts

### Tuning is a trade-off with named criteria

Decide before tuning which matters most for this loop:

- **Disturbance rejection** (usually the real requirement) versus setpoint tracking.
- **Robustness:** stability margins that survive gain and dead-time changes across rates and operating points. Gain margin around 2 or more and phase margin roughly 30-60 degrees are common rule-of-thumb design targets, not standard requirements; peak sensitivity Ms below about 1.7-2.0 is another robustness language. Validate margins on the actual loop.
- **Valve movement:** aggressive tuning that dithers the valve buys small PV improvement with wear, air consumption and interaction with neighbouring loops.
- **Coordination:** some loops should deliberately be slower than neighbours (for example averaging level) to avoid exporting variability.

Quarter-decay style tuning is fast but oscillatory and fragile; lambda/IMC style tuning makes the speed-robustness trade explicit through one chosen closed-loop time constant. Neither is "correct" without the objective.

### Identify before calculating

From a deliberate step test or good historical data, estimate process gain, lag (time constant) and dead time, and classify self-regulating versus integrating behaviour. See [control-loop-dynamics.md](control-loop-dynamics.md). Sanity checks catch most errors: integral and derivative times should be the same order of magnitude as the observed dynamics and oscillation period; settings wildly outside that scale usually mean wrong PID form, wrong units, or a hardware problem being tuned around.

PID form discipline is mandatory: ISA standard, series and parallel forms, gain versus proportional band, integral time versus repeats per time. Convert explicitly; never copy numbers between forms or platforms.

### Derivative action: when it helps, when it harms

Derivative adds phase lead, roughly predicting the PV a derivative-time ahead. It helps most when the apparent dead time is really a series of small lags, classic in temperature loops with thermowell lag: derivative can cancel part of that lag and allow stronger proportional and faster integral action with better stability.

Derivative harms when:

- the measurement is noisy (flow, DP-based signals): it amplifies noise into valve movement and wear;
- dead time is pure transport delay: there is nothing to predict from, derivative adds no useful lead;
- it acts on error instead of PV, causing setpoint kick;
- it is unfiltered, or so small it brings the noise cost without the phase benefit.

Practical rules: derivative on PV, always with its filter, sized in relation to the small lags or a fraction of apparent dead time, and verified by trend: PV variability and valve travel should both improve, or derivative comes back off. PI is often sufficient; reserve PID for lag-dominant, clean-measurement loops where trend evidence shows benefit.

### Saturation, windup and mode behaviour

Tuning quality includes behaviour at limits: anti-windup or external-reset feedback, output clamping, setpoint ramping and filtering, bumpless manual-auto transfer, and cascade tracking. A loop that overshoots after every constraint is usually a windup or tracking fault, not a tuning fault.

## Practical guidance

1. Verify measurement, final element and configuration first, in the order given in [control-loop-dynamics.md](control-loop-dynamics.md). Tuning around stiction or damping is prohibited by this guidance.
2. State the objective and criteria in the loop file: target response, allowed overshoot, robustness expectation, valve-movement concern, operating range.
3. Identify dynamics at a representative operating point; repeat at another rate if gain or dead time is suspected to vary (both often worsen at low production rate).
4. Choose settings with a model-based rule or documented experience, biased to robustness. Change one parameter at a time in modest steps.
5. Validate on disturbance response and across the operating range, not only on a setpoint step. Watch valve travel as a cost metric.
6. Decide derivative by the test above, not by habit. Record why it is on or off.
7. Document final settings with PID form, units, test conditions and known limitations. Re-tune triggers: process change, valve or transmitter change, sustained performance drift.

## Common mistakes

- Tuning for a pretty setpoint response while load rejection, the actual job, stays poor.
- Integral action far faster than dead time allows, producing the classic self-inflicted cycle.
- Derivative on noisy flow, or derivative on error causing output spikes at setpoint changes.
- Copying settings between platforms, forms or units without conversion.
- One aggressive tuning for all rates on a loop whose gain doubles at low throughput.
- Declaring a loop tuned while it spends its life saturated, in manual, or fighting a neighbour.

## Limits and open questions

- Numerical tuning tables are intentionally not reproduced: they assume a model form and objective, and misapplied tables cause harm. Use the cited literature with an identified model.
- Multivariable and model-predictive tuning are outside this entry; see [advanced-regulatory-control.md](advanced-regulatory-control.md).

## Sources

- International Society of Automation (ISA) Mentor Program, "When and How to Use Derivative Action in a PID Controller", Automation.com. https://www.automation.com/article/when-and-how-to-use-derivative-action-in-a-pid-controller
- International Society of Automation (ISA), "How to Quickly Identify Tuning Mistakes". https://www.isa.org/web/acom/article/how-to-quickly-identify-tuning-mistakes
- Greg McMillan, "Best practices for PID", Control Global, 2018-12-17. https://www.controlglobal.com/control/loop-control/article/11304417/best-practices-for-pid
- International Society of Automation (ISA), *Tuning of Industrial Control Systems*, third edition. https://www.isa.org/book/tuning-of-industrial-control-systems-third-edition
