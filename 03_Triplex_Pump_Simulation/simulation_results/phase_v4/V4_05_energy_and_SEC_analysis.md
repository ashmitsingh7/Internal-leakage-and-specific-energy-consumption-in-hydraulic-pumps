# V4 Energy and SEC Analysis

## Method

Window means use the V3C/V4 time-weighted integration method:

- `P_hyd = mean(dp*Q)` in W.
- `P_e = mean(24 V * current)` in W.
- `SEC = P_e / (3.6e6*Q)` kWh/m3, equivalent to electrical energy divided by delivered volume.
- This SEC is model-derived and uses an idealized 24 V supply/current signal.
- The `P_hyd/P_e` value is an energy-ratio diagnostic, not a physical hydraulic efficiency.

## Configuration A

| Level | Flow mean m3/s | Hydraulic power W | Electrical power W | SEC kWh/m3 | SEC change vs healthy |
|---|---:|---:|---:|---:|---:|
| Healthy | 0.000627404311 | 464.516899913 | 620.267686356 | 0.274618099675 | 0 |
| Low | 0.000622176968 | 460.468996157 | 619.960240472 | 0.276788095157 | +0.7902% |
| Moderate | 0.000611179854 | 451.953744052 | 619.242389660 | 0.281442154732 | +2.4847% |
| High | 0.000595117415 | 439.562805497 | 618.007694698 | 0.288462074267 | +5.0413% |
| Upper | 0.000579392526 | 427.497931845 | 616.564114951 | 0.295598928029 | +7.6389% |

SEC increases monotonically while delivered flow decreases. Electrical power is nearly unchanged; hydraulic power decreases approximately with flow and differential pressure. The relationship is model-consistent but direct leakage flow was not available in the Simscape log, so delivered-flow loss cannot be converted into an measured leakage flow.

## Efficiency diagnostic

The hydraulic-to-electrical ratio falls from 74.8897% at healthy to 69.3355% at upper leakage. This ratio is not physical efficiency because the denominator is model-derived ideal electrical input and the numerator is pressure-times-delivered-flow. It is retained only as an internal energy-diagnostic comparison.
