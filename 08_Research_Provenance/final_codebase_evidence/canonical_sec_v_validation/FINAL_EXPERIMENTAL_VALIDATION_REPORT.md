# Final Experimental Validation: Canonical SEC_V

## Method adopted

The approved canonical SEC_V calculation integrates EPS1 and FS1 separately at their native sampling rates using the trapezoidal rule over common sample endpoints [10.0, 59.9] s. Both channels cover 49.9 elapsed seconds. EPS1 energy is in joules; FS1 flow is converted from L/min to m³. SEC_V is calculated per cycle as electrical energy divided by delivered volume. The class-level descriptive SEC_V is the mean of cycle-level ratios.

The previous inclusive rectangular sample sums remain preserved in the historical `02_Experimental_Study/processed_data/` root outputs and the standalone sensitivity package. Under those bounds, the EPS1 sum represented 49.91 s and the FS1 sum 50.00 s. The trapezoid corrects the unequal endpoint weighting without changing the selected time endpoints, stable-cycle population, leakage labels, stratum matching or bootstrap scheme.

## Historical versus canonical class summaries

| Metric | Leakage | Historical rectangular | Canonical trapezoid | Absolute change | Change vs historical |
|---|---:|---:|---:|---:|---:|
| R_EH | None | 1.502657 | 1.502657 | 0 | 0% |
| R_EH | Weak | 1.850288 | 1.850288 | 0 | 0% |
| R_EH | Severe | 1.951433 | 1.951433 | 0 | 0% |
| SEC_V (kWh/m³) | None | 5.286998 | 5.300555 | +0.013557 | +0.2564% |
| SEC_V (kWh/m³) | Weak | 6.584929 | 6.607105 | +0.022176 | +0.3368% |
| SEC_V (kWh/m³) | Severe | 6.959030 | 6.983220 | +0.024190 | +0.3476% |

Cycle counts remain 489 none, 480 weak, and 480 severe among 1,449 stable cycles. The 756 unstable cycles are excluded. There are 48 complete matched strata and no unmatched strata.

## Matched-stratum inference

The point estimate is the equal-weight mean of within-stratum class differences. Each bootstrap draw resamples the same matched strata for the leakage and reference estimates. There are 10,000 replicates; the configured seed is 20261123, with the established `seed + leakage_level` stream for each contrast. Percentage changes and their intervals are calculated as 100 × (equal-stratum mean difference / equal-stratum reference mean) within each paired bootstrap draw.

| Metric and contrast | Historical estimate (95% CI) | Canonical estimate (95% CI) | Estimate change vs historical | Canonical relative change (95% CI) |
|---|---:|---:|---:|---:|
| R_EH, weak − none | 0.346888 [0.205998, 0.501371] | 0.346888 [0.205998, 0.501371] | 0 | +23.0736% [13.8551%, 33.0233%] |
| R_EH, severe − none | 0.448033 [0.281447, 0.629047] | 0.448033 [0.281447, 0.629047] | 0 | +29.8013% [18.9105%, 41.3541%] |
| SEC_V, weak − none | 1.296963 [0.757246, 1.889720] | 1.305532 [0.761736, 1.902702] | +0.008569 (+0.6607%) | +24.6254% [14.4821%, 35.6239%] |
| SEC_V, severe − none | 1.671064 [1.029119, 2.362640] | 1.681647 [1.035181, 2.377836] | +0.010583 (+0.6333%) | +31.7198% [19.6777%, 44.5951%] |

All 48 strata have positive SEC_V contrasts and positive R_EH contrasts for both required comparisons. The canonical SEC_V intervals remain entirely above zero.

## Power and flow decomposition

The canonical cycle-level power and flow are calculated by dividing integrated energy and volume by the same 49.9 s duration. Matched-stratum contrast estimates and intervals are:

| Contrast | Mean electrical power difference (95% CI) | Relative change (95% CI) | Mean flow difference (95% CI) | Relative change (95% CI) |
|---|---:|---:|---:|---:|
| Weak − none | +58.827 W [35.311, 84.795] | +2.4572% [1.4675%, 3.5612%] | −0.9001 L/min [−1.2526, −0.5822] | −11.7110% [−16.4232%, −7.5164%] |
| Severe − none | +81.998 W [54.583, 111.897] | +3.4251% [2.2714%, 4.6990%] | −1.1189 L/min [−1.5014, −0.7647] | −14.5573% [−19.6608%, −9.8882%] |

All 48 strata have the same direction for each response: leakage-class power is higher and delivered flow is lower than none. These are associated responses and their individual percentages should not be added or treated as direct SEC_V attribution.

## Aggregation distinctions and exact decomposition

Four quantities must remain distinct:

1. **Mean cycle-level SEC_V:** mean of each cycle's integrated-energy / delivered-volume ratio. This is the descriptive class summary above.
2. **SEC_V from mean power and mean flow:** ratio of separate power and flow means. This is not the mean of cycle ratios. For example, none gives 5.192293 kWh/m³ from cycle-pooled mean power/flow, compared with mean cycle SEC_V 5.300555 kWh/m³.
3. **Equal-stratum SEC_V:** the average across 48 strata of each stratum's class mean cycle-level SEC_V. Matched contrasts use this equal-stratum weighting.
4. **Equal-stratum power and flow:** each is averaged across the same 48 strata separately. Dividing these two means does not generally equal the equal-stratum mean SEC_V; for none the ratio is 5.191259 kWh/m³ while equal-stratum SEC_V is 5.301573 kWh/m³.

An exact algebraic decomposition is possible if the aggregation residual is retained. Within each stratum and class, let (S=mean(P_i/(60Q_i))), with power (P) in W and flow (Q) in L/min; (A=mean(P_i)/(60,mean(Q_i))); and (D=S-A). The identity (S=A+D) holds by definition. The difference in (A) is split symmetrically between power and flow using the two possible orderings of changing (P) and (Q). The reported SEC contrast is then exactly the sum of the power component, flow component and change in (D), averaged over strata. This is an algebraic decomposition of the matched SEC estimand, not a causal attribution.

| Contrast | Power component (95% CI) | Flow component (95% CI) | Aggregation residual (95% CI) | SEC_V contrast |
|---|---:|---:|---:|---:|
| Weak − none | +0.174149 [0.100561, 0.255090] | +1.053771 [0.624881, 1.527313] | +0.077611 [−0.040490, 0.203458] | 1.305532 kWh/m³ |
| Severe − none | +0.249516 [0.156325, 0.349996] | +1.402456 [0.860619, 1.984141] | +0.029674 [−0.067616, 0.126694] | 1.681647 kWh/m³ |

The point components sum exactly to the observed SEC_V contrast. The bootstrap intervals are marginal percentile intervals and therefore their endpoints are not expected to add. The residual captures the mismatch between a mean of per-cycle ratios and a ratio formed from mean power and flow.

## Robustness and unchanged evidence

Using the same trapezoidal method over [0.0, 59.9] s as a broader cycle-window sensitivity gives weak–none SEC_V difference 1.482581 [0.869862, 2.154569] and severe–none 1.913719 [1.188212, 2.701610]. Historical rectangular results were 1.474933 [0.865627, 2.143053] and 1.904201 [1.182726, 2.687803], respectively. The primary loaded-window estimates remain those over [10.0, 59.9] s.

R_EH is unchanged because no R_EH code, channel, interval or integration rule was modified. Its class summaries and matched estimates/intervals are numerically identical to the preserved results. A validation script passed all 21 checks, including exact comparisons with the sensitivity outputs and closure of the SEC decomposition in each matched stratum.

## Reproducibility and outputs

- Canonical runner: `02_Experimental_Study/analysis_pipeline/run_uci_analysis.py`.
- Canonical calculation: `02_Experimental_Study/analysis_pipeline/uci_pipeline.py`.
- Canonical outputs and figures: `02_Experimental_Study/processed_data/canonical_trapezoid_20261128/`.
- SEC decomposition summary and stratum-level closure rows: `sec_v_decomposition.csv` and `sec_v_decomposition_by_stratum.csv` in that canonical directory.
- Preserved historical rectangular outputs: `02_Experimental_Study/processed_data/` root.
- Historical-versus-canonical validation: `historical_vs_canonical.csv` and `validation_checks.csv` in this directory.
- Claim evidence: `claim_evidence.csv` in this directory.
- Figure inventory: `figure_inventory.csv` in this directory.
- Reproduction instructions: `06_Reproducibility/experimental_reproduction.md`.
- Tests: `PYTHONPATH=02_Experimental_Study python3 -m pytest 02_Experimental_Study/tests` (9 passed).

The canonical execution manifest records Python 3.12.3, NumPy 1.26.4, input SHA-256 values, cycle counts, integration bounds, seed, replicate count, pipeline hash and runner hash. The experimental results remain system-level evidence from the UCI/ZeMA rig; they do not establish causality or validate the separate simulation.
