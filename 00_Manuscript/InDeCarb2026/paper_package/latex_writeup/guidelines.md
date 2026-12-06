# InDeCarb 2026 Paper Writing Guidelines

Venue: InDeCarb 2026 (Manipal Institute of Technology and Forbes Marshall).
Format: IEEE-style two-column, A4 paper.
Maximum length: 10 pages total (including references), unless the official template states otherwise.
Language: English.

## Formatting
- Two-column layout, 10-point Times, single-spaced.
- Fully justified paragraphs.
- Number all sections and displayed equations.
- All figures and tables must have captions and labels.
- Use \cite{} for references; bibliography style IEEEtran.

## Content requirements
- Keep two research components methodologically separate:
  1. Experimental leakage-associated energy and flow analysis using the ZeMA/UCI hydraulic platform dataset.
  2. Healthy-operation Simscape triplex reciprocating-pump simulation and diagnostic analysis.
- Do not present the second component as a leakage experiment.
- Use only verified numerical evidence. Label provisional results and unresolved quantities explicitly.
- Do not claim digital-twin status, validation, optimisation, energy closure, or complete torque balance.
- Preserve uncertainty, limitations, and methodological distinctions.

## Evidence policy
- Every important claim must be traceable to evidence.
- Do not invent or interpolate missing results.
- Mark unresolved quantities (1.0731 multiplier, operating point, 24 V, pressure reference) as unresolved.

## Sections
Abstract, Introduction, Background and Motivation, Experimental Platform and Dataset, Simscape Triplex-Pump Model and Methods, Results (experimental and simulation), Discussion, Limitations, Conclusion, References. Appendices optional.

## Figures
All figures reside in figures/ directory. Include figures/ prefix in \includegraphics.
EOF
echo done