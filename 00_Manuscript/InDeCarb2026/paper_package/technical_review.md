# Technical Review (InDeCarb 2026)

## Methodological separation
The manuscript keeps the two components separate:
- Experimental UCI/ZeMA analysis is observational and leakage-associated.
- Simscape triplex simulation is a healthy-operation model study.
No leakage effect on the triplex pump is claimed.

## Numerical consistency
- Tables in the manuscript match the verified draft tables.
- The earlier 3.80/6.13/3.60/5.97 values are explicitly excluded and flagged.
- SEC_V decomposition is presented as means of percentage changes, not ratios of group means.

## Uncertainty and limitations
- Provisional healthy-run results are labelled provisional.
- Unresolved quantities (1.0731, operating point) are stated as unresolved.
- 24 V and gauge pressure are reported with their verification status.
- No energy closure, torque balance, validation, digital twin, optimisation, or energy-saving claims.

## PDF
- final_paper.pdf compiled successfully with tectonic.
- Page count: 5 (under 10-page target).

## Remaining scientific blockers
- Case A seal-leakage sweep not run.
- Converged healthy operating point not established.
- Complete energy closure and torque balance not available.
- Earlier ratio values not traced.
EOF
echo done