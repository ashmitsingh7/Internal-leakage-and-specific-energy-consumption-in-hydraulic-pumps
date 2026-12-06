# CAT 1051 Digital Twin — Phase V4 Final Report

## Scope

Phase V4 attempted the controlled model seal-leakage study for Configuration A at 958 rpm and Configuration B at 1028.0298 rpm. V3C healthy references were not modified or overwritten.

## Leakage audit

`leak_cyl_area_WKSP` is a fixed isothermal-liquid orifice area in m2. It is placed on Plunger 1 for V4, separate from the inlet/outlet check valves. The nominal `1e-9 m2` value is the model's near-no-leak convention. The parameter is a model abstraction, not a CAT 1051 measured area.

## Configuration A

- Healthy, low, moderate, high, and upper cases completed.
- All three late 18-revolution windows pass the 0.5% and 2.0% window criteria.
- Flow falls monotonically from 0.000627404 m3/s healthy to 0.000579393 m3/s upper.
- Hydraulic power falls from 464.5169 W to 427.4979 W.
- SEC rises from 0.2746181 to 0.2955989 kWh/m3.
- High leakage was independently repeated three times with zero window-metric variance.

The model demonstrates a theory-based monotonic degradation relationship. Direct leakage flow remains unavailable, so the degradation is not presented as a measured leakage-flow balance.

## Configuration B

No degraded B case completed. The healthy B run was attempted twice and killed by the runtime with exit 137. The partial MAT and console/failure evidence are preserved. V4 cannot claim B degradation sensitivity, convergence, or repeatability.

## Final decision

- **A within-run 0.5%:** Passed.
- **A within-run 2.0%:** Passed.
- **A representative repeatability:** Established only for high leakage.
- **A degradation sensitivity:** Established within the model, not physically validated.
- **B:** Insufficient data; no degradation claim.
- **Physical CAT 1051 validation:** Not achieved.

No degradation or leakage study is to be inferred as physically measured CAT 1051 performance.
