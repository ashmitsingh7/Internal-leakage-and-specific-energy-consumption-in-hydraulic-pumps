# Literature Review (InDeCarb 2026)

## Scope
This review supports the two methodologically separate components of the paper:
1. Experimental leakage-associated energy and flow analysis using the ZeMA/UCI hydraulic platform dataset.
2. Healthy-operation Simscape triplex reciprocating-pump simulation and diagnostic analysis.

No new citations were invented for this draft. Placeholders in the original draft (leakage and volumetric-efficiency literature; industrial pumping energy share) remain unsourced and are not cited in the submitted manuscript.

## Verified source base
- Helwig, Pignanelli, Schütze (2015), UCI Machine Learning Repository dataset 447, DOI 10.24432/C5CW21.
- Helwig (2018), dissertation, Universität des Saarlandes, DOI 10.22028/D291-27896.
- Helwig et al. (2015), Proc. IEEE I2MTC, pp. 210-215, DOI 10.1109/I2MTC.2015.7151267.
- MathWorks Simscape Triplex Pump example, archive tag 25.2.2.7 (MATLAB Central File Exchange ID 65605).

## Themes

### Hydraulic condition monitoring and energy-relevant measurements
The UCI/ZeMA hydraulic dataset provides multivariate sensor data from a test rig with a primary working circuit and a secondary cooling-filtration circuit sharing a tank. It includes electrical motor power (EPS1), multiple pressures (PS1-PS6), and flow measurements (FS1, FS2) across defined cooler, valve, accumulator and leakage conditions. The dataset is widely used for condition monitoring; in this paper it is used for volume-based energy analysis rather than fault classification.

### Volume-based specific energy consumption
SEC_V normalises electrical energy by delivered volume and therefore combines electrical input and flow delivery. This makes it suitable for comparing leakage-labelled operating conditions, but an increase must be decomposed into electrical-input and flow contributions before attributing it to a mechanism. The paper applies this decomposition per matched configuration.

### Matched comparison and confounding
Operating conditions such as cooler setting, valve position and accumulator pressure affect both energy input and flow. Matching no-leakage runs with weak- and severe-leakage runs that share these settings reduces confounding from the recorded settings. However, the leakage labels follow a fixed chronological order, so causal attribution is not supported. The 16 configurations per cooler condition are descriptive units, not independent specimens.

### Reciprocating-pump simulation and healthy-operation diagnostics
The second component uses a physics-based Simscape model of a triplex reciprocating pump. The paper does not claim validation, digital-twin status, or a converged operating point. The reported healthy-run metrics are provisional and show duration-dependent drift in electrical power, flow and speed above a 0.5% criterion. Solver tolerance changes of 1e-3 to 1e-5 alter compared metrics by at most 0.0028%, so the drift is not explained by solver tolerance.

### Leakage-sweep status
No seal-leakage sweep (Case A) has been run on the triplex model. Equal-service (duty-restoring) comparison, DEP, optimisation and energy-saving claims are therefore unsupported and are excluded.

## Gaps identified
- No independent measured triplex-pump degradation data.
- No causal identification in the experimental component.
- No converged healthy baseline for the simulation component.
- No documented purpose for the 1.0731 speed multiplier.
- No complete energy closure or crank-side torque balance.
- Unsourced REF placeholders remain (industrial pumping energy share; leakage and volumetric-efficiency literature).

## Conclusion
The review supports a bounded paper: an observational association in an experimental rig and a provisional healthy-operation simulation. It does not support validation, digital-twin, optimisation, or triplex leakage-effect claims.
EOF
echo done