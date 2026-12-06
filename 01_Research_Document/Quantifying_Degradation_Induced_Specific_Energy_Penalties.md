# Quantifying Degradation-Induced Specific Energy Penalties in Industrial Pumping Systems: An Experimental Association Study and a Provisional Physics-Based Triplex-Pump Simulation

> **Authoritative consolidated research record**  
> Prepared from the research evidence, source files, corrected pipelines, model outputs, phase reports, tests, references, and provenance records audited during this session (24 November 2026).

## Table of contents

1. [Research overview](#1-research-overview)
2. [Evidence boundary and terminology](#2-evidence-boundary-and-terminology)
3. [Literature review](#3-literature-review)
4. [Experimental research: UCI/ZeMA](#4-experimental-research-ucizema)
5. [Triplex-pump simulation research](#5-triplex-pump-simulation-research)
6. [Complete quantitative results](#6-complete-quantitative-results)
7. [Scientific interpretation](#7-scientific-interpretation)
8. [Research contribution and provenance](#8-research-contribution-and-provenance)
9. [Equations and technical reference](#9-equations-and-technical-reference)
10. [Figures and tables inventory](#10-figures-and-tables-inventory)
11. [References](#11-references)
12. [Limitations and unresolved issues](#12-limitations-and-unresolved-issues)
13. [Reproducibility guide](#13-reproducibility-guide)
14. [Research history and phase progression](#14-research-history-and-phase-progression)
15. [Audit, cleanup, and preservation record](#15-audit-cleanup-and-preservation-record)

---

## 1. Research overview

### 1.1 Abstract-style summary

This project contains two deliberately separate evidence streams. The first is a corrected statistical analysis of the public UCI/ZeMA hydraulic condition-monitoring dataset. The dataset contains 2,205 labelled 60-second hydraulic cycles, multirate sensor signals, four component-condition variables, and a source stable flag. The corrected pipeline preserves source-row cycle identifiers, rejects alignment errors, computes each leakage class from its own observations, separates the historical energy-to-hydraulic-work ratio from a volume-normalised specific-energy metric, and uses equal-stratum bootstrap uncertainty. Among 1,449 source-marked stable cycles and 48 fully matched operating strata, the severe-leakage-minus-no-leakage association was 0.448033 in `R_EH` (95% bootstrap interval [0.281447, 0.629047]) and 1.681647 kWh/m3 in `SEC_V` (95% interval [1.035181, 2.377836]) under the canonical trapezoidal integration. These are observational associations with labelled test-rig conditions, not causal leakage effects, measured efficiency losses, or validation of a CAT pump model.

The second stream is a provisional numerical study using the MathWorks `sm_pump_triplex` Simscape example and a CAT 1051-like parameterisation. The model contains three 120-degree-phased plungers, a coupled mechanical/hydraulic network, a system-level motor and drive, and a model-defined seal-leak orifice area. Geometry and ideal displacement are partly consistent with CAT 1051 catalogue values, but the model is not a validated physical CAT 1051 digital twin. Healthy Configuration A and B runs show selected-window numerical repeatability, while longer-run drift prevents a general steady-state or physical-accuracy claim. In Configuration A, the model-defined leakage-area sweep reduced delivered flow from 0.000627404311 to 0.000579392526 m3/s, reduced model hydraulic power from 464.5169 to 427.4979 W, and increased model-derived SEC from 0.2746181 to 0.2955989 kWh/m3. Configuration B degradation was not completed; no B degradation result is claimed.

The defensible contribution is an evidence-bounded consolidation: corrected and reproducible analysis of an experimental association, a controlled numerical sensitivity demonstration in a provisional triplex-pump model, explicit equations and provenance, and strict separation between observational association, numerical verification, and physical validation.

### 1.2 Motivation and problem statement

Industrial pump energy performance can change through leakage, wear, valve behaviour, friction, control interactions, pressure changes, off-design operation, and system modifications. Specific energy is useful because it relates energy input to delivered service, but it does not identify a unique cause. Triplex reciprocating pumps add periodic flow, pressure pulsations, compressibility, check-valve dynamics, multi-plunger interaction, mechanical storage, and speed-control effects.

The project therefore asks two bounded questions: (1) whether leakage-labelled conditions in UCI/ZeMA cycles are associated with derived energy-related metrics after correcting the analysis; and (2) how a provisional CAT 1051-like triplex model responds to a controlled model-defined leakage parameter.

### 1.3 Objectives and scope

Objectives were to audit and correct the UCI/ZeMA pipeline; preserve source cycle identity; define `R_EH` and `SEC_V`; quantify matched-stratum effects and uncertainty; audit model geometry, equations, signal paths, and operating conditions; quantify completed Configuration A sensitivity; record healthy numerical repeatability and drift; and preserve reproducibility and provenance.

Included are seal leakage as the first simulation fault, healthy configurations A and B, completed Configuration A sensitivity, UCI/ZeMA stable-cycle analysis, model and manufacturer audits, numerical outputs, figures, literature, and phase history. Deferred or excluded are bearing wear, inlet restriction, a completed duty-restoring Configuration B degradation matrix, physical CAT 1051 testing, calibration to measured torque/power/leakage, operating-point optimisation, and universal generalisation to industrial pumps.

### 1.4 Research questions

1. Are UCI/ZeMA leakage labels associated with `R_EH` and `SEC_V` after cycle-index and matching corrections?
2. How does the CAT-like model respond to the completed Configuration A seal-leak area sweep?
3. Are the selected numerical outputs repeatable under fixed settings and windows?
4. What do the two streams establish, and where must their interpretations remain separate?

### 1.5 Main contributions and evidence limits

Supported contributions are: a forensic audit of the original experimental defects; a separate corrected and tested analysis pipeline; regenerated matched-stratum results; an audit of CAT-like geometry, kinematics, hydraulic equations, speed references, and energy signals; a completed Configuration A model sensitivity study; selected-window numerical repeatability; and explicit evidence/provenance boundaries.

The work does **not** establish a causal leakage effect, a measured CAT leakage flow, a physical CAT 1051 degradation curve, a validated digital twin, a universal industrial-pump penalty, a completed Configuration B degradation result, or physical accuracy from numerical repeatability.

## 2. Evidence boundary and terminology

The UCI/ZeMA stream is a public hydraulic test-rig dataset with measured multirate signals and source labels. The CAT-like stream is an executable model with model-defined parameters and logged signals. They concern different systems and data-generating processes. The experimental dataset does not validate the simulation; the simulation does not causally explain the experiment.

Use **association** for the UCI/ZeMA result; **model-defined leakage area** for `leak_cyl_area_WKSP`; **model-derived electrical power** for 24 V times model current; **model hydraulic power** for differential model pressure times delivered model flow; **numerical repeatability** for agreement between repeated numerical runs; and **physics-based simulation framework** rather than digital twin or validated model.

## 3. Literature review

Industrial pump assessments are system-level. Kaya et al. [1] documented low industrial pump/motor efficiency and maintenance opportunities. Cardoso et al. [2] used specific consumption in water-supply pump groups and showed that efficiency gaps combine oversizing, valves, operating point, and maintenance. Johnson et al. [3] linked maintenance and operating strategies to wastewater-pump energy performance. DOE/Hydraulic Institute [9,10] and ISO/ASME 14414 [11] support explicit boundaries, useful-service accounting, and measured flow/head/input energy.

Hieninger et al. [4], Lavric et al. [5], and Zhu and Wang [8] show that model-based efficiency assessment and optimisation are established but distinct from degradation identification. Aakre et al. [14] provide triplex-pump efficiency and pulsation precedent. Wang et al. [15] and Wang et al. [19] show that valve dynamics, compressibility, and cylinder interaction affect reciprocating-pump performance.

Clearance and leakage mechanisms are documented by Li [7], Zhao et al. [16], Bergada et al. [17], and Pathak et al. [18]. These works support leakage as a plausible performance mechanism, but not this project's physical CAT-specific penalty. Bedotti et al. [20] support energy-based condition monitoring, while UCI/ZeMA studies [30–39] are primarily classification, sensor-fault, feature-extraction, and diagnosis studies. The corrected analysis is an energy-metric reinterpretation, not a replacement for classification.

Verification/validation literature [27–29] requires separating numerical consistency from comparison to physical data. Digital-twin literature [21–26] associates the term with physical/virtual connection, data exchange, calibration, or monitoring. This project has no connected CAT 1051 asset and no physical calibration; “physics-based simulation framework” is the defensible term.

The gap addressed is methodological: transparent separation of observational association in a hydraulic test rig from controlled numerical sensitivity in a provisional triplex model, with explicit provenance and validation limits. It is not a claim of a new physical law or universal degradation relationship.

## 4. Experimental research: UCI/ZeMA

### 4.1 Dataset and variables

Authoritative consolidated source directory: `02_Experimental_Study/original_data/`. The preserved processed evidence is under `02_Experimental_Study/processed_data/`.

The dataset contains 2,205 cycles of 60 seconds, 17 channels at 1, 10, and 100 Hz, and profile variables for cooler, valve, pump leakage, accumulator, and stable status. `profile.txt` is 2,205 x 5; `EPS1.txt` is 2,205 x 6,000; `FS1.txt` is 2,205 x 600; `PS1.txt` is 2,205 x 6,000. EPS1 and PS1 are 100 Hz; FS1 is 10 Hz. Native units are W, L/min, and bar respectively.

Leakage labels are 0 (none), 1 (weak), and 2 (severe). They are source condition labels, not direct leakage-flow measurements, and the rig is not established as a CAT 1051 triplex pump.

### 4.2 Original defects and corrected pipeline

The original `platform.sec_volume.py` snapshot is not included in this GitHub checkout. Its historical path and SHA-256 (`232351af31f7780d3b26763801896ae04170068f63cacb97b4add9356798dda4`) are retained here as provenance.

Confirmed defects were: stable-cycle/raw-sensor index drift after filtering; reuse of weak-class indices for severe calculations; duplicated weak/severe outputs; incomplete power-flow decomposition; and undocumented separation of historical `R_EH` from loaded-window SEC.

The corrected implementation is `02_Experimental_Study/analysis_pipeline/uci_pipeline.py`. It retains source-row `cycle_id`, checks shapes, finite values, categories, IDs and alignment, assigns run IDs before filtering, computes each leakage class from its own rows, matches strata on cooler/valve/accumulator, retains only strata containing all three classes, explicitly converts units, and uses deterministic 10,000-replicate bootstrap with seed 20261123.

### 4.3 Cycle accounting and matching

There are 2,205 total cycles, 1,449 stable cycles, and 756 excluded unstable cycles. Stable counts are 489 class 0, 480 class 1, and 480 class 2. All 48 stable strata contain all three classes. The corrected contrast is the mean of stratum-level class differences, not an unqualified pooled difference.

### 4.4 Metric definitions

Historical full-cycle ratio:

\[
R_{EH}=\frac{\int EPS1(t)\,dt}{\int PS1(t)FS1(t)\,dt}.
\]

FS1 is linearly interpolated to the 100 Hz PS1 time grid; pressure is converted from bar to Pa and flow from L/min to m3/s. The separate loaded-window metric uses [10.0, 59.9] s:

\[
SEC_V=\frac{E_e/(3.6\times10^6)}{V_{loaded}}\quad [kWh/m^3].
\]

`R_EH` is an energy-to-pressure-flow-work ratio. `SEC_V` is energy per delivered volume. They are not interchangeable.

For matched stratum s, \(\Delta_{k-0,s}=\bar M_{k,s}-\bar M_{0,s}\), and the reported effect is the mean across 48 matched strata. Bootstrap resamples these stratum contrasts. The interval is finite matched-stratum uncertainty, not a causal or population-generalisation interval.

### 4.5 Experimental results

| Metric | Leakage | n | Mean | Sample SD | Median | Minimum | Maximum |
|---|---:|---:|---:|---:|---:|---:|---:|
| `R_EH` | 0 | 489 | 1.502657 | 0.316605 | 1.450373 | 1.433978 | 4.777432 |
| `R_EH` | 1 | 480 | 1.850288 | 0.677829 | 1.511839 | 1.491189 | 4.907574 |
| `R_EH` | 2 | 480 | 1.951433 | 0.755059 | 1.547041 | 1.501498 | 5.093114 |
| `SEC_V` | 0 | 489 | 5.300555 | 1.260869 | 5.087313 | 4.927366 | 19.085014 |
| `SEC_V` | 1 | 480 | 6.607105 | 2.590532 | 5.394609 | 5.138495 | 19.365529 |
| `SEC_V` | 2 | 480 | 6.983220 | 2.909476 | 5.506805 | 5.085371 | 19.744088 |

| Metric | Contrast | Matched strata | Mean difference | SD of contrasts | 95% bootstrap CI |
|---|---|---:|---:|---:|---|
| `R_EH` | weak - no leakage | 48 | 0.346888 | 0.526496 | [0.205998, 0.501371] |
| `R_EH` | severe - no leakage | 48 | 0.448033 | 0.622430 | [0.281447, 0.629047] |
| `SEC_V` | weak - no leakage | 48 | 1.305532 kWh/m3 | 2.032598 | [0.761736, 1.902702] kWh/m3 |
| `SEC_V` | severe - no leakage | 48 | 1.681647 kWh/m3 | 2.413714 | [1.035181, 2.377836] kWh/m3 |

Loaded-window canonical `SEC_V` is 1.681647 kWh/m3 [1.035181, 2.377836]; an alternate full-cycle window gives 1.913719 kWh/m3 [1.188212, 2.701610].

### 4.6 Interpretation, limitations, and reproduction

The supported statement is: stable UCI/ZeMA cycles assigned to weak or severe leakage conditions have higher derived `R_EH` and `SEC_V` than matched no-leakage cycles. Do not write that leakage caused the effect, that the data measure physical leakage flow, that the effect is measured efficiency, or that it validates the CAT model.

Limitations include source labels rather than leakage flow; a different, non-CAT system; possible within-run dependence; inherited stable flags; sensor/interpolation/boundary dependence; and no direct efficiency measurement. The historical block-Welch inference is not the corrected primary inference.

Reproduction from the consolidated project root is intended with:

```bash
cd /home/singh/Documents/Industrial_Pump_Energy_Degradation_Research
PYTHONPATH=02_Experimental_Study python3 -m analysis_pipeline.run_uci_analysis --data-dir 02_Experimental_Study/original_data --output-dir 02_Experimental_Study/processed_data/rerun
PYTHONPATH=02_Experimental_Study python3 -m pytest 02_Experimental_Study/tests -q
```

Expected outputs include cycle metrics, matched strata, class summaries, uncertainty, robustness, figures, execution manifest, and output hashes.

## 5. Triplex-pump simulation research

### 5.1 Model architecture and source

The model is MathWorks `sm_pump_triplex`, archive 25.2.2.7, in `external_engineering_data/mathworks_triplex_repo` and `Simscape-Triplex-Pump-25.2.2.7`. It contains three 120-degree-phased plungers, crank and rods, check valves, hydraulic chambers/pipes/reservoirs, a system-level motor/drive, controller, logging, and fault primitives. The source example is reused external work; the project contribution is the audit and sensitivity study, not the model itself.

### 5.2 Manufacturer values, model assumptions, and calculations

| Quantity | Manufacturer/reference | Model/calculated value | Status |
|---|---:|---:|---|
| Plungers | 3 | 3 | agreement |
| Bore | 24 mm | 24 mm | agreement |
| Stroke | 30 mm | 30 mm from 15 mm throw | agreement |
| Rated speed | 958 rpm | 958 rpm parameter; B reference 1028.0298 rpm | B meaning unresolved |
| Rated flow | 38 L/min | ideal 39.005009 L/min at 958 rpm | theory-level proximity |
| Pressure range | 6.9-152 bar | model source differential 7 bar | not validation |
| Shaft diameter | 30 mm catalogue | 60 mm model primitive implied by 30 mm radius | difference |
| Gear ratio | not supplied | 2 | model-defined |
| DC source | not a CAT specification | 24 V | model-defined |
| Seal area | no CAT datum | 1e-9 to 3.6e-6 m2 | model-defined |

For bore D = 0.024 m and stroke S = 0.030 m:

\[
V_{rev}=\frac{\pi D^2}{4}S=4.071504079052\times10^{-5}\ m^3/rev.
\]

\[
Q_{ideal}=V_{rev}N/60.
\]

At 958 rpm, ideal flow is 39.005009 L/min; at 1028.0298 rpm it is 41.856275 L/min. The 958-rpm result is 2.64% above the catalogue 38 L/min; this is geometric/theory consistency, not validation.

### 5.3 Configurations and speed relationship

Configuration A uses `TRP_Par.Spec.target_spd` (958 rpm). Configuration B uses `TRP_Par.Spec.target_spd*1.0731` (1028.0298 rpm). The model's gear ratio is 2. Preserved verification found `wMotor_sim` approximately 1912.016 rpm and crank speed approximately 956.008 rpm in the settled window, ratio 2.0000. The multiplier's engineering rationale remains unresolved.

### 5.4 Environment and signal definitions

The preserved MATLAB session used R2026b Update 2 with Simulink, Simscape, Simscape Electrical, Simscape Multibody, Simscape Fluids, and related products. The archive declares compatibility through R2025b. The `forcesPS` build fails on R2026b because the installed release lacks the `foundation.hydraulic` namespace, although direct simulations completed. R2025b/R2026b equivalence is unverified.

Model electrical power is a 24 V DC source times the series current sensor. It is not measured AC facility power or CAT motor-terminal power. Model hydraulic power is differential pressure times delivered outlet flow. Model SEC is:

\[
SEC_{model}=\frac{\bar P_e}{3.6\times10^6\bar Q}\quad [kWh/m^3].
\]

`P_h/P_e` is an internal diagnostic, not physical efficiency. Direct leakage flow, complete energy closure, and complete torque balance are unavailable.

### 5.5 Leakage parameter and healthy qualification

V4 varies `leak_cyl_area_WKSP`, an isothermal-liquid orifice area on Plunger 1. Values are 1e-9, 4e-7, 1.2e-6, 2.4e-6, and 3.6e-6 m2. The 1e-9 value is a near-zero model convention, not proven zero or physically healthy.

V3C contains three independently initialized 30-second healthy runs per configuration with zero selected-window variation. This establishes numerical repeatability under those settings and windows. It does not establish physical accuracy or general steady state. Other drift work found long-run drift, including a 30-second post-processed maximum drift of about 1.9037%, and incomplete torque-balance evidence.

### 5.6 Configuration A results

| Level | Area m2 | Flow m3/s | dp Pa | Hydraulic W | Electrical W | SEC kWh/m3 | SEC change |
|---|---:|---:|---:|---:|---:|---:|---:|
| Healthy | 1.0e-9 | 0.000627404311 | 740094.679 | 464.516900 | 620.267686 | 0.274618100 | 0% |
| Low | 4.0e-7 | 0.000622176968 | 739803.959 | 460.468996 | 619.960240 | 0.276788095 | +0.7902% |
| Moderate | 1.2e-6 | 0.000611179854 | 739159.938 | 451.953744 | 619.242390 | 0.281442155 | +2.4847% |
| High | 2.4e-6 | 0.000595117415 | 738214.815 | 439.562805 | 618.007695 | 0.288462074 | +5.0413% |
| Upper | 3.6e-6 | 0.000579392526 | 737314.066 | 427.497932 | 616.564115 | 0.295598928 | +7.6400% |

Upper versus near-zero changes are: flow -7.6524%; differential pressure -0.3757%; hydraulic power -7.9693%; electrical-power proxy -0.5971%; SEC +7.6400%; hydraulic-to-electrical diagnostic 74.8897% to 69.3355%. All A levels passed the selected within-run 0.5% and 2.0% window criteria; high leakage was repeated three times with zero selected-window variance.

This establishes a monotonic model response, not a physical CAT leakage penalty.

### 5.7 Configuration B status

No degraded B case completed. The healthy B V4 attempt was blocked by exit 137; low, moderate, and high B degradation cases were not completed. No B degradation flow, power, SEC, convergence, repeatability, or inference may be claimed.

### 5.8 Simulation failures and unresolved cases

Follow-up execution on R2026b loaded the consolidated model and completed accepted non-destructive 3-second healthy baseline runs at 958 rpm and 1028.0298 rpm; outputs are preserved under `06_Reproducibility/execution_records/`. This verifies model execution and metric extraction, not physical accuracy. Unresolved issues are the `forcesPS` build failure on R2026b; release equivalence; the 1.0731 rationale; long-run speed/power drift; unavailable direct leakage flow; incomplete energy closure; incomplete torque balance; model-defined source/friction/mass/inertia/controller parameters; and incomplete Configuration B.

## 6. Complete quantitative results

### 6.1 Experimental accounting

| Quantity | Value | Evidence status |
|---|---:|---|
| Total cycles | 2,205 | corrected pipeline authoritative |
| Stable cycles | 1,449 | regenerated output authoritative |
| Excluded cycles | 756 | derived count |
| Stable class counts | 489 / 480 / 480 | regenerated output authoritative |
| Matched strata | 48 | regenerated uncertainty output authoritative |
| Bootstrap replicates | 10,000 | pipeline constant |
| Bootstrap seed | 20261123 | pipeline constant |

### 6.2 Simulation operating points and repeatability

| Quantity | Value |
|---|---:|
| Bore | 24 mm |
| Stroke | 30 mm |
| Crank throw | 15 mm |
| Target speed | 958 rpm |
| B reference | 1028.0298 rpm |
| Gear ratio | 2 |
| DC source | 24 V |
| Model pressure source | 7 bar |
| Ideal displacement | 4.071504079052e-5 m3/rev |
| Ideal flow at 958 rpm | 39.005009 L/min |
| Ideal flow at 1028.0298 rpm | 41.856275 L/min |

Three-run healthy A and B V3C selected windows were numerically repeatable. Long-run convergence gates did not establish general periodic steady state. Numerical repeatability is not physical accuracy.

## 7. Scientific interpretation

The experimental stream supports a matched association between labelled leakage conditions and higher derived energy-related metrics. It does not identify a causal effect, a measured physical leakage flow, or a CAT-specific penalty.

The simulation stream supports a monotonic sensitivity of this model branch to a model-defined seal-orifice area. It does not validate CAT 1051 hardware, identify a physical seal area, or establish that a real pump would incur the same percentage change.

The streams complement each other as an evidence-bounded methodological study: the experiment supplies real sensor-data association, while the model supplies controlled parameter sensitivity. They must not be treated as mutually validating because system, labels, signals, leakage semantics, operating point, and uncertainty are different.

Potential applications are maintenance screening, energy-per-service monitoring, design of future physical triplex tests, and disciplined model-based fault studies. In practice, SEC must be interpreted with flow, pressure, speed, temperature, controls, and maintenance context.

## 8. My research contribution and provenance

The materials attribute the project to Ashmit Singh and Arushi Mehrotra, but the handoff workspace has no complete task-by-task contribution log. The conservative attribution is: the project developed the research framing; corrected and tested the experimental analysis; regenerated effects and uncertainty; audited the CAT-like model; performed/preserved the model calculations and completed A sensitivity study; documented reproducibility, figures, limitations, and provenance.

Reused material includes the UCI/ZeMA dataset, original `platform/sec_volume.py`, MathWorks model and scripts, CAT Pumps catalogue/CAD files, and literature. The MathWorks repository has external commit `b5603d1 2026-05-16 Steve Miller Initial commit R2026a`. The local handoff package is not itself a Git repository; phase history is represented by dated files, changelogs, manifests, hashes, and result directories.

Do not claim ownership of the external model or dataset, physical CAT validation, measured CAT leakage flow, causality from labels, or completed B degradation.

## 9. Equations and technical reference

Unit conversions:

\[
Q_{m^3/s}=Q_{L/min}\frac{10^{-3}}{60},\qquad p_{Pa}=p_{bar}10^5.
\]

Uniform integration:

\[
\int x(t)dt\approx\frac{1}{f_s}\sum_i x_i.
\]

Hydraulic work and energy:

\[
W_h=\sum_i p_iq_i\Delta t,\qquad E_e=\sum_iP_{e,i}\Delta t.
\]

Model hydraulic power and electrical proxy:

\[
P_h=\Delta pQ,\qquad P_e=V_{DC}I.
\]

General hydraulic power is \(P_h=\rho gQH\) when a head boundary is used. The model uses differential pressure times delivered flow.

Energy balance:

\[
E_{in}-E_{out}=E_{loss}+\Delta E_{stored}.
\]

The current instrumentation cannot calculate complete losses or stored-energy changes, so closure is not evaluated. Mass balance is \(Q_{in}=Q_{useful}+Q_{leak,return}+dV_{stored}/dt\); direct leakage and complete storage terms are unavailable.

Relative change:

\[
\%\Delta X=100\frac{X_{degraded}-X_{reference}}{X_{reference}}.
\]

A numerical repeatability result means repeated runs agree under fixed settings and windows; it does not imply equality with physical observations.

## 10. Figures and tables inventory

Relevant figures are `07_Figures_And_Tables/experimental/crank_speed_full_run.png`, `07_Figures_And_Tables/simulation/sm_pump_triplex_top_level.png`, `07_Figures_And_Tables/simulation/healthy_diagnostics_current_preserved.png`, `07_Figures_And_Tables/experimental/R_EH_by_leakage_class.svg`, and `07_Figures_And_Tables/experimental/SEC_V_by_leakage_class.svg`. Additional healthy-run diagnostics are under `99_Archive/historical_results/healthy_baseline_validation/`. They show crank diagnostics, model architecture, healthy-run diagnostics, or corrected experimental class summaries. The experimental SVGs and A sweep table are strongest publication candidates after captioning and final limitation review. Healthy plots require drift and numerical-status annotation. No missing screenshots should be fabricated; the visual evidence index records nine requested IDs and no received screenshots.

Important tables are `class_summary.csv`, `matched_strata.csv`, `uncertainty_summary.csv`, `robustness_summary.csv`, `V4_03_configuration_A_results.csv`, `V4_04_configuration_B_results.csv`, `V3C_02_run_manifest.csv`, `V2_01_authoritative_model_parameters.csv`, and `energy_balance.csv`. The first four are corrected experimental outputs; the V4/V3C/V2 files are simulation evidence; `energy_balance.csv` is diagnostic and not a closed balance.

## 11. References

1. Kaya et al. (2008), “Energy efficiency in pumps,” *Energy Conversion and Management* 49(6), 1662–1673. https://doi.org/10.1016/j.enconman.2007.11.010
2. Cardoso et al. (2017), “Assessment of pump's performance in water supply systems,” *European Journal of Sustainable Development* 6(2), 217–226. https://doi.org/10.14207/ejsd.2017.v6n2p217
3. Johnson, Simon, and Slocum (2021), “Data analytics and pump control in a wastewater treatment plant,” *Applied Energy* 299, 117289. https://doi.org/10.1016/j.apenergy.2021.117289
4. Hieninger, Schmidt-Vollus, and Schluecker (2021), “Improving energy efficiency of individual centrifugal pump systems,” *Applied Energy* 304, 117311. https://doi.org/10.1016/j.apenergy.2021.117311
5. Lavric, Drobnic, and Fiser (2024), “Model-based assessment of energy efficiency in industrial pump systems,” *Applied Sciences* 14(22), 10430. https://doi.org/10.3390/app142210430
6. Duran-Sarmiento et al. (2022), “Performance analysis of PKM 60 peripheral pumps as a consequence of impeller wearing,” *IOP Conference Series MSE* 1253, 012010. https://doi.org/10.1088/1757-899X/1253/1/012010
7. Li (2012), “Effect of oil viscosity and wear-ring clearance,” *ASME Journal of Fluids Engineering* 134(1), 014501. https://doi.org/10.1115/1.4005671
8. Zhu and Wang (2023), “Energy savings bottleneck diagnosis,” *Energy* 263, 126119. https://doi.org/10.1016/j.energy.2022.126119
9. U.S. DOE and Hydraulic Institute (2006), *Improving Pumping System Performance*, 2nd ed. https://www.energy.gov/sites/prod/files/2014/05/f16/pump.pdf
10. U.S. DOE (2005), *Test for Pumping System Efficiency*, DOE/GO-102005-2158. https://www1.eere.energy.gov/manufacturing/tech_assistance/pdfs/test_pumping_system__pumping_systemts4.pdf
11. ISO/ASME (2019), *ISO/ASME 14414:2019 - Pump system energy assessment*. https://www.iso.org/standard/71534.html
12. CAT Pumps (2020), *Model 1051 data sheet*, PN 99DAT017 Rev G. https://www.catpumps.com/sites/default/files/2020-09/1051_G_0.pdf
13. MathWorks (2024), *Simscape Triplex Pump with Faults*, archive 25.2.2.7. https://github.com/mathworks/Simscape-Triplex-Pump
14. Aakre, Anderson, and Brooks (2021), “Volumetric efficiency and pressure pulsations of a triplex reciprocating supercritical CO2 pump,” *The Journal of Supercritical Fluids* 168, 105072. https://doi.org/10.1016/j.supflu.2020.105072
15. Wang et al. (2015), “Dynamic behavior of reciprocating plunger pump discharge valve,” *PLOS ONE* 10(10), e0140396. https://doi.org/10.1371/journal.pone.0140396
16. Zhao et al. (2025), “Flow characteristics of asymmetric plunger pairs,” *ASME Journal of Tribology* 147(4), 044102. https://doi.org/10.1115/1.4066953
17. Bergada et al. (2012), “A complete analysis of axial piston pump leakage,” *Applied Mathematical Modelling* 36(4), 1731–1751. https://doi.org/10.1016/j.apm.2011.09.016
18. Pathak et al. (2024), “The effect of increasing eccentricity and leakage,” *Proceedings IMechE Part C* 238(20), 9909–9923. https://doi.org/10.1177/09544062241262898
19. Wang et al. (2026), “Effects of inter-cylinder interaction,” *Journal of Applied Fluid Mechanics* 19(11). https://doi.org/10.47176/jafm.19.11.4390
20. Bedotti et al. (2018), “Condition monitoring based on thermodynamic efficiency,” *BATH/ASME FPMC*, V001T01A004. https://doi.org/10.1115/FPMC2018-8808
21. Grieves and Vickers (2016), “Digital twin,” Springer chapter. https://doi.org/10.1007/978-3-319-38756-7_4
22. Kritzinger et al. (2018), “Digital twin in manufacturing,” *IFAC-PapersOnLine* 51(11), 1016–1022. https://doi.org/10.1016/j.ifacol.2018.08.474
23. Jones et al. (2020), “Characterising the digital twin,” *CIRP JMST* 29, 36–52. https://doi.org/10.1016/j.cirpj.2020.02.002
24. Peng et al. (2026), “Digital twin architectures for industrial pumps,” *Physics of Fluids* 38(8), 081304. https://doi.org/10.1063/5.0345480
25. Zhou et al. (2024), “Digital twin-based pump station scheduling,” *Water Resources Management* 38(8), 2773–2789. https://doi.org/10.1007/s11269-024-03791-2
26. Aguilera et al. (2024), “Real-time monitoring and optimization of a large-scale heat pump,” *Applied Energy* 365, 123274. https://doi.org/10.1016/j.apenergy.2024.123274
27. Oberkampf and Trucano (2002), “Verification and validation in computational fluid dynamics,” *Progress in Aerospace Sciences* 38(3), 209–272. https://doi.org/10.1016/S0376-0421(02)00005-2
28. Eca, Dowding, and Roache (2022), “Interpretation and scope of V&V 20,” *ASME J. VVUQ* 7(2), 021005. https://doi.org/10.1115/1.4053854
29. ASME (2009), *ASME V&V 20-2009*. https://www.asme.org/codes-standards/find-codes-standards/v-v-20-standard-for-verification-validation-computational-fluid-dynamics-heat-transfer
30. Helwig, Pignanelli, and Schutze (2015), “Condition monitoring of a complex hydraulic system,” IEEE I2MTC, 210–215. https://doi.org/10.1109/I2MTC.2015.7151267
31. Helwig, Pignanelli, and Schutze (2015), “Detecting and compensating sensor faults,” SENSOR 2015, 641–646. https://doi.org/10.5162/sensor2015/D8.1
32. Schneider, Helwig, and Schutze (2017), “Automatic feature extraction and selection,” *tm* 84(3), 198–206. https://doi.org/10.1515/teme-2016-0072
33. Helwig, Pignanelli, and Schutze (2018), “Condition monitoring of hydraulic systems” [dataset], UCI Repository, dataset 447. https://doi.org/10.24432/C5CW21
34. Schneider, Klein, and Bastuck (2018), “Condition monitoring of hydraulic systems data set at ZeMA,” Zenodo. https://doi.org/10.5281/zenodo.1323611
35. Kim and Heo (2022), “Anomaly detection with feature extraction,” *Sensors* 22(7), 2479. https://doi.org/10.3390/s22072479
36. Konig and Helmi (2020), “Sensitivity analysis of sensors,” *Sensors* 20(11), 3307. https://doi.org/10.3390/s20113307
37. Mallak and Fathi (2021), “Sensor and component fault detection and diagnosis,” *Sensors* 21(2), 433. https://doi.org/10.3390/s21020433
38. Gareev et al. (2021), “Improved fault diagnosis in hydraulic systems,” *Sensors* 21(13), 4410. https://doi.org/10.3390/s21134410
39. Yang et al. (2022), “Current status and applications for hydraulic pump fault diagnosis,” *Sensors* 22(24), 9714. https://doi.org/10.3390/s22249714
40. Welch (1947), “The generalization of Student's problem,” *Biometrika* 34(1–2), 28–35. https://doi.org/10.1093/biomet/34.1-2.28

Bibliographic audit: all 40 records were resolved in the project literature pass. The ISO URL was corrected to `standard/71534.html`; Aguilera et al. was corrected to volume 365/article 123274; UCI DOI metadata and repository release year differ and should be stated consistently.

## 12. Limitations and unresolved issues

Experimental limitations: observational association; labels rather than leakage flow; different system from the CAT model; possible cycle dependence; inherited stable flag; sensor/interpolation/interval dependence; no direct efficiency measurement; no population generalisation.

Simulation limitations: no physical CAT test; no CAT-specific motor/drive/gearbox/bearing/inertia/torque calibration; model-defined 24 V and 7 bar boundaries; model-defined leakage area; no direct leakage flow; unresolved 1.0731 meaning; R2025b/R2026b equivalence unverified; R2026b `forcesPS` build failure; long-run drift; incomplete energy closure and torque balance; incomplete B degradation.

Reproduction limitations: some MATLAB outputs are preserved historical outputs rather than fresh runs; the two 3 s healthy baselines were re-executed on MATLAB R2026b on 24 November 2026, but the full 30 s V3C/V4 sweep was not replayed; the handoff workspace lacks complete local Git history; large MAT/CAD files require substantial storage; the active model copy and hash must be frozen before publication.

## 13. Reproducibility guide

Required experimental software is Python 3.x, NumPy, and Pytest. Simulation requires MATLAB/Simulink, Simscape, Simscape Electrical, Simscape Multibody, Simscape Fluids, and the exact model archive.

Important directories are `/home/singh/Documents/Industrial_Pump_Energy_Degradation_Research`, `02_Experimental_Study/analysis_pipeline`, `02_Experimental_Study/processed_data`, `03_Triplex_Pump_Simulation/model`, `03_Triplex_Pump_Simulation/simulation_results`, `04_Engineering_References/CAT_1051`, and `04_Engineering_References/model_documentation`.

Active MATLAB files include `triplex_healthy_config.m`, `run_healthy_baseline.m`, `run_baseline_3s.m`, `triplex_metrics.m`, `triplex_series.m`, `triplex_summary.m`, `run_leak_sweep.m`, `run_v3c_repeatability.m`, `run_v4_leakage_repeatability.m`, and `plot_healthy_diagnostics.m`. Do not call the copies in `matlab/archive_superseded/`.

Simulation reproduction should freeze the release, model hash, initial state, solver, logging, source voltage, unit fields, and window rule; run healthy qualification; preserve raw signals and manifests; and only then run a declared leakage sweep. Known issues are `forcesPS` build failure, B exit 137, long-run drift, `smiData` setup, `ReturnWorkspaceOutputs`, native Simscape units, and MATLAB Drive path adjustments.

## 14. Research history and provenance

**P1:** inventoried the project, identified the need for pipeline repair, uncertainty, provenance, and separation of evidence streams; concluded that the work was not submission-ready.

**P2:** preserved the original module, identified index/matching/decomposition defects, implemented and tested the corrected pipeline, and regenerated authoritative experimental outputs.

**P3:** created manuscript structure, evidence maps, figure/table plans, claim maps, and terminology controls.

**Literature phase:** assembled and verified 40 references, corrected the ISO URL and Aguilera record, and established the digital-twin and validation boundaries.

**V1:** audited manufacturer references, geometry, architecture, and model/source differences.

**V2:** verified theoretical displacement, ideal flow, pressure-power equation, speed relationship, and model-consistency limits.

**V3/V3C:** documented healthy A/B configurations and selected-window repeatability, while preserving drift and steady-state limitations.

**Drift-resolution phase:** tested run length, initial conditions, solver, dynamics, controller, torque signals, and engineering inputs; concluded that multiple plausible drift causes remain.

**V4:** completed Configuration A five-level leakage sensitivity and high-case repeatability; Configuration B degradation remained incomplete.

**Phase 97 methodology audit:** corrected language for 24 V power proxy, differential hydraulic power, near-zero leakage, startup-contaminated means, and the arithmetic nature of exploratory SEC changes.

Authoritative evidence is raw data plus corrected regenerated outputs for experiment; source model, parameter registers, run manifests, and completed V4 A outputs for simulation; and phase reports for limitations and gates. Historical handoff notes are subordinate where corrected evidence exists.

## 15. Audit, cleanup, and preservation record

The original local audit covered the research workspace, source data, MATLAB materials, paper assets, the MathWorks repository, and CAT 1051 engineering files. It inspected source code, tests, raw data, figures, manifests, MAT outputs, CAD/PDF/TXT engineering material, literature, phase reports, handoff notes, and Git metadata.

At the time of the original local audit, no original dataset, source code, model, simulation result, provenance record, or unique evidence file was deleted or overwritten. For GitHub publication, the IndeCarb materials were copied into `00_Manuscript/InDeCarb2026/`; the remaining historical archive was excluded from the public repository and removed from the local workspace after the upload was verified, at the user's request.

Key source hashes recorded during the audit include:

- `experimental_analysis/uci_pipeline.py`: `9d28ec55610e55b0c1dc20a47cfeb92457d05e4aac13ca226c699f3782d66547`
- `experimental_analysis/tests/test_uci_pipeline.py`: `79dbffc112c64d0787b2f8a861506e819f4b9670dd5e31d49007380206ad9411`
- `results/research_evidence_package/RESEARCH_EVIDENCE_INDEX.csv`: `f7f69b75c45b86b005496e234ae4d2f8f1296cdbdac5d2e58c8bbab372b5c249`
- `matlab/triplex_metrics.m`: `a35a076ad9890f7924c5cea47b2c4f7ad82c970db496ff7d881fb46f68dca335`

The historical evidence package records a pre-copy freeze of 1,896 hashed files plus a header. Its file manifest and checksums include historical archive paths that are not in this GitHub checkout.

### Final evidence status

The project is best described as an experimental association study of energy-related metrics in labelled UCI/ZeMA hydraulic cycles accompanied by a physics-based, CAT 1051-like triplex-pump simulation sensitivity study. Under the canonical trapezoidal integration, the severe-minus-no-leakage effects are `R_EH` 0.448033 [0.281447, 0.629047] and `SEC_V` 1.681647 kWh/m3 [1.035181, 2.377836]. The completed Configuration A sweep changes flow from 0.000627404311 to 0.000579392526 m3/s, hydraulic power from 464.516900 to 427.497932 W, and model SEC from 0.274618100 to 0.295598928 kWh/m3. Neither result should be relabelled as a causal physical penalty, CAT validation, or universal law. Configuration B degradation remains incomplete.
