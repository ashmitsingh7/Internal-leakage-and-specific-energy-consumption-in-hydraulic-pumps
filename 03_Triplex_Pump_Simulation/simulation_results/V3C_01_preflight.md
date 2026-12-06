# V3C Preflight

**Status:** Preflight passed. Six independent MATLAB processes will be launched; no Fast Restart state or prior final state will be reused.

## Reconstruction

- Model: `sm_pump_triplex`, release 25.2.2.7
- Project model SHA-256: `180dd352d4c1fbcf70356503a66f45e9238b1d85ed1ef146efdbe9209da26f72`
- Parameter script SHA-256: `8d3a7d280c783255eeb6b11689633a57fb1d14981a127650a3e7410f2870940e`
- Qualifying 30 s runs: preserve and match `VariableStepAuto`, relative tolerance `1e-3`, absolute tolerance `auto`, maximum step `auto`, stop time `30 s`, faults off, `SimscapeLogLimitData=off`, Fast Restart off.
- Motor initial speed: 0 rpm.
- Crank initial speed: 0 rpm.
- Controller integrator initial condition: 0.
- Hydraulic initial conditions: unchanged from the model/default archive configuration.
- Controller and hydraulic parameters: unchanged.
- A reference: direct `TRP_Par.Spec.target_spd`, 958 rpm; 1.0731 not applied.
- B reference: `TRP_Par.Spec.target_spd*1.0731`, 1028.0298 rpm; 1.0731 preserved.
- Controller feedback: filtered crank speed; gearbox motor/crank relationship remains 2:1.

## Signal definitions

- Crank speed: `Pump/Crank_Bearing/Rz/w`, rpm.
- Motor speed: `wMotor_sim`, rpm when available; otherwise 2 times crank rpm.
- Flow: `Sensing_pq_Out/Flow_Rate_Sensor/V`, m3/s.
- Differential pressure: outlet pressure minus inlet pressure, Pa.
- Hydraulic power: time integral of `(p_out-p_in)*Q` divided by window duration, W.
- Electrical input power: model-derived `24 V * current`, W; not measured power.

## Independent-run safeguards

- New MATLAB process per run.
- No existing output directory may be overwritten.
- Explicit motor speed0 = 0 and integrator InitialCondition = 0.
- Fast Restart explicitly off.
- Close model without saving after each run.
- Complete SimulationOutput MAT, raw/revolution/window CSVs, metadata, and console log preserved per run.
