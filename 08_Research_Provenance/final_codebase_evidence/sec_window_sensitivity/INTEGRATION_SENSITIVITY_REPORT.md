# SEC_V Integration Window Sensitivity

## Scope and data

This is a non-destructive sensitivity analysis. It reads `profile.txt`, `EPS1.txt`, and `FS1.txt`; it does not change the active analysis pipeline or the existing processed outputs. The calculation script is `06_Reproducibility/sec_window_sensitivity.py`. Machine-readable results and input hashes are beside this report.

## Time grid and sample selection

The dataset stores per-cycle channel values, not explicit timestamp vectors. Following the documented rates and the active preprocessing convention, timestamps are generated as `index / rate`:

| Channel | Rate | Selected zero-based indices | Selected timestamps | Samples | Endpoint elapsed time | Sum × dt duration |
|---|---:|---:|---:|---:|---:|---:|
| EPS1 | 100 Hz | 1000–5990 | 10.00–59.90 s | 4,991 | 49.90 s | 49.91 s |
| FS1 | 10 Hz | 100–599 | 10.0–59.9 s | 500 | 49.90 s | 50.00 s |

The counts differ because both bounds are included: 10.0–59.9 contains 4,990 intervals of 0.01 s plus both EPS1 endpoints (4,991 observations), and 499 intervals of 0.1 s plus both FS1 endpoints (500 observations). The elapsed span is identical; the historical rectangular sums assign one full interval to every selected observation.

## Signal and integration assumptions

Dataset documentation describes sensor data as continuous numeric measurements taken at sampling rates, with channels exposed to the same cycle. It does not state that EPS1 or FS1 values are interval averages or specify a sample-and-hold convention. The matrices have no timestamp columns. The active pipeline and preserved legacy implementation both infer regular timestamps and use rectangular `sum(samples) * dt` integration.

Defensible alternatives are:

1. **Point-sample interpretation:** use the trapezoidal rule over the common sampled endpoints [10.0, 59.9] s for both channels. This integrates the measured values over the same 49.9 s interval, with no assumption that each endpoint sample represents a full extra interval. This is the recommended convention absent evidence of interval averaging or sample hold.
2. **Interval-average or zero-order-hold interpretation:** integrate bins over [10.0, 60.0) s. Use EPS1 indices 1000–5999 (5,000 bins) and FS1 indices 100–599 (500 bins), multiplying by their respective bin widths. This gives both channels exactly 50 s, but assumes each sample represents the following bin. The source documentation does not establish this assumption.
3. **Left-endpoint rectangle over [10.0, 59.9):** use EPS1 indices 1000–5989 and FS1 indices 100–598. Both integrals then span 49.9 s, under a sample-and-hold/left-rectangle assumption. This excludes the shared 59.9 s endpoint.

The historical selection is internally inconsistent as a rectangular integration: it includes both endpoints through 59.9 s, then assigns a full sample interval to every selected point, producing 49.91 s for EPS1 and 50.0 s for FS1. Multiplying the final SEC by a duration ratio would not fix the distinct endpoint weighting or account for each channel's actual end-sample contribution. Reintegrating each signal under one convention is required.

## Sensitivity results

The recommended-method sensitivity used native-rate trapezoidal integration on [10.0, 59.9] s. Means below are cycle-pooled within each stable leakage class. Matched contrasts use the equal-weight mean across the same 48 operating strata. Bootstrap resampling draws strata (not cycles), uses 10,000 replicates and preserves seed 20261123 with the established contrast seed offsets.

| SEC_V (kWh/m³) | Historical/current code | Common-window trapezoid | Change |
|---|---:|---:|---:|
| None mean | 5.286998 | 5.300555 | +0.2564% |
| Weak mean | 6.584929 | 6.607105 | +0.3368% |
| Severe mean | 6.959030 | 6.983220 | +0.3476% |

| Contrast | Historical estimate (95% CI) | Common-window estimate (95% CI) | Estimate change vs historical |
|---|---:|---:|---:|
| Weak − none | 1.296963 [0.757246, 1.889720] | 1.305532 [0.761736, 1.902702] | +0.008569 (+0.6607%) |
| Severe − none | 1.671064 [1.029119, 2.362640] | 1.681647 [1.035181, 2.377836] | +0.010583 (+0.6333%) |

The weak–none bootstrap bounds move by +0.004490 (lower) and +0.012983 (upper); severe–none bounds move by +0.006062 and +0.015196. Both corrected intervals remain above zero. Contrast percentages use the ratio of equal-stratum mean difference to equal-stratum reference mean; corrected weak–none and severe–none estimates are +24.6254% and +31.7198%.

## Electrical input and delivered-flow decomposition

For the decomposition, energy and volume are each divided by the common 49.9 s elapsed duration. These class means are cycle-pooled; the contrasts are equal-stratum estimates.

| Class | Mean electrical power (W), corrected | Mean flow (L/min), corrected |
|---|---:|---:|
| None | 2,395.494 | 7.6893 |
| Weak | 2,452.872 | 6.7860 |
| Severe | 2,476.043 | 6.5672 |

Corrected matched contrasts are +58.827 W (+2.4572%) and −0.9001 L/min (−11.7110%) for weak–none, and +81.998 W (+3.4251%) and −1.1189 L/min (−14.5573%) for severe–none. The SEC interpretation is unchanged: both higher electrical input and lower delivered flow contribute, with the larger relative change in flow. All 48 strata have higher SEC, higher electrical power and lower flow for weak and severe leakage than none under the corrected method.

## Conclusion and limitation

The historical results are reproducible under the existing code, but the current SEC_V window uses unequal rectangular-sum durations. A common-window trapezoid is the most defensible correction based on the available documentation because the values are described as measurements sampled at stated rates, while interval-average/hold semantics are undocumented. The correction modestly increases class means and matched SEC contrasts; it does not change direction, interval exclusion of zero, or the decomposition interpretation. Confirmation of the sensor logger's precise value timing/aggregation semantics would strengthen the integration choice.
