# Deduplication and Consolidation Record

**Date:** 25 November 2026
**Scope:** all paper-related material under `/home/singh`

## Policy

1. The consolidated research folder is the single canonical location.
2. A file was deleted from an external location only after its SHA-256 hash was found in the canonical folder, or after it had been moved into `99_Archive`.
3. Generated caches (`__pycache__`, `.pytest_cache`, `slprj`, `*.slxc`, `*.pyc`) were not preserved.
4. No substantive unique document, script, result or figure was discarded.

## What was moved in

| Item | Destination |
|---|---|
| Current manuscript `Leakage_Energy_Indicators_Research_Paper_v6.docx` | `00_Manuscript/` |
| Full literature package `LIT_00`–`LIT_08` | `05_Literature/` (moved from archive, not copied) |
| Raw reference export | `05_Literature/source/reference_database_raw.txt` |
| 23 substantive unique handoff files (handoff notes, runbook, MATLAB scripts, `.bak` revisions, model autosave) | `99_Archive/historical_reports/original_handoff/` |
| 21 exploratory platform files and result CSVs | `99_Archive/historical_results/platform_exploratory/` |
| `InDeCarb2026_Paper_Draft_v4.docx` and `InDeCarb_Technical_Report.pdf` | `99_Archive/superseded_manuscripts/` |
| Missing publication figures (crank speed, model top level, preserved healthy diagnostic) | `07_Figures_And_Tables/` |

## What was removed

| Path | Reason |
|---|---|
| `/home/singh/Downloads/triplex_agent_handoff_FINAL` | Of 2,418 files, 2,369 hash-matched the canonical folder; 23 substantive unique files were moved into the archive and 26 generated cache files were not preserved. The large outputs are retained as files inside `99_Archive`. |
| `/home/singh/data/uci_hydraulic` | All 23 files byte-identical to `02_Experimental_Study/original_data` |
| `/home/singh/InDeCarb2026_Paper` | Tree byte-identical to `99_Archive/superseded_manuscripts/InDeCarb2026_Paper` |
| `/home/singh/paper_raw_materials` | Both substantive files present in `99_Archive/superseded_manuscripts/InDeCarb2026_Paper/raw_materials/` |
| `/home/singh/paper_template_ieee` | Three files present in `99_Archive/superseded_manuscripts/InDeCarb2026_Paper/latex_writeup/` |
| `/home/singh/Downloads/platform` | Source and results moved to `99_Archive/historical_results/platform_exploratory`; `.venv` and caches removed |
| `/home/singh/InDecarb2026_Extended_Abstract copy copy.pdf` | Byte-identical copy in `99_Archive/historical_reports/context` |
| `/home/singh/paper_run.log` | Byte-identical copy in the archived InDeCarb log |
| `/home/singh/slprj`, `/home/singh/sm_pump_triplex.slxc` | MATLAB build caches, not research evidence |

## Unavailable evidence (not deleted here)

Raw V4 simulation outputs and the partial Configuration B outputs were stored on an unmounted Windows volume:

`/media/singh/Windows/triplex_v4_phase_outputs/simulation_outputs`

The two dangling symlinks that pointed there were removed. The aggregated V4 CSVs, manifests and phase reports are preserved in `03_Triplex_Pump_Simulation/simulation_results/phase_v4/`. Recovering the raw outputs requires mounting that volume.

## Archive duplicates retained

`99_Archive` intentionally preserves historical snapshots, including repeated deterministic simulation runs. It contains 191 groups of byte-identical files (221 redundant copies, about 3.54 GB), such as three identical `raw_signals.csv` files for repeated V3C runs and duplicated 20–60 s `.mat` outputs. They were left in place so every historical run path remains intact. If disk space becomes critical, the redundant copies can be replaced by hardlinks without changing any path or content.

## Final verification

- `08_Research_Provenance/file_manifest.csv` lists the final tree: 2,646 files.
- `08_Research_Provenance/checksums.sha256` covers the same 2,646 files; `sha256sum -c` returned zero mismatches.
- Both files exclude nested `.git` metadata, generated caches and themselves. The pre-dedupe versions are retained as `file_manifest_pre_dedupe_2026-11-25.csv` and `checksums_pre_dedupe_2026-11-25.sha256`.
- `PYTHONPATH=02_Experimental_Study python3 -m pytest 02_Experimental_Study/tests` passed (7 tests).
- MATLAB scripts that still referenced the removed `configurations/` or old `matlab/` folders now add `parameters/` and `scripts/`; MATLAB `checkcode` reported no parse errors.
- No paper-related duplicate trees remain outside this folder. Unrelated home-directory files were not touched.
