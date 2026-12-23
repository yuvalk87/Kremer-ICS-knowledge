# Yokogawa / ENEOS Materials: reinforcement-learning AI in direct control of a distillation column

- **Area:** AI / control systems / case studies
- **Scope:** Public, company-reported field test and subsequent formal adoption of autonomous control AI on one distillation column at one chemical plant in Japan. This entry reports what the companies published; it is not an independent audit and does not generalise the results to other processes.
- **Date or period:** Project August 2020 – February 2022; continuous autonomous operation 17 January – 21 February 2022 (35 days, 840 hours); field test then resumed after a scheduled maintenance shutdown and continued for almost an entire year in total, leading to formal adoption announced 30 March 2023.
- **Industry:** Chemicals (elastomers / synthetic-rubber raw materials).
- **System or process:** Distillation column separation of two substances with similar boiling points (not named in the primary releases), previously controlled manually by experienced operators; Yokogawa CENTUM VP integrated production control system with Factorial Kernel Dynamic Policy Programming (FKDPP) reinforcement-learning AI.
- **Last reviewed:** 2026-12-23
- **Confidence:** medium — dates, duration and headline results are consistent across the two primary company releases, but all performance figures are company-reported, with no independent audit, raw data or baseline methodology published in the cited sources.
- **Reviewer:** Kremer ICS Academy

> **Evidence status, stated plainly:** everything below comes from joint press releases by the participating companies (Yokogawa with JSR in 2022; ENEOS Materials with Yokogawa in 2023) and the academic work they cite. No independent external audit of the 35-day run, the year-long operation or the energy figures was found in the sources reviewed for this entry. Read the numbers as vendor-and-owner-reported results, not as independently verified facts.

## What happened

**The control problem.** In the distillation operation described, operators had to judge valve operation manually to hold liquid level in the column at an appropriate value while maximising use of waste heat as the heat source, keeping product quality within specification. According to the companies, this combination — level, quality, yield and energy saving under disturbances such as rain, snow and sudden atmospheric-temperature changes — was beyond the existing proportional-integral-derivative (PID) control and advanced process control (APC), so experienced personnel performed the control by hand.

**The technology.** FKDPP is a reinforcement-learning algorithm jointly developed by Yokogawa and the Nara Institute of Science and Technology (NAIST) in 2018. Yokogawa defines its "autonomous control AI" as AI that deduces the optimum control method independently and is robust enough to handle, to a certain extent, situations it has not previously encountered. Unlike an advisory system, the AI directly set the manipulated variables (ערכי ההפעלה) — the control outputs — rather than only recommending setpoints to operators.

**How it was introduced.** The 2022 release describes a staged path, and the staging is the most transferable part of the case:

1. A plant model was built in a simulator (Yokogawa OmegaLand) from design information for the plant, and the FKDPP model learned in simulation.
2. The model was assessed against past operating data (stability, behaviour when problems occurred) and then against real-time data (stability, product quality, and whether veteran operators were satisfied with the AI's control instructions).
3. Only then was it connected to the real plant, integrated with the CENTUM VP system, with safety ensured by existing interlocks and other safety functions, cooperation with emergency shutdown (ESD) and fire-and-gas (F&G) systems, and planned responses and an established system for dealing with AI-system malfunctions.

The initiative was selected for the Japanese Ministry of Economy, Trade and Industry's 2020 Projects for the Promotion of Advanced Industrial Safety subsidy program. JSR provided the plant, detailed plant information, challenge definition, engineering connection to CENTUM VP and safety/validity evaluation; Yokogawa provided planning, AI system construction, connection engineering and maintenance.

**The 35-day run.** From 17 January to 21 February 2022 the AI controlled the column continuously for 35 days (840 hours). The companies report that basically no human intervention was required beyond monitoring, that products met rigorous standards and were shipped, and that no off-spec product was produced during the run, eliminating the associated fuel, labour and time losses. Yokogawa described this as a world first for AI directly changing the manipulated variable in a chemical plant, based on its own survey conducted in February 2022 — a company claim, attributed here as such.

**Ownership change and the year-long test.** ENEOS Materials was formed on 1 April 2022 through the sale of JSR's elastomers business unit to ENEOS Corporation, so the plant and the project continued under ENEOS Materials. After a scheduled shutdown for maintenance and repairs, the field test resumed and continued to the March 2023 announcement — described as almost an entire year of controlling the distillation column. The companies report four benefits over that period:

1. **Year-round stability:** stable level control and maximised waste-heat use through winter and summer, with external temperature changes of about 40 °C, with no problems observed and high product quality maintained.
2. **Reduced environmental impact:** steam consumption and CO₂ emissions reduced by 40% compared with conventional manual control. The footnote scopes this figure: it is the comparison against the amount of steam previously used to maintain the liquid level, and the corresponding CO₂ emissions — not a 40% reduction in whole-plant energy.
3. **Lightened workload and improved safety:** elimination of manual operator inputs, reported to reduce workload, human error and mental stress.
4. **Model robustness:** the same AI control model remained in use after plant modifications made during the routine maintenance shutdown.

On 30 March 2023 ENEOS Materials and Yokogawa announced formal adoption of FKDPP for use at the plant, described as the first example in the world of reinforcement-learning AI being formally adopted for direct control of a plant, based on secondary research of publicly available resources by IoT Analytics performed in March 2023. ENEOS Materials said it would look into applying the AI to other processes and plants.

## Why it matters

- It is a documented case of AI in **closed-loop, direct manipulation** of a real chemical process — not offline optimisation, not advisory setpoints — sustained first for 840 continuous hours and then, per the companies, for almost a year across seasons and a maintenance shutdown.
- The target was chosen where conventional automation had already failed to remove the human: a multivariable, disturbance-sensitive operation with conflicting objectives (quality and yield versus energy). That is a more honest test of autonomous control than automating an already-stable loop.
- The introduction path — simulator training, validation on historical and real-time data, operator review of AI instructions, then closed loop inside existing interlocks and safety systems — is a reusable template for how such systems can be brought to a plant without making the AI the safety barrier.
- The reported benefit was not only energy: eliminating off-spec production and manual workload were claimed alongside the steam/CO₂ figure. Engineers evaluating similar projects should expect the value case to be a bundle, and should demand the same scoping footnote for every percentage.

## Contributing factors

**Confirmed by the cited sources:**

- A narrowly scoped, well-instrumented problem: one column, a defined objective set (level, quality, yield, waste-heat use), and an existing DCS with interlocks, ESD and F&G cooperation already in place.
- Simulation-first development: the model learned against a plant simulator built from design information, not by experimenting on the live process.
- Staged validation including veteran-operator judgement of the AI's instructions before closed-loop operation.
- Joint owner–vendor execution over an 18-month project period (August 2020 – February 2022), with government subsidy support, before the 35-day continuous run.
- Reward-function design incorporating process-control knowledge, identified by the NAIST professor quoted in the 2023 release as key to the model's reliability.

**Analysis (interpretation, not stated as fact by the sources):**

- The baseline was manual control, which is both the opportunity (large headroom for consistency and energy saving) and the caveat (the 40% figure is measured against human operation of this specific duty, not against a well-tuned APC).
- Continuity of the same model through a maintenance shutdown suggests the learned policy was not brittle to modest plant changes in this instance; one instance does not establish that property in general.

## Lessons for engineers

- **Pick the right first target:** a persistent manual operation with measurable objectives and rich instrumentation, where PID/APC demonstrably cannot close the loop — not a loop that already performs.
- **Train in simulation, validate in stages:** simulator → historical data → real-time shadow evaluation with operator review → closed loop. Do not skip the stage where operators judge whether the AI's moves make process sense.
- **Keep the AI inside the safeguards:** existing interlocks, ESD and F&G remained the protection layer, with planned responses for AI malfunction. AI may propose and, in a design like this, may manipulate — but only an independent safeguard may stop the process.
- **Scope every percentage:** "40% less steam" meant steam for maintaining liquid level versus manual control. Require the same footnote — baseline, boundary, period — for any AI benefit claim, including your own.
- **Plan for seasons and shutdowns:** the year-long continuation, across roughly 40 °C of ambient variation and a maintenance turnaround, is stronger evidence than the initial 35 days. Judge autonomous control on that timescale.
- **Define the fallback before the trial:** what happens on AI malfunction, sensor failure or out-of-envelope operation, who decides to revert to manual, and how that reversion is tested.

## What remains uncertain

- **No independent audit:** performance, quality and energy figures are company-reported. No raw operating data, third-party verification or peer-reviewed evaluation of the plant trial itself was found in the cited sources; the cited academic papers concern the FKDPP method and simulator studies, not an external audit of this installation.
- **Baseline methodology:** the releases do not publish the baseline period, production rates, feed composition or calculation method behind the 40% steam/CO₂ figure, so it cannot be reproduced or compared with other plants from public information.
- **Exact scope of control:** the number of manipulated variables, sensors and constraints, the control execution interval, and the precise boundary between AI outputs and DCS functions are not disclosed in the primary releases.
- **Generality:** one column, one plant, one owner–vendor team, with subsidy support and 18 months of project work. Transfer cost and performance on other processes are not established by this case.
- **"World first" claims** rest on Yokogawa's own February 2022 survey and on IoT Analytics secondary research in March 2023, as the releases themselves state.
- **Long-term operation after formal adoption** (model retraining, drift, incidents, expansion to other units) is not covered by the cited sources and would need newer primary reporting.

## Sources

- Yokogawa Electric Corporation and JSR Corporation, "In a World First, Yokogawa and JSR Use AI to Autonomously Control a Chemical Plant for 35 Consecutive Days," press release, 22 March 2022. https://www.yokogawa.com/au/news/press-releases/2022/2022-03-22/
- ENEOS Materials Corporation and Yokogawa Electric Corporation, "In a World First, Yokogawa's Autonomous Control AI Is Officially Adopted for Use at an ENEOS Materials Chemical Plant," press release, 30 March 2023 (ENEOS Materials site). https://www.eneos-materials.com/english/information/2022/20230330_01.html
- ENEOS Materials Corporation and Yokogawa Electric Corporation, same announcement, 30 March 2023 (Yokogawa site). https://www.yokogawa.com/vn/news/press-releases/2023/2023-03-30/
- Background method reference cited by Yokogawa: "Factorial Kernel Dynamic Policy Programming for Vinyl Acetate Monomer Plant Model Control," IEEE International Conference on Automation Science and Engineering, 2018. https://ieeexplore.ieee.org/document/8560593/
- Background simulator-study reference cited by Yokogawa: "Scalable Reinforcement Learning for Plant-wide Control of Vinyl Acetate Monomer Process," *Control Engineering Practice*, vol. 97, April 2020. https://www.sciencedirect.com/science/article/pii/S0967066120300186
