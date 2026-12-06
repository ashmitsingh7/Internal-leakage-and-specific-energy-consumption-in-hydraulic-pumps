# Simulation finalisation evidence package manifest

This package contains the read-only Simscape finalisation report and all relevant files that support the numerical statements made in it.

## Included evidence

- `SIMULATION_VALIDATION_REPORT.md` — complete audit findings, equations, limits and recommendations.
- `simulation_claim_evidence.csv` — claim-level data, provenance and verification status.
- `SIMULATION_PACKAGE_MANIFEST.md` — this inventory and caveat record.
- Active Config A/B simulation scripts, metric extraction utilities, configuration and parameter files, and the active `.slx` model.
- Active V3C/V4 reports and result CSVs, with mirrored simulation CSVs from `07_Figures_And_Tables/simulation/`.
- Archived V3C run manifests, repeatability tables, and complete saved run exports for A and B (MAT, raw signal CSV, revolution metrics, three-window CSV, console log).
- Archived V4 reports and summary CSVs, including the test matrix and Config A/B tables.
- Archived leakage-response PNG/SVG and the original archived figure-generation script.

## Critical evidence limitation

The project does not contain the raw V4 simulation outputs for the five Config A leakage levels or Config B failure attempts. The included V4 CSV and report files are the preserved summaries; they do not permit independent recomputation from V4 traces. This absence is called out in the validation report and must remain attached to any reuse of the V4 numerical results.

No file in the source project is altered by this package. The archive is a copy of existing evidence plus the new report/claim table/manifest. No simulation was run to create this package.
