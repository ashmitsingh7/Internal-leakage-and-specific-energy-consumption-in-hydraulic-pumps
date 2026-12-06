# Consolidation Record

This folder was created as a self-contained project location. On 25 November 2026, external duplicate trees were removed after SHA-256 verification, and every substantive unique file was moved into this folder. Large historical outputs are retained in `99_Archive`; see `08_Research_Provenance/dedupe_record.md`.

The consolidation repaired active Python and MATLAB path references to use this folder. MATLAB R2026b is installed at `/usr/local/MATLAB/R2026b/bin/matlab` and was used for the checks below; no result is claimed without a recorded execution.

## MATLAB follow-up

MATLAB R2026b was found at `/usr/local/MATLAB/R2026b/bin/matlab`. The model loaded successfully, and two non-destructive 3-second healthy baseline runs completed with accepted summary gates:

| Reference | Output directory | Result |
|---|---|---|
| 958 rpm (`TRP_Par.Spec.target_spd`) | `matlab_baseline_3s_958rpm_20261124/` | accepted; 33 revolutions; `SEC_V = 0.2718 kWh/m^3`; `R_EH = 1.3260` |
| 1028.0298 rpm (`TRP_Par.Spec.target_spd*1.0731`) | `matlab_baseline_3s_20261124/` | accepted; 32 revolutions; `SEC_V = 0.2758 kWh/m^3`; `R_EH = 1.3394` |

These runs verify execution and output extraction only. They do not establish physical accuracy or validate the CAT 1051-like model.
