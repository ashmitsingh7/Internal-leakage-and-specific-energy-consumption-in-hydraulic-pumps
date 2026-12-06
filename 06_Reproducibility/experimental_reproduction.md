# Experimental Reproduction

## Canonical method

Canonical experimental `SEC_V` uses native-rate trapezoidal integration of EPS1 and FS1 over common sample endpoints `[10.0, 59.9]` s. Each channel spans 49.9 elapsed seconds. EPS1 energy is integrated in W·s; FS1 flow is integrated in L/min·s and converted to m³. Cycle-level `SEC_V` is then the electrical energy divided by delivered volume. `R_EH` remains the unchanged full-cycle calculation.

The previous inclusive rectangular sums are retained for historical reproducibility in `08_Research_Provenance/final_codebase_evidence/sec_window_sensitivity/`. The EPS1 rectangular sum represented 49.91 s and FS1 represented 50.00 s. The approved trapezoid changes stable-cycle class means by +0.2564% (none), +0.3368% (weak), and +0.3476% (severe); weak–none and severe–none matched SEC contrasts change by +0.6607% and +0.6333%, respectively. The detailed comparison is in `08_Research_Provenance/final_codebase_evidence/canonical_sec_v_validation/`.

## Reproduction commands

Run tests and generate canonical outputs into a new directory so preserved runs are not overwritten:

```bash
cd /home/singh/Documents/Industrial_Pump_Energy_Degradation_Research
PYTHONPATH=02_Experimental_Study python3 -m pytest 02_Experimental_Study/tests
PYTHONPATH=02_Experimental_Study python3 -m analysis_pipeline.run_uci_analysis \
  --data-dir 02_Experimental_Study/original_data \
  --output-dir 02_Experimental_Study/processed_data/canonical_trapezoid_20261128
```

Expected checks are 2,205 total cycles, 1,449 stable cycles, 48 complete matched strata, bootstrap seed `20261123`, and 10,000 stratum resamples. Inspect `execution_manifest.json` for input hashes, integration bounds, software versions, units and method definitions. The cycle-level SEC means are descriptive class summaries; matched effects give equal weight to operating strata. Percentage changes and their bootstrap intervals are based on paired stratum resampling.

The 25 November 2026 reproduction record compared the then-current rectangular-sum implementation with its preserved outputs. Those values remain historical and are not the canonical SEC_V results after the approved integration correction.
