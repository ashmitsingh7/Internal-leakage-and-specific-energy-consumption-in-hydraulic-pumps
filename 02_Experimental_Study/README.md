# Experimental Study: UCI/ZeMA Hydraulic Dataset

This component contains the original UCI/ZeMA hydraulic data, the canonical Python pipeline, focused tests, regenerated processed data, result tables and figures.

## Source of truth

- Raw data: `original_data/` (preserved; do not edit).
- Corrected implementation: `analysis_pipeline/uci_pipeline.py`.
- Reproduction runner: `analysis_pipeline/run_uci_analysis.py`.
- Tests: `tests/test_uci_pipeline.py`.
- Canonical trapezoidal SEC_V outputs: `processed_data/canonical_trapezoid_20261128/`.
- Preserved rectangular-sum outputs: the top-level historical files in `processed_data/`.
- Canonical tables and figures: the dated output directory above; provenance comparison: `08_Research_Provenance/final_codebase_evidence/canonical_sec_v_validation/`.

Canonical SEC_V integrates EPS1 and FS1 separately with trapezoidal integration at their native rates over shared sample endpoints [10.0, 59.9] s (49.9 s elapsed). The historical rectangular-sum calculation is retained for comparison and reproducibility. R_EH remains unchanged.

The original legacy implementation is retained in `99_Archive/historical_results/platform_legacy/` for provenance only.

## Verification

The corrected pipeline preserves source-row cycle IDs, excludes unstable cycles before matching, performs leakage-class matching by operating-condition strata, and uses equal-stratum bootstrap inference. It must not be interpreted as a causal experiment.
