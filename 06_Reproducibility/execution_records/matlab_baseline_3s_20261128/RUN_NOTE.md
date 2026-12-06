# Baseline run record — 2026-11-28

Single non-destructive healthy baseline execution, requested as a "run once" check.

## Setup

| Item | Value |
|---|---|
| Model | `sm_pump_triplex.slx` (CAT 1051-like, Configuration H0, faults off) |
| MATLAB | R2026b Update 1 (26.2.0.3433840) |
| Solver | `VariableStepAuto` (unchanged model setting) |
| Stop time | 3 s |
| Reference speed | 1028.0298 rpm (`TRP_Par.Spec.target_spd*1.0731`, model default) |
| Model SHA-256 | `180dd352d4c1fbcf70356503a66f45e9238b1d85ed1ef146efdbe9209da26f72` |
| Script | `scripts/run_baseline_3s.m` with `triplex_healthy_config()` |
| Wall-clock | 169.3 s |

## Result

Accepted (`accepted = 1`, `reject_reasons = none`).

| Metric | Value |
|---|---|
| Revolutions / settled revolutions | 32 / 32 |
| `Qbar` (m^3/s) | 0.000640199261420398 |
| `Pbar_h` (W) | 474.636431387129 |
| `Pbar_e` (W) | 635.738583190764 |
| `SEC_V` (kWh/m^3) | 0.275842322114707 |
| `R_EH` | 1.33942222119952 |
| Energy closure | not evaluated |

Every printed metric is bit-for-bit identical to
`matlab_baseline_3s_20261124/healthy_summary.csv` (same 1028.0298 rpm case),
which confirms numerical repeatability of this run. Repeatability is not
physical validation.

## Notes

- Only graphics warnings were emitted (`maxDynamic*BuffersPerPipelineLayout`).
- The older `matlab_baseline_3s_20261124` and `matlab_baseline_3s_958rpm_20261124`
  summaries record `model_sha256 = 0d9664f6...`, but the current
  `sm_pump_triplex.slx` hashes to `180dd352...` (the value in
  `parameters/triplex_healthy_config.m`). The hash field in those two records is
  stale; the numerical outputs still match exactly.
- Results remain subject to the standing caveats in the summaries: 24 V source
  unconfirmed, `wMotor_sim` side unconfirmed, gauge/absolute pressure reference
  assumption, and R2026b vs R2025b unverified.
