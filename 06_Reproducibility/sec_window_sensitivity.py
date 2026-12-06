"""Non-destructive SEC_V integration-window sensitivity analysis.

This sidecar compares the preserved historical sample-sum calculation with
trapezoidal integration over the same timestamped interval [10.0, 59.9] s.
It reads original data and writes only to the requested output directory.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import sys
from pathlib import Path

import numpy as np


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "02_Experimental_Study"))
from analysis_pipeline.uci_pipeline import (  # noqa: E402
    BOOTSTRAP_REPLICATES,
    BOOTSTRAP_SEED,
    read_profile,
    read_sensor,
)


START_S = 10.0
END_S = 59.9
EPS_HZ = 100.0
FS_HZ = 10.0
ELAPSED_S = END_S - START_S
LEAKAGE_LEVELS = (0, 1, 2)
CONTRASTS = ((1, 0), (2, 0), (2, 1))


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def write_csv(path: Path, rows: list[dict[str, object]]) -> None:
    if not rows:
        raise ValueError(f"refusing to write empty table: {path}")
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as stream:
        fields = list(dict.fromkeys(key for row in rows for key in row))
        writer = csv.DictWriter(stream, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)


def trapezoid(values: np.ndarray, rate_hz: float) -> float:
    """Trapezoid integral for uniformly sampled values, without API version assumptions."""
    return float((np.sum(values[1:-1]) + 0.5 * (values[0] + values[-1])) / rate_hz)


def percentile_ci(values: np.ndarray, seed: int) -> tuple[float, float]:
    rng = np.random.default_rng(seed)
    draws = rng.integers(0, values.size, size=(BOOTSTRAP_REPLICATES, values.size))
    means = values[draws].mean(axis=1)
    return float(np.quantile(means, 0.025)), float(np.quantile(means, 0.975))


def summarize(records: list[dict[str, float]], strata_keys: list[tuple[int, int, int]]):
    metrics = (
        "SEC_historical_kWh_m3", "SEC_common_trapezoid_kWh_m3",
        "Pe_historical_W", "Pe_common_trapezoid_W",
        "Q_historical_L_min", "Q_common_trapezoid_L_min",
    )
    matched: list[dict[str, object]] = []
    for key in strata_keys:
        group = [r for r in records if r["stable_flag"] == 0 and
                 (r["cooler"], r["valve"], r["accumulator"]) == key]
        by_class = {lev: [r for r in group if r["leakage"] == lev]
                    for lev in LEAKAGE_LEVELS}
        if not all(by_class[lev] for lev in LEAKAGE_LEVELS):
            continue
        row: dict[str, object] = {"cooler": key[0], "valve": key[1], "accumulator": key[2]}
        for metric in metrics:
            for lev in LEAKAGE_LEVELS:
                row[f"{metric}_{lev}"] = float(np.mean([r[metric] for r in by_class[lev]]))
        matched.append(row)

    class_rows: list[dict[str, object]] = []
    for metric in metrics:
        for lev in LEAKAGE_LEVELS:
            values = np.array([r[metric] for r in records
                               if r["stable_flag"] == 0 and r["leakage"] == lev])
            class_rows.append({"metric": metric, "leakage": lev, "n_cycles": values.size,
                               "mean": float(values.mean()), "sample_sd": float(values.std(ddof=1))})

    contrast_rows: list[dict[str, object]] = []
    for metric in metrics:
        for leak, reference in CONTRASTS:
            differences = np.array([float(s[f"{metric}_{leak}"]) - float(s[f"{metric}_{reference}"])
                                    for s in matched])
            reference_means = np.array([float(s[f"{metric}_{reference}"]) for s in matched])
            # Preserve the established contrast-specific seed scheme (seed + leakage level).
            seed = BOOTSTRAP_SEED + leak
            rng = np.random.default_rng(seed)
            draws = rng.integers(0, differences.size,
                                 size=(BOOTSTRAP_REPLICATES, differences.size))
            boot_diff = differences[draws].mean(axis=1)
            boot_ref = reference_means[draws].mean(axis=1)
            low, high = (float(np.quantile(boot_diff, 0.025)),
                         float(np.quantile(boot_diff, 0.975)))
            rel_estimate = 100.0 * differences.mean() / reference_means.mean()
            boot_rel = 100.0 * boot_diff / boot_ref
            rel_low, rel_high = (float(np.quantile(boot_rel, 0.025)),
                                 float(np.quantile(boot_rel, 0.975)))
            contrast_rows.append({
                "metric": metric, "contrast": f"{leak}_minus_{reference}",
                "n_strata": len(matched), "equal_stratum_difference": float(differences.mean()),
                "ci95_low": low, "ci95_high": high,
                "relative_pct_vs_reference_equal_stratum": float(rel_estimate),
                "relative_pct_ci95_low": rel_low, "relative_pct_ci95_high": rel_high,
                "direction_consistent_strata": int(np.sum(differences > 0)) if differences.mean() >= 0
                    else int(np.sum(differences < 0)),
            })
    return matched, class_rows, contrast_rows


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--data-dir", type=Path, default=ROOT / "02_Experimental_Study/original_data")
    parser.add_argument("--output-dir", type=Path, required=True)
    args = parser.parse_args()
    args.output_dir.mkdir(parents=True, exist_ok=True)

    profile = read_profile(args.data_dir / "profile.txt")
    eps = read_sensor(args.data_dir / "EPS1.txt", 2205, 6000)
    flow = read_sensor(args.data_dir / "FS1.txt", 2205, 600)
    t_eps = np.arange(eps.shape[1], dtype=float) / EPS_HZ
    t_flow = np.arange(flow.shape[1], dtype=float) / FS_HZ
    i_eps = np.flatnonzero((t_eps >= START_S) & (t_eps <= END_S))
    i_flow = np.flatnonzero((t_flow >= START_S) & (t_flow <= END_S))
    if (i_eps[0], i_eps[-1], i_eps.size) != (1000, 5990, 4991):
        raise AssertionError("unexpected EPS1 timestamp selection")
    if (i_flow[0], i_flow[-1], i_flow.size) != (100, 599, 500):
        raise AssertionError("unexpected FS1 timestamp selection")

    records: list[dict[str, float]] = []
    for cycle in range(profile.shape[0]):
        e_old = float(np.sum(eps[cycle, i_eps]) / EPS_HZ)
        v_old = float(np.sum(flow[cycle, i_flow]) / FS_HZ) * 1e-3 / 60.0
        e_trap = trapezoid(eps[cycle, i_eps], EPS_HZ)
        v_trap = trapezoid(flow[cycle, i_flow], FS_HZ) * 1e-3 / 60.0
        if min(e_old, v_old, e_trap, v_trap) <= 0:
            raise ValueError(f"non-positive energy or volume in cycle {cycle}")
        rec = {
            "stable_flag": int(profile[cycle, 4]), "leakage": int(profile[cycle, 2]),
            "cooler": int(profile[cycle, 0]), "valve": int(profile[cycle, 1]),
            "accumulator": int(profile[cycle, 3]),
            "SEC_historical_kWh_m3": (e_old / 3.6e6) / v_old,
            "SEC_common_trapezoid_kWh_m3": (e_trap / 3.6e6) / v_trap,
            "Pe_historical_W": e_old / ELAPSED_S,
            "Pe_common_trapezoid_W": e_trap / ELAPSED_S,
            "Q_historical_L_min": v_old / ELAPSED_S * 60.0 * 1e3,
            "Q_common_trapezoid_L_min": v_trap / ELAPSED_S * 60.0 * 1e3,
        }
        records.append(rec)

    keys = sorted({(int(profile[k, 0]), int(profile[k, 1]), int(profile[k, 3]))
                   for k in range(profile.shape[0]) if profile[k, 4] == 0})
    matched, class_rows, contrast_rows = summarize(records, keys)
    write_csv(args.output_dir / "class_summary.csv", class_rows)
    write_csv(args.output_dir / "matched_stratum_means.csv", matched)
    write_csv(args.output_dir / "matched_contrasts.csv", contrast_rows)
    class_lookup = {(str(r["metric"]), int(r["leakage"])): float(r["mean"])
                    for r in class_rows}
    comparison_rows: list[dict[str, object]] = []
    metric_pairs = (
        ("SEC_historical_kWh_m3", "SEC_common_trapezoid_kWh_m3"),
        ("Pe_historical_W", "Pe_common_trapezoid_W"),
        ("Q_historical_L_min", "Q_common_trapezoid_L_min"),
    )
    for historical_metric, corrected_metric in metric_pairs:
        for lev in LEAKAGE_LEVELS:
            old_mean = class_lookup[(historical_metric, lev)]
            new_mean = class_lookup[(corrected_metric, lev)]
            comparison_rows.append({
                "estimand": "cycle_pooled_class_mean", "metric": historical_metric,
                "leakage_or_contrast": lev, "historical_estimate": old_mean,
                "corrected_estimate": new_mean, "absolute_change": new_mean - old_mean,
                "change_pct_vs_historical": 100.0 * (new_mean / old_mean - 1.0),
            })
    contrast_lookup = {(str(r["metric"]), str(r["contrast"])): r for r in contrast_rows}
    for old_metric, new_metric in metric_pairs:
        for leak, reference in CONTRASTS:
            contrast = f"{leak}_minus_{reference}"
            old = contrast_lookup[(old_metric, contrast)]
            new = contrast_lookup[(new_metric, contrast)]
            old_est, new_est = float(old["equal_stratum_difference"]), float(new["equal_stratum_difference"])
            comparison_rows.append({
                "estimand": "equal_stratum_contrast", "metric": old_metric,
                "leakage_or_contrast": contrast, "historical_estimate": old_est,
                "corrected_estimate": new_est, "absolute_change": new_est - old_est,
                "change_pct_vs_historical": 100.0 * (new_est / old_est - 1.0) if old_est else float("nan"),
                "historical_ci95_low": old["ci95_low"], "historical_ci95_high": old["ci95_high"],
                "corrected_ci95_low": new["ci95_low"], "corrected_ci95_high": new["ci95_high"],
                "ci95_low_change": float(new["ci95_low"]) - float(old["ci95_low"]),
                "ci95_high_change": float(new["ci95_high"]) - float(old["ci95_high"]),
            })
    write_csv(args.output_dir / "historical_vs_corrected.csv", comparison_rows)
    window_rows = [
        {"channel": "EPS1", "rate_Hz": EPS_HZ, "first_index_zero_based": int(i_eps[0]),
         "last_index_zero_based": int(i_eps[-1]), "n_samples": int(i_eps.size),
         "first_time_s": float(t_eps[i_eps[0]]), "last_time_s": float(t_eps[i_eps[-1]]),
         "elapsed_endpoint_span_s": float(t_eps[i_eps[-1]] - t_eps[i_eps[0]]),
         "rectangular_sum_equivalent_s": float(i_eps.size / EPS_HZ)},
        {"channel": "FS1", "rate_Hz": FS_HZ, "first_index_zero_based": int(i_flow[0]),
         "last_index_zero_based": int(i_flow[-1]), "n_samples": int(i_flow.size),
         "first_time_s": float(t_flow[i_flow[0]]), "last_time_s": float(t_flow[i_flow[-1]]),
         "elapsed_endpoint_span_s": float(t_flow[i_flow[-1]] - t_flow[i_flow[0]]),
         "rectangular_sum_equivalent_s": float(i_flow.size / FS_HZ)},
    ]
    write_csv(args.output_dir / "sample_window_evidence.csv", window_rows)
    manifest = {
        "analysis": "non-destructive SEC_V integration sensitivity",
        "historical_method": "sum of EPS1[10.0<=t<=59.9]*0.01; sum of FS1[10.0<=t<=59.9]*0.1",
        "recommended_sensitivity_method": "trapezoid at native sampling rates on shared endpoints [10.0,59.9] s",
        "common_elapsed_duration_s": ELAPSED_S,
        "selection": {"EPS1": [int(i_eps[0]), int(i_eps[-1]), int(i_eps.size)],
                      "FS1": [int(i_flow[0]), int(i_flow[-1]), int(i_flow.size)]},
        "stable_cycles": int(np.sum(profile[:, 4] == 0)),
        "matched_strata": len(matched), "bootstrap_replicates": BOOTSTRAP_REPLICATES,
        "bootstrap_seed": BOOTSTRAP_SEED,
        "input_sha256": {name: sha256(args.data_dir / name)
                         for name in ("profile.txt", "EPS1.txt", "FS1.txt")},
        "script_sha256": sha256(Path(__file__)),
    }
    (args.output_dir / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
