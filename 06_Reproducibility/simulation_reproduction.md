# Simulation Reproduction

1. Open MATLAB and set the current directory to `03_Triplex_Pump_Simulation`.
2. Add `parameters/`, `scripts/`, and `model/` with `addpath(genpath(...))` as appropriate.
3. Confirm that `03_Triplex_Pump_Simulation/model/Triplex_Pump.prj` and all CAD/import/resource files exist.
4. Load the preserved model and run only the documented baseline or Configuration A scripts after reviewing their output directories.
5. Do not overwrite preserved results; write new outputs under a new directory in `06_Reproducibility/execution_records/`.
6. Record MATLAB release, Simscape release, model hash, solver settings, errors, and acceptance/rejection gates.

On 2026-11-24, MATLAB R2026b loaded the consolidated model and completed non-destructive 3-second healthy baseline runs at 958 rpm and 1028.0298 rpm. Their accepted summaries and raw outputs are in `execution_records/matlab_baseline_3s_958rpm_20261124/` and `execution_records/matlab_baseline_3s_20261124/`. These are execution checks, not physical validation. Configuration B degradation is not a completed reproducible result.
