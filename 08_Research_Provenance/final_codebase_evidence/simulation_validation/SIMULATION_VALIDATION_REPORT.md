# Simscape Simulation Validation Report

**Project:** Hydraulic Leakage and Energy Consumption Study, InDeCarb 2026  
**Review date:** 28 November 2026  
**Scope:** Read-only finalisation of the separate Simscape triplex-pump evidence stream  
**Status:** Audit complete with material evidence limits; no model changes or new simulations were made.

## Executive findings

Configuration A's five-level leakage response is internally consistent with the saved V4 result table and the documented extraction equations. The V4 table shows a monotonic decrease in delivered flow, differential pressure and hydraulic power, a small decrease in source electrical input, and an increase in model-derived SEC_V from 0.274618 to 0.295599 kWh/m³ (+7.6400%) between the `1e-9` and `3.6e-6 m²` area conventions.

The key qualification is that the V4 raw Simscape MAT files, native logged signals and per-window files are absent from both the active V4 results directory and its archived copies. Therefore the five point estimates are **summary-table verified, not independently re-extracted from the V4 simulation outputs**. Their algebraic consistency can be checked: `hydraulic_power_W ≈ dp_Pa × flow_m3s` and `SEC_V ≈ electrical_power_W/(3.6e6 × flow_m3s)`. This is not equivalent to raw-output verification.

The parameter `leak_cyl_area_WKSP` is a run-time orifice-area parameter. The parameter script sets a 3% check-valve-area default and a `1e-9 m²` nominal “No leak” value; the V4 driver explicitly assigns the selected area and enables the “Seal Leak” fault on Plunger 1. The evidence supports describing it as a modelled seal-leak orifice area. It does not support interpreting it as a measured seal clearance or a calibrated physical leak area. The preserved logs did not provide directly extracted leakage flow.

Healthy Config A repeatability is supported by three preserved 30 s runs, whose reported window metrics are identical to the saved precision. The reported crank speed drifts by about 2.117 rpm across the three consecutive late windows within each run (938.204 to 940.322 rpm), despite the 958 rpm target value. The signal-side interpretation of that 958 rpm reference versus logged motor and crank speeds is not established by the saved records. This remains unresolved; do not describe the pump as operating at 958 rpm.

The V4 leakage-response figure in the archive is visually legible but incomplete against the intended figure specification: it plots delivered flow and SEC_V only, omits hydraulic power and electrical input, and does not show uncertainty or run counts. It is also located only in the historical publication package, not in the active simulation figure directory. It should not be represented as an independently validated, final publication figure.

Configuration B has no completed V4 leakage sweep. Its B healthy V4 attempt was blocked by exit code 137, and all B leakage cases are marked not started. The separate V3C B healthy runs are not leakage-degradation evidence and the B speed multiplier has no documented physical rationale in the reviewed active workflow. Recommendation: exclude Configuration B from the paper's simulation results and conclusions; preserve its scripts and historical healthy outputs for provenance.

## 1. Scope and inspected evidence

The audit inspected the active model, current scripts and tables, simulation reports, archived V3C healthy-run exports, archived publication figures and the project's experimental conclusion handoff. No Simscape simulation was launched. No original model, script, result or experimental file was edited.

Key inputs:

- `03_Triplex_Pump_Simulation/model/sm_pump_triplex.slx`
- `03_Triplex_Pump_Simulation/model/Scripts_Data/sm_pump_triplex_param.m`
- `03_Triplex_Pump_Simulation/parameters/triplex_healthy_config.m`
- `03_Triplex_Pump_Simulation/scripts/triplex_metrics.m`
- `03_Triplex_Pump_Simulation/scripts/triplex_series.m`
- `03_Triplex_Pump_Simulation/scripts/run_v4_leakage_repeatability.m`
- `03_Triplex_Pump_Simulation/scripts/run_v3c_repeatability.m`
- `03_Triplex_Pump_Simulation/simulation_results/phase_v4/V4_01_leakage_parameter_audit.md`
- `03_Triplex_Pump_Simulation/simulation_results/phase_v4/V4_02_test_matrix.csv`
- `03_Triplex_Pump_Simulation/simulation_results/phase_v4/V4_03_configuration_A_results.csv`
- `03_Triplex_Pump_Simulation/simulation_results/phase_v4/V4_04_configuration_B_results.csv`
- `03_Triplex_Pump_Simulation/simulation_results/phase_v4/V4_05_energy_and_SEC_analysis.md`
- `03_Triplex_Pump_Simulation/simulation_results/phase_v4/V4_06_convergence_and_repeatability.md`
- Archived healthy Config A V3C `raw_signals.csv`, `three_windows.csv`, `revolution_metrics.csv`, and `simulation_output.mat` for runs 01–03 under `99_Archive/historical_results/cat1051_validation/phase_v3c/simulation_outputs/A/`.
- Archived figure `99_Archive/historical_results/research_evidence_package/04_PUBLICATION_FIGURES/simulation_A_leakage_sensitivity.svg` and `.png`.

The V4 raw-output lookup found no `simulation_output.mat`, `raw_signals.csv`, `three_windows.csv`, or equivalent raw signal export for the five Config A leakage levels. The V4 active results directory and its historical copies contain summary tables and narrative reports only. Consequently, no claim in this report presents V4 summary-table values as independently recomputed from underlying V4 traces.

## 2. Leakage parameter provenance

`model/Scripts_Data/sm_pump_triplex_param.m` defines:

```matlab
TRP_Par.Check_Valve.In.Max_Area = 1e-4;  % m^2
leak_cyl_area_WKSP = TRP_Par.Check_Valve.In.Max_Area*0.03;
leak_cyl_area_WKSP_nominal = 1e-9; % No leak
```

Thus the script's default working area is `3e-6 m²`; the separate nominal healthy convention is `1e-9 m²`, not a literal zero. The V4 driver (`run_v4_leakage_repeatability.m`) computes the selected area as the level factor multiplied by the inlet check-valve maximum area, except for healthy where it uses `1e-9`. For non-healthy runs it calls `sm_pump_triplex_config_model(mdl,'Seal Leak','On, Run Time',1)` and assigns the selected area to base-workspace variable `leak_cyl_area_WKSP`. This identifies the activated fault as the first plunger's Seal Leak option. The archived parameter audit describes the exposed parameter as a fixed-orifice area in the plunger's hydraulic path.

**Supported interpretation:** a run-time geometric area parameter for an idealised/modelled seal-leak orifice associated with Plunger 1 in the V4 sweep. The area levels are a sensitivity convention scaled from the inlet check-valve maximum area.

**Unsupported interpretation:** measured physical seal clearance, CAT 1051 production tolerance, experimentally identified leak area, calibrated leakage coefficient, or a directly measured leak rate. No direct leak-flow series is available in the saved V4 outputs.

The scripts and audit establish the workspace variable → selected V4 fault activation → area assignment chain. The current package does not contain the V4 raw Simscape log to independently trace the resulting orifice flow during those runs. Accordingly the physical flow path is reported at the exposed model/fault level, not as a measured orifice-flow validation.

## 3. Configuration A sweep results

All values below are copied from `V4_03_configuration_A_results.csv`. They are verified against that saved summary table and checked for arithmetic consistency, but cannot be regenerated from missing V4 traces.

| Condition | Area (m²) | Flow (m³/s) | Δp (Pa) | Hydraulic power (W) | Electrical input (W) | Model SEC_V (kWh/m³) | Run count |
|---|---:|---:|---:|---:|---:|---:|---:|
| Healthy convention | 1.0e-9 | 6.27404310741e-4 | 740094.678574 | 464.516899913 | 620.267686356 | 0.274618099675 | 1 |
| Low | 4.0e-7 | 6.22176968309e-4 | 739803.958592 | 460.468996157 | 619.960240472 | 0.276788095157 | 1 |
| Moderate | 1.2e-6 | 6.11179853526e-4 | 739159.937655 | 451.953744052 | 619.242389660 | 0.281442154732 | 1 |
| High | 2.4e-6 | 5.95117415415e-4 | 738214.814586 | 439.562805497 | 618.007694698 | 0.288462074267 | 3 |
| Upper | 3.6e-6 | 5.79392526389e-4 | 737314.066377 | 427.497931845 | 616.564114951 | 0.295598928029 | 1 |

Across the endpoints of the reported sweep:

- Delivered flow: −7.6524%.
- Differential pressure: −0.3757%.
- Hydraulic power: −7.9693%.
- Source electrical input: −0.5971%.
- Model SEC_V: +7.6400% (difference in the last decimal place from the prior report's rounded +7.6389%; exact recomputation from the CSV values gives approximately +7.6400%).

Trend checks on the saved rows: flow, differential pressure, hydraulic power and electrical input decrease monotonically; model SEC_V increases monotonically. The response is not exactly linear with area: the increments in flow loss and SEC change per area step are not constant. Five sparse points and mostly single-run levels are insufficient to characterize a physical response law or establish a general nonlinear constitutive relationship. A descriptive statement that the tabulated response is non-proportional over these points is supportable; a mechanistic nonlinear law is not.

Hydraulic power is internally consistent with `Δp × Q` (small differences may arise from averaging `Δp·Q` rather than multiplying separate means). SEC is consistent with `P_e/(3.6e6×Q)`, the steady-window equivalent of energy divided by delivered volume. The original source computes time integrals of instantaneous products and ratios from the logged traces; missing raw V4 data prevent checking whether table entries use identical integration weights and boundaries beyond the saved code/report description.

## 4. Electrical input, hydraulic power, flow and SEC definitions

In `triplex_metrics.m`, the extracted signals are:

- Delivered flow: `Sensing_pq_Out / Flow_Rate_Sensor / V`, converted by `triplex_series` to m³/s.
- Outlet and inlet pressure: `Sensing_pq_Out / Pressure_Sensor / P` and `Sensing_pq_In / Pressure_Sensor / P`, converted to Pa.
- Current: `Sensing_Current / Current_Sensor / I`, converted to A.
- Crank speed: `Pump / Crank_Bearing / Rz / w`, converted to rpm.

The script resamples the series to a uniform 20 μs analysis grid for the V4 configuration, then computes:

\[
\Delta p(t)=p_{out}(t)-p_{in}(t),\quad P_e(t)=24 I(t),\quad P_h(t)=\Delta p(t)Q(t).
\]

Over the selected complete crank-revolution interval, it integrates `P_e`, `P_h`, and `Q` with trapezoidal integration, then calculates `SEC_V = E_e/(3.6e6 V_delivered)`. It does not replace electrical input with hydraulic power. This is the correct distinction for the model's declared SEC definition.

The V4 driver traces the model's DC Voltage Source → Current Sensor topology, but `triplex_healthy_config.m` explicitly warns that the exact 24 V source setting was verified in release 23.2.2.6 and must be rechecked in release 25.2.2.7. Since V4 raw output and the active release's parameter-resolved source setting are unavailable for independent inspection, 24 V is **script-assumed and topology documented**, not independently voltage-verified for this model version. The saved table cannot establish the source signal's sign convention or whether the sensor is positioned before or after every power-conversion element. `24×I` is therefore best called the model's assumed DC source electrical-input estimate. It is not validated motor shaft power or grid input.

Hydraulic power is a model-derived pressure-flow product at the logged output measurement location. It is distinct from source electrical power and does not by itself establish overall pump efficiency or energy closure. The pressure sensors are subtracted directly in the code; pressure reference cancels if both channels share a reference, but the code's `pending` note leaves the gauge/absolute sensor semantics unchecked. No efficiency or validation claim should rely on this until that signal reference is resolved.

## 5. Speed reference discrepancy

The parameter script sets `TRP_Par.Spec.target_spd = 958 rpm`; the V4 driver sets the model block labelled “Motor Speed (RPM)” to that expression for Config A. The same parameter script sets `TRP_Par.Motor.Gear.ratio = 2`.

V3C healthy saved windows report:

| Window | Crank speed (rpm) | Motor signal (rpm) |
|---|---:|---:|
| 1 | 938.2043 | 1876.5075 |
| 2 | 939.3095 | 1878.6968 |
| 3 | 940.3215 | 1880.7602 |

The motor-to-crank ratio is approximately 2, consistent with the configured gear ratio in magnitude. However, the nominal reference is around 958 rpm and does not match either the listed motor signal (~1877–1881 rpm) or crank signal (~938–940 rpm). `triplex_healthy_config.m` flags `reg_side_verified=false` for `wMotor_sim`, and the V4 script falls back to `2 × mean(crank)` if that logged signal is unavailable. The saved output records therefore do not establish whether the controller reference is intended on the input or output side of the gear, whether `wMotor_sim` is in the same physical location/units as the reference, or whether the controller has a speed scaling/steady-state error.

The three late windows show a 2.1173 rpm crank increase (~0.2256%) from first to last; each is within the saved V4 0.5% consecutive-window criterion, but it is still a small within-run drift. The speed-reference discrepancy remains unresolved. Report the reference as a commanded model parameter and the measured values as logged output; do not equate them or claim exact 958 rpm operation.

## 6. Repeatability and convergence

Three preserved V3C Config A healthy runs are listed in the run manifest with the same model hash, parameter-script hash, 30 s stop time and run configuration. Their `three_windows.csv` and repeatability summary values are identical across runs to the reported precision (sample SD = 0; maximum pairwise difference = 0%). This establishes numerical repeatability of the saved run set at the exported precision, not physical repeatability or accuracy. Identical summaries are also consistent with deterministic simulation settings and identical setup.

The five V4 Config A cases each have three late consecutive 18-revolution windows and pass the saved 0.5% window-change criterion. That is a within-run convergence/drift check, not independent-run repeatability. Only the high case has three repeated runs; the V4 report states zero pairwise window difference for that case. Healthy, low, moderate and upper V4 conditions each have one run. V3C healthy runs are not substitutes for repeated V4 sweep runs because the scripts and analysis phase differ.

Thus: Config A has repeatability evidence for the V3C healthy baseline and V4 high condition only. It does not have replicated evidence at every leakage level.

## 7. Configuration B recommendation and dependencies

The V4 test matrix marks B healthy as `blocked_exit137` and B low, moderate, high and upper as `not_started`; `V4_04_configuration_B_results.csv` reports zero completed V4 output for each. The V3C run manifest contains healthy B runs only, with a reference expression `TRP_Par.Spec.target_spd*1.0731` (1028.0298 rpm). They do not provide B leakage-response evidence. The 1.0731 multiplier's physical rationale is not documented in the reviewed active simulation workflow.

Config B dependencies identified:

- `scripts/run_v3c_repeatability.m` and V3C manifests/healthy-run artifacts for B.
- `scripts/run_v4_leakage_repeatability.m`, which applies the 1.0731 reference multiplier for B.
- `simulation_results/phase_v4/V4_02_test_matrix.csv` and `V4_04_configuration_B_results.csv`.
- Historical Config B healthy summaries and archived repeatability comparisons.

The completed simulation claim set can be made independent of Config B by reporting only Config A leakage levels and identifying B as an incomplete exploratory branch in the provenance report. No current completed leakage conclusion depends on B. Recommendation: exclude B numerical results and any Config A/B comparison from the final paper; retain the B scripts and failed/incomplete artifacts unchanged. Do not rerun B without explicit authorization.

## 8. Figure review

The archived `simulation_A_leakage_sensitivity.png/.svg` plots five Config A levels. The green left-axis series is delivered flow in cm³/s (the displayed values of approximately 580–627 correspond to the table's 0.000579–0.000627 m³/s after unit conversion). The purple right-axis series is SEC_V in kWh/m³. The x-axis uses leakage area in m² with scientific notation. It is legible at the displayed size, has a white background and clearly distinguishes the two variables.

Limitations:

1. The intended simulation figure should also show hydraulic power; this figure omits it.
2. Electrical input is not shown, so the figure cannot demonstrate the separate electrical and hydraulic responses.
3. There are no uncertainty bars and no indication that four levels are single-run outputs while high is repeated three times.
4. Its numeric source is the V4 summary CSV, not a trace-level re-extraction; raw V4 outputs are unavailable.
5. The figure resides in the archived publication package rather than the active `07_Figures_And_Tables/simulation/` directory. The active directory contains a top-level model screenshot and healthy diagnostic image, not this sweep chart.

The figure may serve as a historical visualization of the summary table, but it should not be presented as publication-ready verified evidence until its source-output provenance is restored and the omitted requested metric(s) are addressed.

## 9. Verified, model-derived, unresolved and unsupported

### Verified from source code or preserved artifacts

- Active metric code uses output flow, paired inlet/outlet pressure, current and crank-speed signal paths stated above.
- Code defines `P_e=24×I`, `P_h=Δp×Q`, and SEC from electrical energy divided by delivered volume.
- V4 driver assigns the leakage-area sweep and enables the Seal Leak fault for Plunger 1.
- V4 saved summary rows are monotonic in the stated directions and internally consistent with the reported metric equations.
- Three V3C Config A healthy run exports agree to saved precision.
- The archived V4 figure visualizes flow and SEC from the five summary levels.
- Configuration B's V4 sweep is incomplete.

### Model-derived results (not physical validation)

- The five Configuration A flow, pressure, power and SEC summary values.
- The change in model SEC_V with the selected orifice-area parameter.
- The 24 V current-product electrical input estimate, subject to release-specific voltage and signal-side caveats.
- Hydraulic output power from the model's pressure and delivered-flow signals.

### Unresolved assumptions/evidence gaps

- V4 raw MAT/log exports are absent, so its sweep is not trace-level independently reproduced.
- The actual DC source voltage value in the active model release and current sign/reference semantics are not independently confirmed.
- Exact controller feedback side and relation of the 958 rpm target to `wMotor_sim`, motor speed and crank speed remain unresolved.
- Pressure sensor reference conventions and energy closure are not established.
- Direct leakage flow is not available from saved V4 output.
- V4 independent repeats are absent for all levels except high.
- Release compatibility is listed as R2026b execution versus R2025b-origin example, but the exact reproducibility impact is not established.

### Unsupported claims to avoid

- Physical CAT 1051 seal clearance or calibrated leakage rate represented by `leak_cyl_area_WKSP`.
- Physical validation of the Simscape model or validation by the UCI/ZeMA experiment.
- A verified operating speed of 958 rpm.
- Electrical motor input, grid input or pump efficiency inferred solely from `24×I` and `Δp×Q`.
- General nonlinear leakage law, causal energy penalty or linear interpolation/extrapolation beyond the five points.
- Fully replicated leakage response across all Config A levels.
- Any Configuration B degradation or Config A/B leakage comparison.

## 10. Claim-evidence table

| Proposed research claim | Numerical evidence | Source script/output | Verification status | Limitation |
|---|---|---|---|---|
| In Config A, the saved model sweep shows lower delivered flow as selected leak-orifice area rises. | 6.2740e-4 to 5.7939e-4 m³/s; −7.6524%; monotonic across five levels. | `run_v4_leakage_repeatability.m`; `phase_v4/V4_03_configuration_A_results.csv` | Summary-table verified; arithmetic checked | V4 raw simulation outputs missing; not independently re-extracted; mostly one run per level |
| In Config A, the saved model sweep shows lower hydraulic output power as selected area rises. | 464.517 to 427.498 W; −7.9693%; monotonic. | `triplex_metrics.m`; `V4_03_configuration_A_results.csv`; `V4_05_energy_and_SEC_analysis.md` | Equation/code and summary consistency verified | Pressure reference unresolved; raw V4 outputs missing |
| In Config A, model-derived SEC_V rises over the selected sweep. | 0.274618 to 0.295599 kWh/m³; +7.6400%; monotonic. | `triplex_metrics.m`; `V4_03_configuration_A_results.csv` | Summary-table verified; SEC arithmetic checked | Electrical source model is idealized/assumed; raw V4 outputs missing |
| The table indicates source electrical input falls slightly across the sweep. | 620.268 to 616.564 W; −0.5971%. | `triplex_metrics.m`; `V4_03_configuration_A_results.csv` | Formula/code and table arithmetic consistent | 24 V not release-specifically confirmed; sensor sign/measurement boundary unclear |
| The model's selected leakage parameter is an idealised seal-leak orifice area associated with Plunger 1. | Areas 1e-9, 4e-7, 1.2e-6, 2.4e-6, 3.6e-6 m²; fault enabled on Plunger 1. | `sm_pump_triplex_param.m`; `run_v4_leakage_repeatability.m`; `V4_01_leakage_parameter_audit.md` | Script-level provenance verified | Not measured clearance, calibrated leak parameter or direct leakage flow |
| Healthy Config A exports are numerically repeatable across three saved runs. | Three runs; zero reported SD and pairwise difference for exported windows. | V3C manifest; three run `three_windows.csv`; `V3C_03_configuration_A_repeatability.csv` | Saved-export repeatability verified | Healthy V3C only; not physical repeatability; zero at export precision |
| The V4 high-leakage condition has repeated-run evidence. | Run count 3; saved V4 report states zero pairwise window differences. | `V4_03_configuration_A_results.csv`; `V4_06_convergence_and_repeatability.md` | Summary/report corroborated | Raw repeat-run artifacts absent; other sweep levels are single-run |
| Config A operated at 958 rpm. | Target expression is 958 rpm; observed crank windows 938.204–940.322 rpm and motor signal 1876.508–1880.760 rpm. | `sm_pump_triplex_param.m`; V3C windows; V4 driver; `triplex_healthy_config.m` | **Not verified; claim unsupported as phrased** | Feedback side and gear/controller reference mapping unresolved |
| Config B has a completed leakage response. | Zero completed V4 results; four degraded levels not started. | `V4_02_test_matrix.csv`; `V4_04_configuration_B_results.csv` | Verified false/incomplete | Do not report B degradation values or comparisons |

## 11. Reproducibility and final-stage recommendation

No new simulation or computational result was generated in this audit. The arithmetic checks are based on saved tables and the extraction definitions. The V3C healthy repeatability assessment is based on preserved CSV exports; raw MAT files are retained but were not re-simulated. No experimental pipeline, canonical experimental output, figure, manuscript or Simscape model was changed.

Before the simulation stream can be described as fully reproducible, restore the original V4 `simulation_output.mat` files and associated window/raw signal exports, or preserve a trace-level extraction package generated from those originals. Also resolve the active release's 24 V source parameter and controller speed signal side from saved model configuration/documentation. These are audit gaps; this report does not recommend modifying model parameters or re-running simulations.

The stream is suitable for a carefully qualified, provisional description of the saved Config A model sensitivity table. It is **not yet a fully trace-verified, physically validated simulation evidence base**. Keep simulation and experimental evidence separate. Configuration B should be excluded from paper claims.
