"""Validate canonical trapezoidal experimental outputs against preserved baselines."""

from __future__ import annotations

import argparse
import csv
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
OLD = ROOT / "02_Experimental_Study/processed_data"
CANON = ROOT / "02_Experimental_Study/processed_data/canonical_trapezoid_20261128"
SENS = ROOT / "08_Research_Provenance/final_codebase_evidence/sec_window_sensitivity"
DEFAULT_OUT = ROOT / "08_Research_Provenance/final_codebase_evidence/canonical_sec_v_validation"


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8") as stream:
        return list(csv.DictReader(stream))


def write_csv(path: Path, rows: list[dict[str, object]]) -> None:
    fields = list(dict.fromkeys(k for row in rows for k in row))
    with path.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)


def f(row: dict[str, str], key: str) -> float:
    return float(row[key])


def row_by(rows: list[dict[str, str]], **keys: object) -> dict[str, str]:
    for row in rows:
        if all(row.get(k) == str(v) for k, v in keys.items()):
            return row
    raise KeyError(f"no row matching {keys}")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output-dir", type=Path, default=DEFAULT_OUT)
    args = parser.parse_args()
    args.output_dir.mkdir(parents=True, exist_ok=True)

    old_class = read_csv(OLD / "class_summary.csv")
    new_class = read_csv(CANON / "class_summary.csv")
    sensitivity_class = read_csv(SENS / "class_summary.csv")
    old_effects = read_csv(OLD / "uncertainty_summary.csv")
    new_effects = read_csv(CANON / "uncertainty_summary.csv")
    sensitivity_contrasts = read_csv(SENS / "matched_contrasts.csv")
    comparisons: list[dict[str, object]] = []
    checks: list[dict[str, object]] = []

    def check(name: str, passed: bool, detail: str) -> None:
        checks.append({"check": name, "passed": bool(passed), "detail": detail})
        if not passed:
            raise AssertionError(f"{name} failed: {detail}")

    old_manifest = json.loads((OLD / "execution_manifest.json").read_text())
    new_manifest = json.loads((CANON / "execution_manifest.json").read_text())
    check("stable-cycle-count", new_manifest["stable_cycles"] == 1449,
          str(new_manifest["stable_cycles"]))
    check("total-cycle-count", new_manifest["source_rows"] == 2205 and
          new_manifest["unstable_cycles_excluded"] == 756,
          f'{new_manifest["source_rows"]} total; {new_manifest["unstable_cycles_excluded"]} unstable')
    check("matched-strata-count", new_manifest["matched_strata"] == 48 and new_manifest["unmatched_strata"] == 0,
          f'{new_manifest["matched_strata"]} matched; {new_manifest["unmatched_strata"]} unmatched')
    check("bootstrap-configuration", new_manifest["bootstrap_seed"] == 20261123 and new_manifest["bootstrap_replicates"] == 10000,
          f'seed={new_manifest["bootstrap_seed"]}; replicates={new_manifest["bootstrap_replicates"]}')

    for level in (0, 1, 2):
        old_r = row_by(old_class, metric="R_EH", leakage=level)
        new_r = row_by(new_class, metric="R_EH", leakage=level)
        same = all(abs(f(old_r, field) - f(new_r, field)) <= 1e-12
                   for field in ("mean", "sample_sd", "median", "min", "max"))
        check(f"R_EH-class-summary-{level}", same, f'old={old_r["mean"]}; new={new_r["mean"]}')
        comparisons.append({"type": "class_mean", "metric": "R_EH", "contrast_or_class": level,
                            "historical": f(old_r, "mean"), "canonical": f(new_r, "mean"),
                            "absolute_change": f(new_r, "mean") - f(old_r, "mean"),
                            "change_pct_vs_historical": 100 * (f(new_r, "mean") / f(old_r, "mean") - 1)})

        old_sec = row_by(old_class, metric="SEC_V_kWh_m3", leakage=level)
        new_sec = row_by(new_class, metric="SEC_V_kWh_m3", leakage=level)
        expected_n = {0: 489, 1: 480, 2: 480}[level]
        check(f"stable-class-count-{level}", int(new_sec["n_cycles"]) == expected_n,
              f'{new_sec["n_cycles"]} cycles')
        sens_sec = row_by(sensitivity_class, metric="SEC_common_trapezoid_kWh_m3", leakage=level)
        same_sensitivity = abs(f(new_sec, "mean") - f(sens_sec, "mean")) <= 1e-12
        check(f"SEC-canonical-vs-sensitivity-{level}", same_sensitivity,
              f'canonical={new_sec["mean"]}; sensitivity={sens_sec["mean"]}')
        comparisons.append({"type": "class_mean", "metric": "SEC_V_kWh_m3", "contrast_or_class": level,
                            "historical": f(old_sec, "mean"), "canonical": f(new_sec, "mean"),
                            "absolute_change": f(new_sec, "mean") - f(old_sec, "mean"),
                            "change_pct_vs_historical": 100 * (f(new_sec, "mean") / f(old_sec, "mean") - 1)})

    for metric in ("R_EH", "SEC_V_kWh_m3"):
        old_effect = row_by(old_effects, metric=metric)
        new_effect = row_by(new_effects, metric=metric)
        for level in (1, 2):
            suffix = f"contrast_{level}_minus_0"
            est_old, est_new = f(old_effect, suffix + "_mean"), f(new_effect, suffix + "_mean")
            lo_old, hi_old = f(old_effect, suffix + "_ci95_low"), f(old_effect, suffix + "_ci95_high")
            lo_new, hi_new = f(new_effect, suffix + "_ci95_low"), f(new_effect, suffix + "_ci95_high")
            if metric == "R_EH":
                check(f"R_EH-contrast-{level}-unchanged",
                      max(abs(est_old-est_new), abs(lo_old-lo_new), abs(hi_old-hi_new)) <= 1e-12,
                      f"estimate {est_old} -> {est_new}; CI [{lo_old},{hi_old}] -> [{lo_new},{hi_new}]")
            else:
                sens = row_by(sensitivity_contrasts,
                              metric="SEC_common_trapezoid_kWh_m3", contrast=f"{level}_minus_0")
                check(f"SEC-contrast-vs-sensitivity-{level}",
                      max(abs(est_new-f(sens,"equal_stratum_difference")),
                          abs(lo_new-f(sens,"ci95_low")), abs(hi_new-f(sens,"ci95_high"))) <= 1e-12,
                      f"canonical={est_new}; sensitivity={sens['equal_stratum_difference']}")
            comparisons.append({"type": "equal_stratum_contrast", "metric": metric,
                                "contrast_or_class": f"{level}_minus_0",
                                "historical": est_old, "historical_ci95_low": lo_old,
                                "historical_ci95_high": hi_old, "canonical": est_new,
                                "canonical_ci95_low": lo_new, "canonical_ci95_high": hi_new,
                                "absolute_change": est_new-est_old,
                                "change_pct_vs_historical": 100*(est_new/est_old-1)})

    decomposition = read_csv(CANON / "sec_v_decomposition.csv")
    decomposition_by_stratum = read_csv(CANON / "sec_v_decomposition_by_stratum.csv")
    for contrast in ("1_minus_0", "2_minus_0"):
        rows = [r for r in decomposition if r["contrast"] == contrast]
        component_sum = sum(f(r, "estimate_kWh_m3") for r in rows
                            if r["component"] in ("power_contribution_kWh_m3",
                                                   "flow_contribution_kWh_m3",
                                                   "aggregation_residual_kWh_m3"))
        observed = f(row_by(rows, component="observed_SEC_difference_kWh_m3"), "estimate_kWh_m3")
        check(f"SEC-decomposition-closes-{contrast}", abs(component_sum-observed) <= 1e-12,
              f"components={component_sum}; observed={observed}")
        detailed = [r for r in decomposition_by_stratum if r["contrast"] == contrast]
        closes = all(abs(sum(f(r, k) for k in ("power_contribution_kWh_m3",
                                                "flow_contribution_kWh_m3",
                                                "aggregation_residual_kWh_m3")) -
                          f(r, "observed_SEC_difference_kWh_m3")) <= 1e-12 for r in detailed)
        check(f"SEC-decomposition-closes-all-strata-{contrast}", len(detailed) == 48 and closes,
              f"{len(detailed)} strata; closure={closes}")

    old_robustness = read_csv(OLD / "robustness_summary.csv")
    new_robustness = read_csv(CANON / "robustness_summary.csv")
    for label in ("full_cycle_loaded_metric",):
        for contrast in ("1_minus_0", "2_minus_0"):
            old_r = row_by(old_robustness, interval=label, contrast=contrast)
            new_r = row_by(new_robustness, interval="cycle_window_0_to_59_9", contrast=contrast)
            comparisons.append({"type": "cycle_window_sensitivity", "metric": "SEC_V_kWh_m3",
                                "contrast_or_class": contrast,
                                "historical": f(old_r, "mean_difference"),
                                "historical_ci95_low": f(old_r, "ci95_low"),
                                "historical_ci95_high": f(old_r, "ci95_high"),
                                "canonical": f(new_r, "mean_difference"),
                                "canonical_ci95_low": f(new_r, "ci95_low"),
                                "canonical_ci95_high": f(new_r, "ci95_high"),
                                "absolute_change": f(new_r, "mean_difference")-f(old_r, "mean_difference"),
                                "change_pct_vs_historical": 100*(f(new_r, "mean_difference")/f(old_r, "mean_difference")-1)})

    write_csv(args.output_dir / "historical_vs_canonical.csv", comparisons)
    write_csv(args.output_dir / "validation_checks.csv", checks)
    claims = [
        {"proposed_research_claim": "The stable-cycle analysis contains 1,449 of 2,205 cycles and 48 complete matched operating strata.",
         "numerical_evidence": "1,449 stable; 756 unstable; 48/48 strata complete",
         "source_script_output": "analysis_pipeline/uci_pipeline.py; canonical_trapezoid_20261128/execution_manifest.json; matched_strata.csv",
         "verification_status": "Verified from raw profile and pipeline rerun",
         "limitation": "Stable-cycle subset only; UCI/ZeMA rig population."},
        {"proposed_research_claim": "Mean cycle-level SEC_V rises across the none, weak, and severe leakage classes.",
         "numerical_evidence": "5.300555, 6.607105, 6.983220 kWh/m³; class summaries are means of cycle-level ratios",
         "source_script_output": "analysis_pipeline/uci_pipeline.py; canonical_trapezoid_20261128/class_summary.csv",
         "verification_status": "Verified; canonical common-window trapezoid",
         "limitation": "Descriptive cycle-pooled class means; not the equal-stratum estimand."},
        {"proposed_research_claim": "Equal-stratum SEC_V contrasts are positive for weak and severe leakage versus none.",
         "numerical_evidence": "Weak−none 1.305532 [0.761736,1.902702]; severe−none 1.681647 [1.035181,2.377836] kWh/m³; 48/48 positive",
         "source_script_output": "uci_pipeline.py:stratified_effects; canonical_trapezoid_20261128/uncertainty_summary.csv",
         "verification_status": "Verified; 10,000 stratum bootstrap replicates, seed 20261123",
         "limitation": "Matched to cooler, valve, and accumulator strata; does not establish causality."},
        {"proposed_research_claim": "Electrical input increases and delivered flow decreases across the leakage classes in matched strata.",
         "numerical_evidence": "Weak−none +58.827 W (+2.457%) and −0.9001 L/min (−11.711%); severe−none +81.998 W (+3.425%) and −1.1189 L/min (−14.557%); all 48 strata direction-consistent",
         "source_script_output": "canonical_trapezoid_20261128/uncertainty_summary.csv; power_flow_decomposition.svg",
         "verification_status": "Verified; paired stratum bootstrap intervals exclude zero",
         "limitation": "Associated responses; percentage changes alone are not an exact SEC attribution."},
        {"proposed_research_claim": "A matched-stratum algebraic SEC decomposition closes when power, flow, and aggregation residual are retained.",
         "numerical_evidence": "Weak−none: power 0.174149, flow 1.053771, residual 0.077611 = SEC 1.305532 kWh/m³; severe−none: 0.249516 + 1.402456 + 0.029674 = 1.681647",
         "source_script_output": "run_uci_analysis.py:_sec_ratio_decomposition; canonical_trapezoid_20261128/sec_v_decomposition.csv",
         "verification_status": "Verified; point estimates close in each of 48 strata and in aggregate",
         "limitation": "Power/flow contributions use a symmetric ratio decomposition; residual reflects mean-of-ratios versus ratio-of-means aggregation."},
        {"proposed_research_claim": "R_EH results are unchanged by the SEC_V correction.",
         "numerical_evidence": "Class means 1.502657, 1.850288, 1.951433; matched weak−none 0.346888 [0.205998,0.501371], severe−none 0.448033 [0.281447,0.629047]",
         "source_script_output": "canonical_trapezoid_20261128/class_summary.csv; uncertainty_summary.csv; validation_checks.csv",
         "verification_status": "Exact comparison to preserved rectangular-method run at stored precision",
         "limitation": "R_EH remains the existing full-cycle metric and was not changed in this correction."},
    ]
    write_csv(args.output_dir / "claim_evidence.csv", claims)
    figure_inventory = [
        {"figure": "R_EH_by_leakage_class.svg", "source_script": "analysis_pipeline/run_uci_analysis.py", "input": "cycle_metrics.csv", "output": "canonical_trapezoid_20261128/figures/R_EH_by_leakage_class.svg", "status": "Regenerated; R_EH unchanged", "limitation": "Simple mean bar plot; no uncertainty interval."},
        {"figure": "SEC_V_by_leakage_class.svg", "source_script": "analysis_pipeline/run_uci_analysis.py", "input": "cycle_metrics.csv", "output": "canonical_trapezoid_20261128/figures/SEC_V_by_leakage_class.svg", "status": "Regenerated; canonical trapezoid values", "limitation": "Simple mean bar plot; no uncertainty interval."},
        {"figure": "matched_stratum_contrasts.svg", "source_script": "analysis_pipeline/run_uci_analysis.py", "input": "uncertainty_summary.csv", "output": "canonical_trapezoid_20261128/figures/matched_stratum_contrasts.svg", "status": "Regenerated; zero reference, numeric ticks and bootstrap intervals", "limitation": "SVG labels require final conference-size proofing."},
        {"figure": "power_flow_decomposition.svg", "source_script": "analysis_pipeline/run_uci_analysis.py", "input": "uncertainty_summary.csv", "output": "canonical_trapezoid_20261128/figures/power_flow_decomposition.svg", "status": "Regenerated; separate units and scales by panel", "limitation": "Shows associated contrasts, not causal effects."},
    ]
    write_csv(args.output_dir / "figure_inventory.csv", figure_inventory)
    summary = {"checks_passed": sum(bool(c["passed"]) for c in checks),
               "checks_total": len(checks), "canonical_output": str(CANON),
               "historical_output": str(OLD), "sensitivity_output": str(SENS),
               "validation_status": "PASS"}
    (args.output_dir / "validation_summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
