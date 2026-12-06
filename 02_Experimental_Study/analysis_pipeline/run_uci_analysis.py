"""CLI for the corrected UCI/ZeMA rerun."""

from __future__ import annotations

import argparse
import csv
import json
import os
import sys
from pathlib import Path

import numpy as np

from analysis_pipeline.uci_pipeline import (
    BOOTSTRAP_REPLICATES,
    BOOTSTRAP_SEED,
    compute_cycle_metrics,
    compute_all_metrics,
    class_summary,
    matched_strata,
    read_profile,
    read_sensor,
    run_analysis,
    sha256,
    stratified_effects,
    write_csv,
    write_json,
)


def _write_svg(path: Path, title: str, labels: list[str], values: list[float], y_label: str) -> None:
    width, height = 760, 420
    left, top, plot_w, plot_h = 90, 60, 610, 285
    low = min(0.0, min(values))
    high = max(values) + max(abs(max(values)), 1e-9) * 0.15

    def y(value: float) -> float:
        return top + plot_h * (high - value) / (high - low)

    grid = []
    for fraction in np.linspace(0, 1, 5):
        tick = low + fraction * (high - low)
        yy = y(tick)
        grid.append(
            f'<line x1="{left}" y1="{yy:.2f}" x2="{left+plot_w}" y2="{yy:.2f}" stroke="#dddddd"/>'
            f'<text x="{left-9}" y="{yy+4:.2f}" text-anchor="end" font-size="11">{tick:.3g}</text>'
        )

    bars = []
    bar_w = plot_w / max(len(values), 1) * 0.55
    for i, (label, value) in enumerate(zip(labels, values)):
        x = left + (i + 0.5) * plot_w / len(values)
        bars.append(
            f'<rect x="{x - bar_w/2:.2f}" y="{y(value):.2f}" width="{bar_w:.2f}" '
            f'height="{top + plot_h - y(value):.2f}" fill="#356aa0"/>'
            f'<text x="{x:.2f}" y="{top + plot_h + 24}" text-anchor="middle" '
            f'font-size="13">{label}</text>'
            f'<text x="{x:.2f}" y="{y(value)-7:.2f}" text-anchor="middle" '
            f'font-size="12">{value:.5g}</text>'
        )
    path.write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}">'
        '<rect width="100%" height="100%" fill="white"/>'
        f'<text x="{width/2}" y="28" text-anchor="middle" font-size="18">{title}</text>'
        f'<text transform="translate(18 {top + plot_h/2}) rotate(-90)" text-anchor="middle" '
        f'font-size="13">{y_label}</text>'
        + ''.join(grid)
        + f'<line x1="{left}" y1="{top}" x2="{left}" y2="{top+plot_h}" stroke="black"/>'
        + f'<line x1="{left}" y1="{top+plot_h}" x2="{left+plot_w}" y2="{top+plot_h}" stroke="black"/>'
        + ''.join(bars)
        + f'<text x="{left+plot_w/2}" y="{height-17}" text-anchor="middle" font-size="13">Leakage class</text>'
        + '</svg>\n'
    )


def _write_contrast_svg(path: Path, title: str, panels: list[tuple[str, str, list[tuple[str, float, float, float]]]]) -> None:
    """Write a compact horizontal estimate/CI plot with a zero reference."""
    width, panel_w, gap = 1040, 440, 60
    height = 390
    left0, top, plot_top, plot_h = 72, 30, 88, 218
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}">',
           '<rect width="100%" height="100%" fill="white"/>',
           f'<text x="{width/2}" y="24" text-anchor="middle" font-size="18">{title}</text>']
    colors = ["#356aa0", "#c65d35"]
    for panel_i, (heading, xlabel, rows) in enumerate(panels):
        left = left0 + panel_i * (panel_w + gap)
        x_min = min([r[2] for r in rows] + [0.0])
        x_max = max([r[3] for r in rows] + [0.0])
        span = max(x_max - x_min, 1e-9)
        x_min -= span * .12
        x_max += span * .12
        def sx(v: float) -> float:
            return left + (v - x_min) * panel_w / (x_max - x_min)
        out.append(f'<text x="{left+panel_w/2}" y="58" text-anchor="middle" font-size="15">{heading}</text>')
        for fraction in np.linspace(0, 1, 5):
            tick = x_min + fraction * (x_max - x_min)
            xx = sx(tick)
            out.append(f'<line x1="{xx:.1f}" y1="{plot_top-5}" x2="{xx:.1f}" y2="{plot_top+plot_h}" stroke="#dddddd"/>')
        out.append(f'<line x1="{sx(0):.1f}" y1="{plot_top-5}" x2="{sx(0):.1f}" y2="{plot_top+plot_h}" stroke="#555" stroke-dasharray="5,4"/>')
        for j, (label, est, low, high) in enumerate(rows):
            y = plot_top + 42 + j * 75
            out.extend([
                f'<text x="{left-8}" y="{y+5}" text-anchor="end" font-size="13">{label}</text>',
                f'<line x1="{sx(low):.1f}" y1="{y}" x2="{sx(high):.1f}" y2="{y}" stroke="{colors[j%2]}" stroke-width="3"/>',
                f'<line x1="{sx(low):.1f}" y1="{y-6}" x2="{sx(low):.1f}" y2="{y+6}" stroke="{colors[j%2]}"/>',
                f'<line x1="{sx(high):.1f}" y1="{y-6}" x2="{sx(high):.1f}" y2="{y+6}" stroke="{colors[j%2]}"/>',
                f'<circle cx="{sx(est):.1f}" cy="{y}" r="5" fill="{colors[j%2]}"/>',
                f'<text x="{left+panel_w-2}" y="{y+20}" text-anchor="end" font-size="11">{est:.3g} [{low:.3g}, {high:.3g}]</text>',
            ])
        for fraction in np.linspace(0, 1, 5):
            tick = x_min + fraction * (x_max - x_min)
            xx = sx(tick)
            out.append(f'<line x1="{xx:.1f}" y1="{plot_top+plot_h}" x2="{xx:.1f}" y2="{plot_top+plot_h+5}" stroke="black"/>')
            out.append(f'<text x="{xx:.1f}" y="{plot_top+plot_h+18}" text-anchor="middle" font-size="10">{tick:.3g}</text>')
        out.extend([f'<line x1="{left}" y1="{plot_top+plot_h}" x2="{left+panel_w}" y2="{plot_top+plot_h}" stroke="black"/>',
                    f'<text x="{left+panel_w/2}" y="{height-18}" text-anchor="middle" font-size="13">{xlabel}</text>'])
    out.append('</svg>')
    path.write_text('\n'.join(out) + '\n')


def _sec_ratio_decomposition(strata: list[dict[str, object]], level: int) -> list[dict[str, float]]:
    """Exact SEC contrast decomposition into power, flow and aggregation residual."""
    rows = []
    for s in strata:
        if not bool(s["matched"]):
            continue
        p0 = float(s["mean_electrical_power_W_0"])
        p1 = float(s[f"mean_electrical_power_W_{level}"])
        q0 = float(s["mean_flow_L_min_0"])
        q1 = float(s[f"mean_flow_L_min_{level}"])
        sec0 = float(s["SEC_V_kWh_m3_0"])
        sec1 = float(s[f"SEC_V_kWh_m3_{level}"])
        ratio0, ratio1 = p0 / (60.0 * q0), p1 / (60.0 * q1)
        power = 0.5 * ((p1 - p0) / (60.0*q0) + (p1 - p0) / (60.0*q1))
        flow = 0.5 * ((p0/(60.0*q1) - p0/(60.0*q0)) +
                      (p1/(60.0*q1) - p1/(60.0*q0)))
        residual = (sec1 - ratio1) - (sec0 - ratio0)
        observed = sec1 - sec0
        if not np.isclose(power + flow + residual, observed, rtol=1e-10, atol=1e-12):
            raise AssertionError("SEC decomposition does not close within stratum")
        rows.append({"cooler": float(s["cooler"]), "valve": float(s["valve"]),
                     "accumulator": float(s["accumulator"]),
                     "power_contribution_kWh_m3": power,
                     "flow_contribution_kWh_m3": flow,
                     "aggregation_residual_kWh_m3": residual,
                     "observed_SEC_difference_kWh_m3": observed})
    return rows


def _summarize_sec_decomposition(strata: list[dict[str, object]], output: Path) -> None:
    rows = [s for s in strata if bool(s["matched"])]
    result = []
    detailed = []
    for level in (1, 2):
        components = _sec_ratio_decomposition(rows, level)
        detailed.extend({"contrast": f"{level}_minus_0", **component} for component in components)
        names = ("power_contribution_kWh_m3", "flow_contribution_kWh_m3",
                 "aggregation_residual_kWh_m3", "observed_SEC_difference_kWh_m3")
        arrays = {name: np.array([r[name] for r in components]) for name in names}
        rng = np.random.default_rng(BOOTSTRAP_SEED + level)
        draws = rng.integers(0, len(rows), size=(BOOTSTRAP_REPLICATES, len(rows)))
        observed = float(arrays["observed_SEC_difference_kWh_m3"].mean())
        for name in names:
            vals = arrays[name]
            boot = vals[draws].mean(axis=1)
            estimate = float(vals.mean())
            result.append({
                "contrast": f"{level}_minus_0", "component": name,
                "n_strata": len(rows), "estimate_kWh_m3": estimate,
                "ci95_low": float(np.quantile(boot, .025)),
                "ci95_high": float(np.quantile(boot, .975)),
                "pct_of_observed_SEC_difference": 100.0 * estimate / observed if observed else float("nan"),
            })
    write_csv(output, result)
    write_csv(output.with_name("sec_v_decomposition_by_stratum.csv"), detailed)


def _records_for_interval(profile, eps1, fs1, ps1, start_s, end_s):
    run_ids, records = compute_all_metrics(profile, eps1, fs1, ps1)
    # Recompute only the interval-dependent SEC fields while preserving IDs/labels.
    for cycle_id, record in enumerate(records):
        metrics = compute_cycle_metrics(
            eps1[cycle_id], fs1[cycle_id], ps1[cycle_id],
            loaded_start_s=start_s, loaded_end_s=end_s,
        )
        for name in (
            "SEC_V_kWh_m3", "electric_energy_loaded_J", "volume_loaded_m3",
            "loaded_duration_s", "mean_electrical_power_W", "mean_flow_m3_s",
            "mean_flow_L_min",
        ):
            record[name] = metrics[name]
    return run_ids, records


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--data-dir", type=Path, required=True)
    parser.add_argument("--output-dir", type=Path, required=True)
    args = parser.parse_args()
    out = args.output_dir
    out.mkdir(parents=True, exist_ok=True)
    figures = out / "figures"
    figures.mkdir(exist_ok=True)

    result = run_analysis(args.data_dir)
    profile = result["profile"]
    eps1 = read_sensor(args.data_dir / "EPS1.txt", 2205, 6000)
    fs1 = read_sensor(args.data_dir / "FS1.txt", 2205, 600)
    ps1 = read_sensor(args.data_dir / "PS1.txt", 2205, 6000)
    records = result["records"]
    strata = result["strata"]

    write_csv(out / "cycle_metrics.csv", records)
    write_csv(out / "matched_strata.csv", strata)
    write_csv(
        out / "class_summary.csv",
        [
            {"metric": "R_EH", **row}
            for row in result["class_summary_R_EH"]
        ] + [
            {"metric": "SEC_V_kWh_m3", **row}
            for row in result["class_summary_SEC_V"]
        ],
    )
    matched_rows = [s for s in strata if bool(s["matched"])]
    aggregation_rows = []
    for level in (0, 1, 2):
        cycle_rows = [r for r in records if r["stable_flag"] == 0 and r["leakage"] == level]
        pooled_sec = float(np.mean([r["SEC_V_kWh_m3"] for r in cycle_rows]))
        pooled_power = float(np.mean([r["mean_electrical_power_W"] for r in cycle_rows]))
        pooled_flow = float(np.mean([r["mean_flow_L_min"] for r in cycle_rows]))
        stratum_sec = float(np.mean([s[f"SEC_V_kWh_m3_{level}"] for s in matched_rows]))
        stratum_power = float(np.mean([s[f"mean_electrical_power_W_{level}"] for s in matched_rows]))
        stratum_flow = float(np.mean([s[f"mean_flow_L_min_{level}"] for s in matched_rows]))
        stratum_ratio_means = float(np.mean([
            s[f"mean_electrical_power_W_{level}"] / (60.0 * s[f"mean_flow_L_min_{level}"])
            for s in matched_rows
        ]))
        aggregation_rows.extend([
            {"leakage": level, "estimand": "cycle_pooled_mean_cycle_SEC_V", "value": pooled_sec, "unit": "kWh/m3", "n_strata": 48},
            {"leakage": level, "estimand": "cycle_pooled_mean_electrical_power", "value": pooled_power, "unit": "W", "n_strata": 48},
            {"leakage": level, "estimand": "cycle_pooled_mean_delivered_flow", "value": pooled_flow, "unit": "L/min", "n_strata": 48},
            {"leakage": level, "estimand": "ratio_of_cycle_pooled_mean_power_and_flow", "value": pooled_power / (60.0 * pooled_flow), "unit": "kWh/m3", "n_strata": 48},
            {"leakage": level, "estimand": "equal_stratum_mean_of_class_mean_cycle_SEC_V", "value": stratum_sec, "unit": "kWh/m3", "n_strata": 48},
            {"leakage": level, "estimand": "equal_stratum_mean_electrical_power", "value": stratum_power, "unit": "W", "n_strata": 48},
            {"leakage": level, "estimand": "equal_stratum_mean_delivered_flow", "value": stratum_flow, "unit": "L/min", "n_strata": 48},
            {"leakage": level, "estimand": "ratio_of_equal_stratum_mean_power_and_flow", "value": stratum_power / (60.0 * stratum_flow), "unit": "kWh/m3", "n_strata": 48},
            {"leakage": level, "estimand": "equal_stratum_mean_of_within_stratum_power_flow_ratio", "value": stratum_ratio_means, "unit": "kWh/m3", "n_strata": 48},
            {"leakage": level, "estimand": "aggregation_residual_SEC_minus_within_stratum_ratio", "value": stratum_sec - stratum_ratio_means, "unit": "kWh/m3", "n_strata": 48},
        ])
    write_csv(out / "aggregation_estimands.csv", aggregation_rows)
    effects = [
        result["stratified_R_EH"], result["stratified_SEC_V"],
        stratified_effects(strata, "mean_electrical_power_W"),
        stratified_effects(strata, "mean_flow_L_min"),
    ]
    write_csv(out / "uncertainty_summary.csv", [
        {"analysis": "equal_stratum_bootstrap", **effect} for effect in effects
    ])
    _summarize_sec_decomposition(strata, out / "sec_v_decomposition.csv")

    robustness_rows = []
    for start_s, end_s, label in [
        (0.0, 59.9, "cycle_window_0_to_59_9"),
        (10.0, 59.9, "loaded_interval"),
    ]:
        _, interval_records = _records_for_interval(
            profile, eps1, fs1, ps1, start_s, end_s
        )
        interval_strata = matched_strata(interval_records)
        effect = stratified_effects(
            interval_strata, "SEC_V_kWh_m3",
            seed=BOOTSTRAP_SEED, replicates=BOOTSTRAP_REPLICATES,
        )
        for level in (1, 2):
            robustness_rows.append({
                "interval": label,
                "start_s": start_s,
                "end_s": end_s,
                "metric": "SEC_V_kWh_m3",
                "contrast": f"{level}_minus_0",
                "n_matched_strata": effect["n_strata"],
                "mean_difference": effect[f"contrast_{level}_minus_0_mean"],
                "ci95_low": effect[f"contrast_{level}_minus_0_ci95_low"],
                "ci95_high": effect[f"contrast_{level}_minus_0_ci95_high"],
            })
    write_csv(out / "robustness_summary.csv", robustness_rows)

    run_ids = result["run_ids"]
    run_rows = []
    for run_id in sorted(set(int(x) for x in run_ids)):
        indices = np.flatnonzero(run_ids == run_id)
        stable = int(np.sum(profile[indices, 4] == 0))
        run_rows.append({
            "run_id": run_id,
            "first_cycle_id": int(indices[0]),
            "last_cycle_id": int(indices[-1]),
            "total_cycles": int(indices.size),
            "stable_cycles": stable,
        })
    write_csv(out / "run_summary.csv", run_rows)

    class_rows = result["class_summary_R_EH"]
    _write_svg(
        figures / "R_EH_by_leakage_class.svg",
        "UCI/ZeMA R_EH by stable leakage class",
        ["None", "Weak", "Severe"],
        [row["mean"] for row in class_rows],
        "R_EH (dimensionless)",
    )
    _write_svg(
        figures / "SEC_V_by_leakage_class.svg",
        "UCI/ZeMA SEC_V by stable leakage class",
        ["None", "Weak", "Severe"],
        [row["mean"] for row in result["class_summary_SEC_V"]],
        "SEC_V (kWh/m3)",
    )
    contrast_levels = (1, 2)
    _write_contrast_svg(
        figures / "matched_stratum_contrasts.svg",
        "Matched operating-stratum contrasts (mean difference; 95% bootstrap CI)",
        [
            ("R_EH", "Difference in R_EH", [
                (f"{lev} − none", result["stratified_R_EH"][f"contrast_{lev}_minus_0_mean"],
                 result["stratified_R_EH"][f"contrast_{lev}_minus_0_ci95_low"],
                 result["stratified_R_EH"][f"contrast_{lev}_minus_0_ci95_high"])
                for lev in contrast_levels]),
            ("SEC_V (kWh/m³)", "Difference in SEC_V (kWh/m³)", [
                (f"{lev} − none", result["stratified_SEC_V"][f"contrast_{lev}_minus_0_mean"],
                 result["stratified_SEC_V"][f"contrast_{lev}_minus_0_ci95_low"],
                 result["stratified_SEC_V"][f"contrast_{lev}_minus_0_ci95_high"])
                for lev in contrast_levels]),
        ],
    )
    pe_effect = effects[2]
    flow_effect = effects[3]
    _write_contrast_svg(
        figures / "power_flow_decomposition.svg",
        "Matched-stratum electrical input and delivered flow (95% bootstrap CI)",
        [
            ("Electrical power", "Difference (W)", [
                (f"{lev} − none", pe_effect[f"contrast_{lev}_minus_0_mean"],
                 pe_effect[f"contrast_{lev}_minus_0_ci95_low"], pe_effect[f"contrast_{lev}_minus_0_ci95_high"])
                for lev in contrast_levels]),
            ("Delivered flow", "Difference (L/min)", [
                (f"{lev} − none", flow_effect[f"contrast_{lev}_minus_0_mean"],
                 flow_effect[f"contrast_{lev}_minus_0_ci95_low"], flow_effect[f"contrast_{lev}_minus_0_ci95_high"])
                for lev in contrast_levels]),
        ],
    )

    source_files = [
        "profile.txt", "EPS1.txt", "FS1.txt", "PS1.txt",
        "description.txt", "documentation.txt",
    ]
    manifest = {
        "pipeline": "experimental_analysis.uci_pipeline",
        "pipeline_sha256": sha256(Path(__file__).with_name("uci_pipeline.py")),
        "runner_sha256": sha256(Path(__file__)),
        "original_platform_sec_volume_sha256": sha256(
            Path(__file__).parents[2]
            / "99_Archive"
            / "historical_results"
            / "platform_legacy"
            / "sec_volume.py"
        ),
        "python": sys.version,
        "platform": os.uname().sysname + "-" + os.uname().machine,
        "numpy": np.__version__,
        "data_dir": str(args.data_dir),
        "output_dir": str(out),
        "source_sha256": {name: sha256(args.data_dir / name) for name in source_files},
        "source_rows": 2205,
        "stable_cycles": int(np.sum(profile[:, 4] == 0)),
        "unstable_cycles_excluded": int(np.sum(profile[:, 4] == 1)),
        "matched_strata": int(sum(bool(row["matched"]) for row in strata)),
        "unmatched_strata": int(sum(not bool(row["matched"]) for row in strata)),
        "missing_cycle_ids": 0,
        "duplicate_cycle_ids": 0,
        "duplicate_assignments": 0,
        "invalid_observations": 0,
        "negative_flow_samples": int(np.sum(fs1 < 0)),
        "cycle_index_convention": "zero-based source row index; retained in every output",
        "R_EH_definition": "full-cycle integral EPS1 / full-cycle integral PS1*FS1",
        "R_EH_pressure_channel": "PS1",
        "R_EH_flow_channel": "FS1 linearly interpolated from 10 Hz to 100 Hz",
        "R_EH_interval_s": [0.0, 59.99],
        "SEC_V_interval_s": [10.0, 59.9],
        "SEC_V_method": "native-rate trapezoidal integration of EPS1 and FS1 over shared endpoints [10.0,59.9] s",
        "SEC_V_elapsed_duration_s": 49.9,
        "SEC_V_aggregation": "cycle-level energy divided by cycle-level delivered volume; class summaries are means of cycle ratios",
        "power_flow_aggregation": "cycle-level energy and volume divided by common elapsed duration 49.9 s",
        "historical_SEC_V_method": "rectangular sum(samples)*dt preserved in 08_Research_Provenance/final_codebase_evidence/sec_window_sensitivity",
        "bootstrap_unit": "matched operating-condition stratum",
        "bootstrap_replicates": BOOTSTRAP_REPLICATES,
        "bootstrap_seed": BOOTSTRAP_SEED,
    }
    write_json(out / "execution_manifest.json", manifest)
    output_hash_rows = []
    for path in sorted(out.rglob("*")):
        if path.is_file() and path.name != "output_hashes.csv":
            output_hash_rows.append({
                "path": str(path.relative_to(out)),
                "sha256": sha256(path),
                "bytes": path.stat().st_size,
            })
    write_csv(out / "output_hashes.csv", output_hash_rows)
    print(json.dumps({
        "stable_cycles": manifest["stable_cycles"],
        "matched_strata": manifest["matched_strata"],
        "unmatched_strata": manifest["unmatched_strata"],
        "output_dir": str(out),
    }, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
