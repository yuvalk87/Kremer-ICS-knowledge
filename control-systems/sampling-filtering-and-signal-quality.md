# Sampling, Filtering and Signal Quality

- **Area:** control systems
- **Scope:** Analog-input sampling, transmitter damping, digital filtering and controller scan choices for regulatory loops. Covers aliasing, noise and the lag every filter adds.
- **Standard or source edition:** No single governing standard; terminology follows common process-control practice and the sources cited below.
- **Last reviewed:** 2026-12-23
- **Confidence:** high
- **Reviewer:** Kremer ICS Academy

## Summary

Filtering is a trade, not a free improvement: every filter that removes noise also delays information and adds phase lag to the loop. Sampling too slowly, or filtering after sampling, creates aliasing errors that no later smoothing can remove. This entry gives a disciplined way to choose sample rates and filter settings per loop.

## Key concepts

### Sampling and aliasing

A sampled signal can represent frequencies only below half the sampling rate (the Nyquist limit). Noise and interference above that limit fold back into the band of interest as false slow movement: aliasing. Once sampled, the error is embedded in the data; later smoothing only disguises it. Defence is filtering at the source, before or at conversion, plus a sample rate comfortably above the fastest dynamics that matter for control.

Practical consequences:

- Transmitter damping and input-card filtering are anti-alias defences, not cosmetic smoothing.
- Historian compression and slow trend updates can alias or hide limit cycles and noise; diagnosis needs data faster and finer than the phenomenon. See [loop-performance-and-common-mistakes.md](loop-performance-and-common-mistakes.md).
- Wireless and analyser updates are sampled measurements with real dead time between updates; tuning must respect the update interval.

### Noise sources

Process noise (turbulence, sloshing, pulsation), measurement noise (DP noise at low flow, electrical interference, grounding), and quantization or resolution limits. Identify the source before filtering: electrical interference needs wiring and grounding fixes, pulsation may need process or installation fixes, and genuine process variability may be information the controller should see.

### Filters and their cost

- **First-order lag (exponential) filter:** the workhorse. One time constant, predictable lag. Transmitter damping is usually this.
- **Moving average:** simple, adds delay of roughly half the window, poor stop-band behaviour.
- **Higher-order (for example Butterworth):** sharper noise removal for a given lag in the pass band, but more phase distortion and possible overshoot in the filtered signal.
- **Derivative filter:** derivative action must always be filtered; the filter time constant caps noise amplification. See [pid-tuning-and-derivative-action.md](pid-tuning-and-derivative-action.md).

Rule of accounting: total measurement lag (sensor + damping + filter + scan + communication) belongs in the loop dynamics. A filter time constant comparable to process dead time materially changes achievable tuning.

## Practical guidance

1. **Start from the loop need.** Fast flow and pressure loops need fast, lightly filtered measurements; slow temperature loops tolerate more filtering. Set damping per loop, never by a site-wide default copied everywhere.
2. **Filter at the source first.** Use transmitter damping or input filtering to stop aliasing, then add controller PV filtering only for the remaining noise that drives valve movement.
3. **Use the minimum filtering that makes the signal usable.** Increase in steps and watch both PV noise and valve travel. If the trend looks calm but the process is known to fluctuate, suspect over-filtering.
4. **Check the scan and update chain.** Controller execution period, I/O update, network and historian rates should each be several times faster than the loop dynamics they serve (rule of thumb, not a standard ratio; verify against loop dynamics and vendor data). A fast controller reading a slow input is a slow loop.
5. **Protect safety and alarm paths.** Filtering suitable for control display may delay alarms or trips. Safety functions need their own response-time budget; excessive damping can prevent a needed response, insufficient damping creates nuisance trips.
6. **Document settings.** Record damping and filter values in the loop file with the reason. Undocumented damping is a classic hidden cause of "untunable" loops after migrations.
7. **Revisit after changes.** Range changes, transmitter replacement, scan changes and historian compression changes all alter effective signal quality.

## Common mistakes

- Maximum damping to make trends look calm, hiding sloshing, cycling or approaching limits.
- Filtering in the historian or display only, while the controller still reacts to raw noise and wears the valve.
- Sampling or compressing so slowly that limit cycles disappear from trends and diagnosis becomes guesswork.
- Adding a PV filter and derivative action together without accounting for combined lag and noise gain.
- Copying damping from a temperature loop to a flow loop during a migration.

## Limits and open questions

- Optimal filter design for a specific spectrum needs measured noise data; this entry gives selection discipline, not coefficients.
- Statistical filters and soft sensors for slow analysers are covered only at principle level here.

## Sources

- Control Global, "Ensuring data integrity in process control: the critical role of signal filtering and damping". https://www.controlglobal.com/control-talk-column/article/55327625/ensuring-data-integrity-in-process-control-the-critical-role-of-signal-filtering-and-damping
- Control Global, "Checklist for Loop Analysis by Trend Charts" (historian compression and time-span requirements). https://www.controlglobal.com/home/blog/11339473/checklist-for-loop-analysis-by-trend-charts
- International Society of Automation (ISA), "How Can We Improve Control Loops with Slow Signal Updates?" https://www.isa.org/web/acom/article/how-can-we-improve-control-loops-with-slow-signal-updates
