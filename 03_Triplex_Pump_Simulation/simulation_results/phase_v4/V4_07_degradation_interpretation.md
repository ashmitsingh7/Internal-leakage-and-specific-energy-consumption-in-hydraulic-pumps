# V4 Degradation Interpretation

## Model relationship

For Configuration A, increasing the fixed-orifice area produces a monotonic reduction in delivered flow and hydraulic power and a monotonic increase in SEC. At upper leakage:

- Delivered flow decreases 7.6524%.
- Hydraulic power decreases 7.9693%.
- Differential pressure decreases 0.3681%.
- Electrical power decreases 0.5970%.
- SEC increases 7.6389%.

The response is nonlinear but smooth over the selected range. It is not linear with area: low leakage reduces flow 0.8334%, moderate 2.5864%, high 5.1347%, and upper 7.6490%. This is consistent with the model's pressure-dependent orifice and controller dynamics, but it does not establish a physical seal-flow law.

## Direct leakage

Direct leak flow could not be located as a usable series in the preserved healthy/degraded Simscape outputs. Therefore delivered-flow loss is not attributed to a measured or directly integrated leakage flow. A complete chamber/orifice flow balance is required before a leakage-flow penalty can be calculated.

## Convergence

All completed A cases pass both the 0.5% strict and 2.0% provisional late-window criteria. Startup drift and whole-run time trends are not erased by these late-window results.

## Physical limits

The `1e-9 m2` nominal condition is the model's "No leak" convention, not a verified zero physical leakage area. The parameter is a model abstraction, not a CAT seal measurement. No physical degradation penalty or physical CAT 1051 validation is claimed.
