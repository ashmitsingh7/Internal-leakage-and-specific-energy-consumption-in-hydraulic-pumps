"""Corrected, traceable UCI/ZeMA analysis pipeline.

The original ``platform.sec_volume`` module is preserved unchanged.  This
module keeps the source row index as ``cycle_id`` throughout the analysis,
computes each leakage class from its own observations, and makes the
historical R_EH definition explicit:

    R_EH = integral(EPS1 dt) / integral(PS1 * FS1 dt)

EPS1 and PS1 are sampled at 100 Hz. FS1 is linearly interpolated from 10 Hz
to the PS1 time grid. Pressure is converted from bar to Pa and flow from
L/min to m3/s. The historical metric uses the complete 60-second cycle.

SEC_V uses native-rate trapezoidal integration over the common loaded interval
[10.0, 59.9] seconds. It must not be confused with R_EH.
"""

from __future__ import annotations

import csv
import hashlib
import json
from pathlib import Path
from typing import Iterable

import numpy as np


EXPECTED_CYCLES = 2205
EPS_RATE_HZ = 100.0
FS_RATE_HZ = 10.0
PRESSURE_RATE_HZ = 100.0
LOADED_START_S = 10.0
LOADED_END_S = 59.9
BOOTSTRAP_SEED = 20261123
BOOTSTRAP_REPLICATES = 10_000


def read_profile(path: Path) -> np.ndarray:
    """Read and validate the five profile columns, preserving row order."""
    data = np.loadtxt(path, dtype=np.int64)
    if data.ndim != 2 or data.shape[1] != 5:
        raise ValueError(f"profile must have shape (n, 5), got {data.shape}")
    if data.shape[0] != EXPECTED_CYCLES:
        raise ValueError(f"expected {EXPECTED_CYCLES} profile rows, got {data.shape[0]}")
    if not np.isin(data[:, 4], (0, 1)).all():
        raise ValueError("stable_flag must contain only 0 and 1")
    if not np.isin(data[:, 2], (0, 1, 2)).all():
        raise ValueError("leakage must contain only 0, 1 and 2")
    return data


def read_sensor(path: Path, expected_rows: int, expected_columns: int) -> np.ndarray:
    """Read a raw sensor matrix and reject shape, NaN and infinity errors."""
    data = np.loadtxt(path, dtype=np.float64)
    if data.shape != (expected_rows, expected_columns):
        raise ValueError(
            f"{path.name} must have shape {(expected_rows, expected_columns)}, "
            f"got {data.shape}"
        )
    if not np.isfinite(data).all():
        raise ValueError(f"{path.name} contains non-finite values")
    return data


def validate_cycle_ids(cycle_ids: np.ndarray, expected_rows: int) -> np.ndarray:
    """Validate an explicit zero-based cycle-ID vector for gaps and duplicates."""
    ids = np.asarray(cycle_ids, dtype=np.int64)
    if ids.ndim != 1 or ids.size != expected_rows:
        raise ValueError("cycle IDs must be one-dimensional and match source rows")
    expected = np.arange(expected_rows, dtype=np.int64)
    if np.unique(ids).size != ids.size:
        raise ValueError("duplicate cycle identifiers")
    if not np.array_equal(np.sort(ids), expected):
        raise ValueError("cycle identifiers contain a missing or unexpected row")
    return ids


def validate_cycle_alignment(profile: np.ndarray, *sensors: np.ndarray) -> np.ndarray:
    """Return unique zero-based cycle IDs and verify every sensor row aligns."""
    cycle_ids = validate_cycle_ids(np.arange(profile.shape[0]), profile.shape[0])
    for sensor in sensors:
        if sensor.shape[0] != cycle_ids.size:
            raise ValueError("sensor row count does not match profile cycle count")
    return cycle_ids


def assign_run_ids(profile: np.ndarray) -> np.ndarray:
    """Assign contiguous operating-run IDs before any stable-cycle filtering."""
    if profile.ndim != 2 or profile.shape[1] != 5:
        raise ValueError("profile must have five columns")
    changes = np.zeros(profile.shape[0], dtype=bool)
    changes[0] = True
    changes[1:] = np.any(profile[1:, :4] != profile[:-1, :4], axis=1)
    return np.cumsum(changes, dtype=np.int64)


def sample_indices(
    rate_hz: float,
    start_s: float = LOADED_START_S,
    end_s: float = LOADED_END_S,
    n_samples: int | None = None,
) -> np.ndarray:
    """Return inclusive indices for the explicitly documented sample interval."""
    if start_s < 0 or end_s < start_s:
        raise ValueError("invalid time interval")
    if n_samples is None:
        n_samples = int(round(end_s * rate_hz)) + 1
    times = np.arange(n_samples, dtype=np.float64) / rate_hz
    return np.flatnonzero((times >= start_s) & (times <= end_s))


def integrate_samples(values: np.ndarray, rate_hz: float) -> float:
    """Historical rectangular sum integral, retained for audit compatibility."""
    values = np.asarray(values, dtype=np.float64)
    if values.ndim != 1 or values.size == 0:
        raise ValueError("values must be a non-empty one-dimensional array")
    return float(np.sum(values) / rate_hz)


def integrate_trapezoid(values: np.ndarray, rate_hz: float) -> float:
    """Integrate point samples at a uniform rate using endpoint trapezoids."""
    values = np.asarray(values, dtype=np.float64)
    if values.ndim != 1 or values.size < 2:
        raise ValueError("trapezoidal integration requires at least two samples")
    return float((np.sum(values[1:-1]) + 0.5 * (values[0] + values[-1])) / rate_hz)


def _interpolate_flow_to_pressure_grid(flow_lpm: np.ndarray) -> np.ndarray:
    flow_times = np.arange(flow_lpm.size, dtype=np.float64) / FS_RATE_HZ
    pressure_times = np.arange(6000, dtype=np.float64) / PRESSURE_RATE_HZ
    return np.interp(pressure_times, flow_times, flow_lpm)


def compute_cycle_metrics(
    eps1: np.ndarray,
    fs1: np.ndarray,
    ps1: np.ndarray,
    loaded_start_s: float = LOADED_START_S,
    loaded_end_s: float = LOADED_END_S,
) -> dict[str, float]:
    """Compute full-cycle R_EH and common-window SEC/power/flow for one cycle."""
    if eps1.shape != (6000,) or ps1.shape != (6000,) or fs1.shape != (600,):
        raise ValueError("expected EPS1/PS1 length 6000 and FS1 length 600")
    flow_100hz_lpm = _interpolate_flow_to_pressure_grid(fs1)
    flow_m3s = flow_100hz_lpm * 1e-3 / 60.0
    pressure_pa = ps1 * 1e5
    dt = 1.0 / PRESSURE_RATE_HZ

    full_electric_energy_j = float(np.sum(eps1) * dt)
    full_hydraulic_work_j = float(np.sum(pressure_pa * flow_m3s) * dt)
    if full_hydraulic_work_j <= 0:
        raise ValueError("full-cycle hydraulic work must be positive")

    eps_idx = sample_indices(EPS_RATE_HZ, loaded_start_s, loaded_end_s, eps1.size)
    fs_idx = sample_indices(FS_RATE_HZ, loaded_start_s, loaded_end_s, fs1.size)
    loaded_electric_energy_j = integrate_trapezoid(eps1[eps_idx], EPS_RATE_HZ)
    loaded_volume_m3 = integrate_trapezoid(fs1[fs_idx], FS_RATE_HZ) * 1e-3 / 60.0
    if loaded_volume_m3 <= 0:
        raise ValueError("loaded-window volume must be positive")
    loaded_duration_s = (
        (eps_idx[-1] - eps_idx[0]) / EPS_RATE_HZ
    )
    if not np.isclose(loaded_duration_s, (fs_idx[-1] - fs_idx[0]) / FS_RATE_HZ):
        raise ValueError("SEC_V channels do not cover the same elapsed duration")
    mean_electrical_power_w = loaded_electric_energy_j / loaded_duration_s
    mean_flow_m3s = loaded_volume_m3 / loaded_duration_s

    return {
        "electric_energy_full_J": full_electric_energy_j,
        "hydraulic_work_full_J": full_hydraulic_work_j,
        "R_EH": full_electric_energy_j / full_hydraulic_work_j,
        "electric_energy_loaded_J": loaded_electric_energy_j,
        "volume_loaded_m3": loaded_volume_m3,
        "loaded_duration_s": loaded_duration_s,
        "mean_electrical_power_W": mean_electrical_power_w,
        "mean_flow_m3_s": mean_flow_m3s,
        "mean_flow_L_min": mean_flow_m3s * 60.0 * 1e3,
        "SEC_V_kWh_m3": (loaded_electric_energy_j / 3.6e6) / loaded_volume_m3,
    }


def compute_all_metrics(
    profile: np.ndarray,
    eps1: np.ndarray,
    fs1: np.ndarray,
    ps1: np.ndarray,
) -> tuple[np.ndarray, list[dict[str, float]]]:
    """Compute metrics while retaining source cycle IDs and run IDs."""
    cycle_ids = validate_cycle_alignment(profile, eps1, fs1, ps1)
    run_ids = assign_run_ids(profile)
    records: list[dict[str, float]] = []
    for cycle_id in cycle_ids:
        metrics = compute_cycle_metrics(eps1[cycle_id], fs1[cycle_id], ps1[cycle_id])
        record: dict[str, float] = {
            "cycle_id": int(cycle_id),
            "run_id": int(run_ids[cycle_id]),
            "cooler": int(profile[cycle_id, 0]),
            "valve": int(profile[cycle_id, 1]),
            "leakage": int(profile[cycle_id, 2]),
            "accumulator": int(profile[cycle_id, 3]),
            "stable_flag": int(profile[cycle_id, 4]),
        }
        record.update(metrics)
        records.append(record)
    return run_ids, records


def _records_for_stratum(records: list[dict[str, float]], key: tuple[int, int, int]) -> list[dict[str, float]]:
    return [
        r for r in records
        if r["stable_flag"] == 0 and (r["cooler"], r["valve"], r["accumulator"]) == key
    ]


def matched_strata(records: list[dict[str, float]]) -> list[dict[str, object]]:
    """Create one row per operating stratum with independently computed classes."""
    keys = sorted({
        (int(r["cooler"]), int(r["valve"]), int(r["accumulator"]))
        for r in records if r["stable_flag"] == 0
    })
    output: list[dict[str, object]] = []
    for key in keys:
        rows = _records_for_stratum(records, key)
        by_class = {
            k: [r for r in rows if r["leakage"] == k]
            for k in (0, 1, 2)
        }
        present = all(by_class[k] for k in (0, 1, 2))
        row: dict[str, object] = {
            "cooler": key[0],
            "valve": key[1],
            "accumulator": key[2],
            "n_0": len(by_class[0]),
            "n_1": len(by_class[1]),
            "n_2": len(by_class[2]),
            "matched": present,
        }
        for metric in (
            "R_EH", "SEC_V_kWh_m3", "mean_electrical_power_W", "mean_flow_L_min"
        ):
            means = {
                k: float(np.mean([r[metric] for r in by_class[k]]))
                if by_class[k] else float("nan")
                for k in (0, 1, 2)
            }
            row[f"{metric}_0"] = means[0]
            row[f"{metric}_1"] = means[1]
            row[f"{metric}_2"] = means[2]
            row[f"{metric}_diff_1_minus_0"] = means[1] - means[0] if present else float("nan")
            row[f"{metric}_diff_2_minus_0"] = means[2] - means[0] if present else float("nan")
        output.append(row)
    return output


def class_summary(records: list[dict[str, float]], metric: str) -> list[dict[str, float]]:
    """Return descriptive stable-cycle summaries by leakage class."""
    output = []
    for leakage in (0, 1, 2):
        values = np.array([
            r[metric] for r in records
            if r["stable_flag"] == 0 and r["leakage"] == leakage
        ], dtype=float)
        output.append({
            "leakage": leakage,
            "n_cycles": int(values.size),
            "mean": float(values.mean()),
            "sample_sd": float(values.std(ddof=1)),
            "median": float(np.median(values)),
            "min": float(values.min()),
            "max": float(values.max()),
        })
    return output


def _bootstrap_ci(values: np.ndarray, seed: int, replicates: int) -> tuple[float, float]:
    if values.size == 0:
        return float("nan"), float("nan")
    rng = np.random.default_rng(seed)
    draws = rng.integers(0, values.size, size=(replicates, values.size))
    estimates = values[draws].mean(axis=1)
    return float(np.quantile(estimates, 0.025)), float(np.quantile(estimates, 0.975))


def stratified_effects(
    strata: list[dict[str, object]],
    metric: str,
    seed: int = BOOTSTRAP_SEED,
    replicates: int = BOOTSTRAP_REPLICATES,
) -> dict[str, object]:
    """Summarize equal-stratum contrasts and relative changes with paired stratum bootstrap CIs."""
    matched = [s for s in strata if bool(s["matched"])]
    result: dict[str, object] = {"metric": metric, "n_strata": len(matched)}
    if not matched:
        for level in (1, 2):
            result[f"contrast_{level}_minus_0_mean"] = float("nan")
            result[f"contrast_{level}_minus_0_sd"] = float("nan")
            result[f"contrast_{level}_minus_0_ci95_low"] = float("nan")
            result[f"contrast_{level}_minus_0_ci95_high"] = float("nan")
            result[f"contrast_{level}_minus_0_relative_pct"] = float("nan")
            result[f"contrast_{level}_minus_0_relative_pct_ci95_low"] = float("nan")
            result[f"contrast_{level}_minus_0_relative_pct_ci95_high"] = float("nan")
        return result
    for level in (1, 2):
        values = np.array([
            float(s[f"{metric}_diff_{level}_minus_0"]) for s in matched
        ])
        reference = np.array([float(s[f"{metric}_0"]) for s in matched])
        rng = np.random.default_rng(seed + level)
        draws = rng.integers(0, values.size, size=(replicates, values.size))
        boot_diff = values[draws].mean(axis=1)
        boot_reference = reference[draws].mean(axis=1)
        low, high = float(np.quantile(boot_diff, .025)), float(np.quantile(boot_diff, .975))
        relative = 100.0 * float(values.mean()) / float(reference.mean())
        boot_relative = 100.0 * boot_diff / boot_reference
        result[f"contrast_{level}_minus_0_mean"] = float(values.mean())
        result[f"contrast_{level}_minus_0_sd"] = float(values.std(ddof=1))
        result[f"contrast_{level}_minus_0_ci95_low"] = low
        result[f"contrast_{level}_minus_0_ci95_high"] = high
        result[f"contrast_{level}_minus_0_relative_pct"] = relative
        result[f"contrast_{level}_minus_0_relative_pct_ci95_low"] = float(np.quantile(boot_relative, .025))
        result[f"contrast_{level}_minus_0_relative_pct_ci95_high"] = float(np.quantile(boot_relative, .975))
        result[f"contrast_{level}_minus_0_direction_consistent_strata"] = int(
            np.sum(values > 0) if values.mean() >= 0 else np.sum(values < 0)
        )
    return result


def run_analysis(data_dir: Path) -> dict[str, object]:
    """Run the corrected analysis from raw source files."""
    profile = read_profile(data_dir / "profile.txt")
    eps1 = read_sensor(data_dir / "EPS1.txt", EXPECTED_CYCLES, 6000)
    fs1 = read_sensor(data_dir / "FS1.txt", EXPECTED_CYCLES, 600)
    ps1 = read_sensor(data_dir / "PS1.txt", EXPECTED_CYCLES, 6000)
    run_ids, records = compute_all_metrics(profile, eps1, fs1, ps1)
    strata = matched_strata(records)
    return {
        "profile": profile,
        "run_ids": run_ids,
        "records": records,
        "strata": strata,
        "class_summary_R_EH": class_summary(records, "R_EH"),
        "class_summary_SEC_V": class_summary(records, "SEC_V_kWh_m3"),
        "stratified_R_EH": stratified_effects(strata, "R_EH"),
        "stratified_SEC_V": stratified_effects(strata, "SEC_V_kWh_m3"),
    }


def write_csv(path: Path, rows: Iterable[dict[str, object]]) -> None:
    rows = list(rows)
    if not rows:
        raise ValueError(f"cannot write empty table: {path}")
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def write_json(path: Path, data: dict[str, object]) -> None:
    path.write_text(json.dumps(data, indent=2, sort_keys=True) + "\n")
