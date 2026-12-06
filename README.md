# Internal Leakage and Specific Energy Consumption in Hydraulic Pumps

Research materials for studying how internal leakage relates to energy-use indicators in hydraulic pumps. This repository brings together an observational analysis of the UCI/ZeMA hydraulic test-bench dataset and a separate, CAT 1051-like triplex-pump Simscape leakage-sensitivity study.

The two studies are complementary but independent evidence streams: the experimental analysis does not validate the simulation, and neither supports a causal claim about leakage from the observational data.

## Research questions and scope

- How do energy-hydraulic and volumetric specific-energy indicators vary across the UCI/ZeMA leakage classes under matched operating conditions?
- How does a modeled seal-orifice leakage parameter affect delivered flow, hydraulic power, and model-derived specific energy in the triplex-pump simulation?
- What can be reproduced from the preserved code, datasets, model resources, and execution records?

The experimental study is observational. The simulation is a model sensitivity analysis, not a physically validated CAT 1051 digital twin. Results from one study must not be used as validation of the other.

## Main findings

### UCI/ZeMA experimental analysis

The corrected analysis contains 2,205 cycles, of which 1,449 are stable, and 48 matched operating-condition strata. The reported severe-minus-no-leakage matched contrasts are:

| Indicator | Estimate | 95% bootstrap interval |
|---|---:|---:|
| `R_EH` | 0.448033 | 0.281447 to 0.629047 |
| `SEC_V` | 1.681647 kWh/m³ | 1.035181 to 2.377836 |

`SEC_V` uses native-rate trapezoidal integration of EPS1 and FS1 over the common interval from 10.0 to 59.9 s. Inference uses 10,000 matched-stratum bootstrap replicates with seed `20261123`. These are observational associations, not causal effects.

### Triplex-pump simulation

The completed Configuration A sweep covers leakage areas from `1e-9` to `3.6e-6 m²`. Across the modeled range, flow changes from `0.000627404311` to `0.000579392526 m³/s`, hydraulic power from `464.516900` to `427.497932 W`, and model-derived specific energy from `0.274618100` to `0.295598928 kWh/m³` (about a 7.64% increase).

Configuration B degradation is incomplete and is not reported as a completed result. Numerical repeatability does not establish physical accuracy.

## Repository contents

| Path | Contents |
|---|---|
| `00_Manuscript/` | Current manuscript (DOCX), the IndeCarb 2026 paper and companion materials |
| `01_Research_Document/` | Consolidated research record, methods, assumptions, and evidence boundaries |
| `02_Experimental_Study/` | UCI/ZeMA source data, Python pipeline, tests, processed outputs, and figures |
| `03_Triplex_Pump_Simulation/` | Simscape model, MATLAB scripts and parameters, figures, and simulation results |
| `04_Engineering_References/` | CAT 1051 engineering materials and the upstream MathWorks model as a submodule |
| `05_Literature/` | Literature review, reference database, gap and novelty assessments, and BibTeX |
| `06_Reproducibility/` | Environment notes, reproduction instructions, tests, and execution records |
| `07_Figures_And_Tables/` | Curated figures and tables |
| `08_Research_Provenance/` | File manifests, checksums, contribution record, and research history |

### Historical archive and generated files

The 29-file IndeCarb 2026 paper package and three associated standalone documents from the historical archive are preserved under [`00_Manuscript/InDeCarb2026/`](00_Manuscript/InDeCarb2026/). The paper is a prior version; its results are labelled historical in [`RESULTS_AND_OBSERVATIONS.md`](RESULTS_AND_OBSERVATIONS.md).

The rest of the 16 GiB `99_Archive/` collection (historical run logs, large simulation outputs, redundant snapshots, and superseded materials) is excluded from Git and is not required for the documented current analysis. Generated Python bytecode and MATLAB `slprj` build artifacts are also omitted. The provenance manifest and checksum files retain historical records for archive paths not present in this repository; those entries cannot be verified from this checkout.

## Reproduce the experimental analysis

Requirements: Python 3, NumPy, and pytest for tests. From the repository root:

```bash
python3 -m pip install numpy pytest
PYTHONPATH=02_Experimental_Study python3 -m pytest 02_Experimental_Study/tests -q
```

Run the analysis into a new output directory to avoid overwriting preserved results:

```bash
PYTHONPATH=02_Experimental_Study python3 -m analysis_pipeline.run_uci_analysis \
  --data-dir 02_Experimental_Study/original_data \
  --output-dir /tmp/pump-analysis-rerun
```

The output execution manifest records input hashes, method settings, units, and software versions. Expected checks include 2,205 total cycles, 1,449 stable cycles, 48 complete matched strata, a bootstrap seed of `20261123`, and 10,000 resamples. See [`06_Reproducibility/experimental_reproduction.md`](06_Reproducibility/experimental_reproduction.md) for the canonical integration method and interpretation.

## Reproduce the simulation

The simulation requires a compatible MATLAB installation with Simulink, Simscape, and Simscape Multibody. Clone with `git clone --recurse-submodules` to retrieve the upstream MathWorks model reference. Follow [`06_Reproducibility/simulation_reproduction.md`](06_Reproducibility/simulation_reproduction.md), and write new runs to a fresh output directory rather than replacing preserved results. The model was loaded and baseline runs were completed with MATLAB R2026b; this does not establish physical validation.

## Data, references, and reuse

The experimental source data and engineering reference materials are included in the project tree. Check the source dataset and originating manufacturer/reference sources for their applicable terms before redistribution or reuse. No repository-wide open-source license is specified; publication on GitHub does not by itself grant permission to reuse copyrighted material.

## Further reading

- [Current manuscript](00_Manuscript/Leakage_Energy_Indicators_Research_Paper_v6.docx)
- [IndeCarb 2026 paper and materials](00_Manuscript/InDeCarb2026/)
- [Consolidated results and observations](RESULTS_AND_OBSERVATIONS.md)
- [Consolidated research record](01_Research_Document/Quantifying_Degradation_Induced_Specific_Energy_Penalties.md)
- [Experimental study guide](02_Experimental_Study/README.md)
- [Simulation study guide](03_Triplex_Pump_Simulation/README.md)
- [Literature review](05_Literature/LIT_02_literature_review.md)
- [Experimental reproduction instructions](06_Reproducibility/experimental_reproduction.md)
- [Simulation reproduction instructions](06_Reproducibility/simulation_reproduction.md)
