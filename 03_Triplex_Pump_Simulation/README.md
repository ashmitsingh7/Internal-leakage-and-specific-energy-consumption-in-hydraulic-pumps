# Triplex-Pump Simulation

This component contains the CAT 1051-like three-plunger Simscape model and its supporting MATLAB resources. The model archive is kept intact under `model/`, including `.slx`, `.ssc`, CAD imports, XML resources, project files and supporting scripts.

## Model facts

The model uses a 24 mm bore, 30 mm stroke, 15 mm crank throw, three plungers phased by 120 degrees, a 958 rpm reference, model gear ratio 2, a 24 V DC source and a model-defined 7 bar source differential. These facts are distinguished from assumptions and calculated quantities in the authoritative research document.

## Execution status

Configuration A leakage sensitivity is preserved as the completed simulation result. Configuration B degradation is incomplete. MATLAB R2026b successfully loaded the consolidated model and completed two non-destructive 3-second healthy baseline runs at 958 rpm and 1028.0298 rpm; their outputs are under `06_Reproducibility/execution_records/`. R2026b still emitted graphics/variant warnings, and this does not establish physical validation.

## Path convention

Scripts derive the project root from their own location and use `model/`, `parameters/`, and `scripts/`. Configuration values live in `parameters/triplex_healthy_config.m`; `configurations/` is not required. They do not require the former Downloads directory.
