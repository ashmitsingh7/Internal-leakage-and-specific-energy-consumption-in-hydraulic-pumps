# Results and Observations

This is the consolidated quantitative index for the research project. It separates the **current canonical analysis** from **historical IndeCarb 2026 values** and from **model-only observations**. Consult the linked source files for methods, full tables, execution manifests, and provenance.

## Evidence boundary

1. **UCI/ZeMA experiment:** observational sensor data with labelled leakage conditions. The contrasts below are matched associations, not causal effects; leakage flow was not directly measured.
2. **Triplex-pump simulation:** a CAT 1051-like Simscape model with a parameterized seal-orifice sensitivity study. It is not a physically validated CAT 1051 digital twin.
3. These streams use different systems, signals, and leakage definitions. The experiment does not validate the simulation, and the simulation does not explain the experiment.

## Current canonical experimental results

Source of truth: `02_Experimental_Study/processed_data/canonical_trapezoid_20261128/`. The corrected pipeline uses EPS1 and FS1 at their native rates, trapezoidal integration over common endpoints 10.0–59.9 s (49.9 elapsed seconds) for `SEC_V`, and 10,000 matched-stratum bootstrap resamples with seed `20261123`.

### Cycle accounting and descriptive classes

There are 2,205 source cycles: 1,449 stable and 756 excluded as unstable. Stable class counts are 489 no leakage, 480 weak, and 480 severe. Forty-eight operating-condition strata contain all three classes.

| Metric | Leakage class | Stable cycles | Mean | Sample SD | Median |
|---|---:|---:|---:|---:|---:|
| `R_EH` | 0 — none | 489 | 1.502657 | 0.316605 | 1.450373 |
| `R_EH` | 1 — weak | 480 | 1.850288 | 0.677829 | 1.511839 |
| `R_EH` | 2 — severe | 480 | 1.951433 | 0.755059 | 1.547041 |
| `SEC_V` (kWh/m³) | 0 — none | 489 | 5.300555 | 1.260869 | 5.087313 |
| `SEC_V` (kWh/m³) | 1 — weak | 480 | 6.607105 | 2.590532 | 5.394609 |
| `SEC_V` (kWh/m³) | 2 — severe | 480 | 6.983220 | 2.909476 | 5.506805 |

`R_EH` is the historical full-cycle electrical-energy to hydraulic-work ratio; `SEC_V` is electrical energy per delivered volume over the loaded window. They are distinct indicators.

### Matched class contrasts

Effects are the equal-weight mean of within-stratum class differences over 48 matched strata. The bootstrap intervals quantify resampling uncertainty across those matched strata; they are not causal or population-generalization intervals.

| Metric | Contrast | Difference | 95% bootstrap interval | Relative change | Relative 95% interval |
|---|---|---:|---:|---:|---:|
| `R_EH` | weak − none | 0.346888 | [0.205998, 0.501371] | 23.07% | [13.86%, 33.02%] |
| `R_EH` | severe − none | 0.448033 | [0.281447, 0.629047] | 29.80% | [18.91%, 41.35%] |
| `SEC_V` (kWh/m³) | weak − none | 1.305532 | [0.761736, 1.902702] | 24.63% | [14.48%, 35.62%] |
| `SEC_V` (kWh/m³) | severe − none | 1.681647 | [1.035181, 2.377836] | 31.72% | [19.68%, 44.60%] |

The direction of both `R_EH` and `SEC_V` contrasts is positive in all 48 matched strata for weak and severe classes. Electrical power is higher by 2.46% (weak) and 3.43% (severe), while delivered flow is lower by 11.71% and 14.56%, respectively.

### SEC decomposition and robustness

The arithmetic decomposition attributes most of the matched `SEC_V` difference to lower delivered flow, not increased electrical power. For severe versus none, the estimated contributions are 1.4025 kWh/m³ from flow (83.40%), 0.2495 kWh/m³ from power (14.84%), and 0.0297 kWh/m³ residual (1.76%). For weak versus none they are 1.0538 kWh/m³ from flow (80.72%), 0.1741 kWh/m³ from power (13.34%), and 0.0776 kWh/m³ residual (5.94%). This is an arithmetic decomposition, not a causal attribution.

An alternate full-cycle SEC window yields a severe-minus-none contrast of 1.913719 kWh/m³ [1.188212, 2.701610], compared with the primary loaded-window estimate 1.681647 [1.035181, 2.377836]. The loaded-window estimate is canonical. See `robustness_summary.csv`, `sec_v_decomposition.csv`, and `uncertainty_summary.csv` for details.

## Current triplex-pump simulation results

The completed V4 Configuration A sweep varies `leak_cyl_area_WKSP`, a model-defined isothermal-liquid orifice area on Plunger 1. `1e-9 m²` is the model's near-no-leak convention, not a measured zero-leak condition. The sweep reports a monotonic model response:

| Configuration A level | Orifice area (m²) | Flow (m³/s) | Δp (Pa) | Hydraulic power (W) | Electrical power proxy (W) | Model SEC (kWh/m³) | SEC change |
|---|---:|---:|---:|---:|---:|---:|---:|
| Healthy / near-zero | 1.0e-9 | 0.000627404311 | 740094.679 | 464.516900 | 620.267686 | 0.274618100 | 0% |
| Low | 4.0e-7 | 0.000622176968 | 739803.959 | 460.468996 | 619.960240 | 0.276788095 | +0.7902% |
| Moderate | 1.2e-6 | 0.000611179854 | 739159.938 | 451.953744 | 619.242390 | 0.281442155 | +2.4849% |
| High | 2.4e-6 | 0.000595117415 | 738214.815 | 439.562805 | 618.007695 | 0.288462074 | +5.0412% |
| Upper | 3.6e-6 | 0.000579392526 | 737314.066 | 427.497932 | 616.564115 | 0.295598928 | +7.6400% |

From near-zero to upper area, flow decreases 7.6524%, hydraulic power decreases 7.9693%, and model SEC increases 7.6400%. All A levels pass the selected within-run 0.5% and 2.0% window criteria. Three high-level runs had zero pairwise window-metric difference; repeatability was not independently established for the other levels. Direct leakage flow is unavailable, so no leakage-flow balance or physical leakage penalty is claimed.

### Healthy reference and Configuration B status

V3C performed three independently initialized 30-second healthy runs per configuration with zero variation in selected late windows. This establishes numerical repeatability for those runs and windows, not physical accuracy or general long-term steady state. Separate drift investigations found run-duration-dependent changes; the historical 30-second early/late analysis reported changes including +3.071% electrical power, +2.684% hydraulic power, +2.501% flow, and +2.829% crank speed.

The subsequent R2026b execution checks loaded the consolidated model and completed non-destructive 3-second healthy baselines at 958 rpm and 1028.0298 rpm. These are execution checks only.

No degraded Configuration B case completed in V4: the healthy B attempt exited with code 137, and low, moderate, high, and upper cases were not started. Do not report Configuration B degradation results.

## Historical IndeCarb 2026 results

The included `00_Manuscript/InDeCarb2026/` package preserves an earlier paper version. Its cooler-stratified experimental table reported these group means and relative matched changes:

| Cooler condition | No-leakage `SEC_V` | Weak `SEC_V` | Severe `SEC_V` | Weak change | Severe change |
|---|---:|---:|---:|---:|---:|
| 3% | 5.3016 | 8.6282 | 9.6781 | +62.42% | +82.29% |
| 20% | 5.0814 | 5.2629 | 5.3715 | +3.57% | +5.71% |
| 100% | 5.2296 | 5.4053 | 5.5189 | +3.36% | +5.53% |

The historical paper reported positive weak and severe contrasts in all 48 cooler/valve/accumulator configurations, with severe exceeding weak in 47 of 48. It also reported the following mean electrical-power and FS1-flow changes by cooler:

| Cooler | Leakage | Electrical power change | FS1 flow change |
|---|---|---:|---:|
| 3% | weak | +6.77% | −30.59% |
| 3% | severe | +8.69% | −36.31% |
| 20% | weak | +0.34% | −3.12% |
| 20% | severe | +0.82% | −4.62% |
| 100% | weak | +0.45% | −2.82% |
| 100% | severe | +0.98% | −4.31% |

These are retained as historical paper results, not substitutes for the current pipeline's canonical overall matched estimates. Older source versions also contain unresolved alternative percentage estimates (+3.80%, +6.13%, +3.60%, +5.97%); those values are excluded from the paper's tables because they could not be reconciled to its source table.

The earlier IndeCarb simulation section was a **healthy-only provisional study**, before the V4 leakage sweep. Its selected 18-revolution windows showed duration-dependent drift: 3-to-12-second matched windows changed power by +2.845%, hydraulic power +2.514%, flow +2.348%, and speed +2.529%; a separate 30-second early/late comparison showed +3.071%, +2.684%, +2.501%, and +2.829%, respectively. The 10-second solver sensitivity was at most 0.0028% across listed metrics. These historical convergence observations explain why the earlier paper did not claim a leakage sweep or converged healthy operating point; they are superseded by later execution work and do not imply physical validation.

## Source files and interpretation

- Experimental class summaries and inference: `02_Experimental_Study/processed_data/canonical_trapezoid_20261128/`
- Experimental methods and limitations: `06_Reproducibility/experimental_reproduction.md`
- Simulation V4 tables and decision: `03_Triplex_Pump_Simulation/simulation_results/phase_v4/`
- Earlier V3C repeatability records: `03_Triplex_Pump_Simulation/simulation_results/`
- IndeCarb source tables and paper: `00_Manuscript/InDeCarb2026/paper_package/`
- Full literature and research context: `05_Literature/` and `01_Research_Document/`

In all reporting, distinguish source labels from measured leakage flow, `R_EH` from `SEC_V`, model power from facility electrical input, and numerical repeatability from physical validity.
