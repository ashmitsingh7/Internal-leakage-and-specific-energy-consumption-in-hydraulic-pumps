import numpy as np
import pytest

from analysis_pipeline.uci_pipeline import (
    assign_run_ids,
    compute_all_metrics,
    compute_cycle_metrics,
    integrate_trapezoid,
    matched_strata,
    sample_indices,
    stratified_effects,
    validate_cycle_ids,
    validate_cycle_alignment,
)


def synthetic_cycle_inputs():
    eps = np.full(6000, 100.0)
    flow = np.full(600, 6.0)
    pressure = np.full(6000, 10.0)
    return eps, flow, pressure


def test_loaded_interval_boundaries():
    assert sample_indices(100, 10.0, 59.9, 6000)[[0, -1]].tolist() == [1000, 5990]
    assert sample_indices(10, 10.0, 59.9, 600)[[0, -1]].tolist() == [100, 599]


def test_run_ids_split_on_condition_changes():
    profile = np.array([
        [3, 100, 0, 130, 0],
        [3, 100, 0, 130, 1],
        [3, 100, 1, 130, 0],
        [3, 90, 1, 130, 0],
    ])
    assert assign_run_ids(profile).tolist() == [1, 1, 2, 3]


def test_alignment_rejects_duplicate_or_misaligned_cycle_ids():
    profile = np.zeros((3, 5), dtype=int)
    assert validate_cycle_alignment(profile, np.zeros((3, 2))).tolist() == [0, 1, 2]
    with pytest.raises(ValueError):
        validate_cycle_alignment(profile, np.zeros((2, 2)))
    with pytest.raises(ValueError, match="duplicate"):
        validate_cycle_ids(np.array([0, 0, 2]), 3)
    with pytest.raises(ValueError, match="missing"):
        validate_cycle_ids(np.array([0, 1, 3]), 3)


def test_derived_units_and_constant_signal_values():
    eps, flow, pressure = synthetic_cycle_inputs()
    metrics = compute_cycle_metrics(eps, flow, pressure)
    assert metrics["electric_energy_full_J"] == pytest.approx(6000.0)
    expected_volume = 6.0 * 49.9 * 1e-3 / 60.0
    assert metrics["volume_loaded_m3"] == pytest.approx(expected_volume)
    assert metrics["electric_energy_loaded_J"] == pytest.approx(100.0 * 49.9)
    assert metrics["loaded_duration_s"] == pytest.approx(49.9)
    assert metrics["mean_electrical_power_W"] == pytest.approx(100.0)
    assert metrics["mean_flow_L_min"] == pytest.approx(6.0)
    assert metrics["hydraulic_work_full_J"] == pytest.approx(10e5 * 6e-3 / 60 * 60)
    assert metrics["R_EH"] == pytest.approx(6000.0 / metrics["hydraulic_work_full_J"])


def test_trapezoid_integrates_linear_samples_over_endpoint_span():
    rate = 10.0
    times = np.arange(11) / rate
    values = 2.0 * times + 3.0
    assert integrate_trapezoid(values, rate) == pytest.approx(4.0)


def test_sec_channels_use_equal_elapsed_duration_without_changing_full_cycle_reh():
    eps, flow, pressure = synthetic_cycle_inputs()
    metrics = compute_cycle_metrics(eps, flow, pressure)
    expected_reh = 6000.0 / metrics["hydraulic_work_full_J"]
    assert metrics["R_EH"] == pytest.approx(expected_reh)
    assert metrics["loaded_duration_s"] == pytest.approx(49.9)
    assert metrics["SEC_V_kWh_m3"] == pytest.approx(
        metrics["mean_electrical_power_W"] /
        (60.0 * metrics["mean_flow_L_min"])
    )


def test_matching_uses_each_leakage_class_once():
    eps, flow, pressure = synthetic_cycle_inputs()
    profile = np.array([
        [3, 100, 0, 130, 0],
        [3, 100, 1, 130, 0],
        [3, 100, 2, 130, 0],
    ])
    # Distinguish classes by energy while keeping valid dimensions.
    eps_rows = np.vstack([eps, np.full(6000, 200.0), np.full(6000, 300.0)])
    fs_rows = np.vstack([flow, flow, flow])
    ps_rows = np.vstack([pressure, pressure, pressure])
    _, records = compute_all_metrics(profile, eps_rows, fs_rows, ps_rows)
    strata = matched_strata(records)
    assert len(strata) == 1
    row = strata[0]
    assert row["n_0"] == row["n_1"] == row["n_2"] == 1
    assert row["R_EH_1"] != row["R_EH_2"]
    assert row["R_EH_diff_1_minus_0"] != row["R_EH_diff_2_minus_0"]
    assert row["mean_electrical_power_W_1"] > row["mean_electrical_power_W_0"]
    assert row["mean_flow_L_min_1"] == pytest.approx(row["mean_flow_L_min_0"])


def test_unmatched_stratum_is_explicit_and_excluded_from_effect():
    eps, flow, pressure = synthetic_cycle_inputs()
    profile = np.array([
        [3, 100, 0, 130, 0],
        [3, 100, 1, 130, 0],
    ])
    _, records = compute_all_metrics(
        profile,
        np.vstack([eps, eps]),
        np.vstack([flow, flow]),
        np.vstack([pressure, pressure]),
    )
    strata = matched_strata(records)
    assert strata[0]["matched"] is False
    result = stratified_effects(strata, "R_EH", replicates=100)
    assert result["n_strata"] == 0


def test_repeated_analysis_is_deterministic():
    eps, flow, pressure = synthetic_cycle_inputs()
    profile = np.array([
        [3, 100, 0, 130, 0],
        [3, 100, 1, 130, 0],
        [3, 100, 2, 130, 0],
    ])
    args = (profile, np.vstack([eps, eps, eps]), np.vstack([flow, flow, flow]),
            np.vstack([pressure, pressure, pressure]))
    _, first = compute_all_metrics(*args)
    _, second = compute_all_metrics(*args)
    assert first == second
