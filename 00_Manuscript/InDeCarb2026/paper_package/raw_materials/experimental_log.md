# Experimental Log: InDeCarb 2026

## Dataset summary (Table 1)
Source: UCI dataset 447, DOI 10.24432/C5CW21, CC BY 4.0.
Cycles: 2,205 (60 s each).
Stable cycles (flag=0): 1,449 (489 no leakage; 480 weak; 480 severe).
Experimental runs: 144 stable runs (194 contiguous runs before filtering).
Matched configurations: 48 (16 per cooler condition).
Electrical motor power EPS1: 100 Hz, W.
Pressure PS1-PS6: 100 Hz, bar (not used).
Primary flow FS1: 10 Hz, L/min.
Secondary flow FS2: not used.
Cooler condition: 3, 20, 100 %.
Valve condition: 73, 80, 90, 100 %.
Accumulator pressure: 90, 100, 115, 130 bar.
Leakage label: 0 no leakage, 1 weak, 2 severe.

## Mean SEC_V by cooler and leakage label (Table 2, kWh/m3), n=16 matched configurations per cell
Cooler 3%: no leakage 5.3016; weak 8.6282; severe 9.6781.
Cooler 20%: no leakage 5.0814; weak 5.2629; severe 5.3715.
Cooler 100%: no leakage 5.2296; weak 5.4053; severe 5.5189.

## Mean matched SEC_V change relative to no leakage (Table 3, %), positive pairs
Cooler 3%: weak +62.42; severe +82.29; 16/16 both.
Cooler 20%: weak +3.57; severe +5.71; 16/16 both.
Cooler 100%: weak +3.36; severe +5.53; 16/16 both.
All 48 weak and all 48 severe contrasts positive. Severe exceeds weak in 47 of 48; exception cooler 3%, accumulator 90 bar, valve 90%.

## Mean matched changes in electrical power and FS1 flow (Table 4, %)
Cooler 3% weak: electrical power +6.77, flow -30.59.
Cooler 3% severe: electrical power +8.69, flow -36.31.
Cooler 20% weak: electrical power +0.34, flow -3.12.
Cooler 20% severe: electrical power +0.82, flow -4.62.
Cooler 100% weak: electrical power +0.45, flow -2.82.
Cooler 100% severe: electrical power +0.98, flow -4.31.

## Reconciliation note
An earlier report gave matched ratio changes +3.80% (weak) and +6.13% (severe) at 20% cooler, and +3.60% and +5.97% at 100%. These do not match Table 3. Group-mean ratios from Table 2 reproduce Table 3 (e.g. 5.2629/5.0814 = 1.0357 at 20% weak). Earlier values not reproduced by either group-mean or mean-of-ratios aggregation from the 48-row table. Excluded until traced to source.

## Dependence on cooler condition
Matched SEC_V increase small and tightly grouped at 20% and 100% cooler; large and variable at 3%. At 3%, weak-leakage increase at accumulator 130 bar about 3.9-4.1%, much smaller than at lower accumulator settings. Single pooled figure would understate variation.

## Simscape healthy-run results (provisional)

### Table 5: Healthy-run performance, helper-selected windows (provisional)
Run 3 s: window 0.9423-2.9439 s, 32 revs, P_e 635.739 W, P_h 474.636 W, Q 6.40199e-4 m3/s, crank speed 959.258 rpm, R_EH 1.339422, SEC_V 0.275842 kWh/m3.
Run 6 s: window 3.9503-5.9940 s, 33 revs, P_e 642.939 W, P_h 479.400 W, Q 6.46209e-4 m3/s, crank speed 968.824 rpm, R_EH 1.341131, SEC_V 0.276372 kWh/m3.
Run 9 s: window 6.9779-8.9432 s, 32 revs, P_e 649.022 W, P_h 483.412 W, Q 6.51264e-4 m3/s, crank speed 976.966 rpm, R_EH 1.342584, SEC_V 0.276822 kWh/m3.
Run 12 s: window 10.0366-11.9875 s, 32 revs, P_e 654.316 W, P_h 486.895 W, Q 6.55646e-4 m3/s, crank speed 984.132 rpm, R_EH 1.343854, SEC_V 0.277214 kWh/m3.

Pressure and energy quantities for these windows: differential pressure 741,103-742,314 Pa; electrical energy 1,272.46-1,313.98 J; hydraulic energy 949.91-979.76 J; delivered volume 1.279e-3 to 1.321e-3 m3. Energies not comparable across windows of different duration without normalisation.

### Table 6: Duration sensitivity (%, change from first to last window)
3 s to 12 s, matched windows from one trajectory: P_e +2.845; P_h +2.514; Q +2.348; crank speed +2.529; R_EH +0.323; SEC_V +0.486.
3 s to 6 s, independent helper windows: P_e +1.133; P_h +1.004; Q +0.939; crank speed +0.997; R_EH +0.128; SEC_V +0.192.
20 s, first to last 18 revolutions: P_e +1.833; P_h +1.607; Q +1.499; crank speed +1.674; R_EH +0.222; SEC_V +0.329.
30 s, first to last helper windows: P_e +1.902; P_h +1.660; Q +1.547; crank speed +1.768; R_EH +0.239; SEC_V +0.350.

Adjacent final 30 s windows agree within 0.102% for absolute metrics. Local agreement does not establish global convergence. Electrical power, flow and speed exceed 0.5% criterion in every comparison.

### Table 7: Solver sensitivity, RelTol 1e-3 vs 1e-5, 10 s run (%)
Maximum change 0.0028%. Feedback speed +0.0001; P_e -0.0010; P_h -0.0021; Q -0.0028; R_EH +0.0014; SEC_V +0.0021.
Solver tolerance negligible. Duration drift is property of simulated trajectory, not solver tolerance.

### Controller response and operating-point drift
Nominal parameter reference 958 rpm; active controller reference 1028.03 rpm.
Corrected startup trace: crank-speed peak 1041.048 rpm at about 0.177 s; trough 922.593 rpm at about 0.226 s. Earlier logger reported 1041.061 rpm; corrected value used.
Crank speed 952.797 rpm at 0.30 s; 988.169 rpm at 12 s.

### Table 8: Early and late 30 s windows
Crank speed early 982.677, late 1010.475, change +2.829.
P_e early 653.252, late 673.316, change +3.071.
P_h early 486.194, late 499.244, change +2.684.
Q early 6.54765e-4, late 6.71144e-4, change +2.501.
PI proportional contribution early 1.8142, late 0.7022, change -61.29.
PI integral contribution early 1.3599, late 2.4793, change +82.32.

Integral contribution increases while proportional decreases. Trends accompany continued drift. Cause not established: total crank-side resisting torque not logged. Feedback remains below 1028.03 rpm reference in reported later windows.

### Torque diagnostic
30 s replay reproduced original complete-revolution means across all 493 revolutions (maximum difference 0%).
Derived load equivalent from logged plunger converter force and velocity plus plunger friction power divided by crank angular speed changes -0.013% early to late (5.75728 to 5.75655 N m).
Gearbox output torque magnitude rose from 6.348 to 6.363 N m.
Difference 0.59-0.61 N m. Partial load estimate, not complete torque balance; crank and reciprocating inertia and other mechanical torques excluded.

## Additional verified context
- 20 s and 30 s runs: first-to-last 18-rev changes ~1.5-1.9% for speed, electrical power, hydraulic power, flow; R_EH and SEC_V within 0.5% for that pair but do not establish convergence.
- 10 s RelTol=1e-5 sensitivity: compared values differ at most 0.0028% from RelTol=1e-3.
- 60 s attempt exited 137, MAT unreadable, no measurements.
- Controller does not hold 1028.0298 rpm reference; feedback 969.851/985.081 rpm in early/late windows.
- Motor speed wMotor_sim ~2x crank speed; not PI reference.
- No digital-twin, validation, optimisation, or convergence claim established.
- No Case A seal-leakage simulation run.

## Provisional status
All Simscape healthy-run numbers are provisional. No converged healthy operating point. No Case A. Do not state operating point in paper. 1.0731 unresolved. 24 V and gauge pressure unconfirmed (though later baseline report says pressure and 24 V verified? Note: baseline_validation_report says pressure reference and source voltage verified; but original draft says unconfirmed. Use cautious wording: 24 V and gauge referencing were verified in later baseline validation report; keep limitation note).
EOF
echo done