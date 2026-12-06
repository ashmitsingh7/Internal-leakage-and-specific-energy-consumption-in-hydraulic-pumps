# Idea and Methodology Summary: InDeCarb 2026

## Title
Quantifying Degradation-Induced Specific Energy Penalties in Industrial Pumping Systems: An Experimental Association Study and a Provisional Physics-Based Triplex-Pump Simulation

## Authors
Ashmit Singh (School of Electronics Engineering, VIT Vellore) and Arushi Mehrotra (School of Mechanical Engineering, VIT Vellore).

## Core contribution
Two independent investigations are reported and kept methodologically separate:

1. Experimental leakage-associated energy and flow analysis using the UCI/ZeMA hydraulic platform dataset (internal-gear pump, 48 matched operating configurations).
2. Healthy-operation Simscape triplex reciprocating-pump simulation and diagnostic analysis (physics-based simulation framework, no leakage sweep run).

The experimental result is an association with emulated leakage in a different pump architecture. It is not a validation of the simulation.

## Research questions
(i) In an experimental hydraulic test rig, how is volume-based electrical energy consumption (SEC_V) associated with emulated pump-leakage labels across operating configurations?
(ii) What does a physics-based simulation of a triplex reciprocating pump currently establish about healthy-operation energy and flow behaviour, and what remains open before a leakage sweep can be interpreted?

## Experimental platform
- UCI Machine Learning Repository dataset 447, CC BY 4.0 [1].
- Hydraulic test rig with primary working circuit and secondary cooling-filtration circuit sharing a tank.
- Primary pump: PGI100 internal-gear pump, nominal flow 7.5 L/min.
- Pump leakage emulated with switchable bypass orifices returning part of pump flow to tank [2].
- Labels: 0 no leakage, 1 weak, 2 severe (emulated fault classes, not measured seal clearances).

## Channels used
- EPS1: electrical motor power, 100 Hz, W (used).
- FS1: primary volume flow, 10 Hz, L/min (used).
- FS2: secondary flow, not used.
- PS1-PS6: pressure, not used in primary SEC.
- Cooler condition: 3, 20, 100 %.
- Valve condition: 73, 80, 90, 100 %.
- Accumulator pressure: 90, 100, 115, 130 bar.
- 2,205 cycles of 60 s; 1,449 stable cycles (489 no leakage, 480 weak, 480 severe).
- 144 stable runs (194 contiguous runs before filtering).
- 48 matched configurations (16 per cooler condition).

## Matching
Contiguous run identifiers assigned before stable-cycle filter, new run whenever cooler, valve, leakage or accumulator changed. Stable cycles summed within each run. Each no-leakage run matched with weak- and severe-leakage runs sharing same cooler, accumulator, valve settings.

## Energy and volume definitions
E_e,i = integral EPS1_i(t) dt [J] over t in [10.00, 59.90] s.
V_FS1,i = (10^-3/60) integral FS1_i(t) dt [m^3].
SEC_V,r = (E_e,r / 3.6e6) / V_r [kWh/m^3].
DeltaSEC_d,0 (%) = 100 (SEC_d/SEC_0 - 1).
Integration window 49.9 s (not 50 s) because FS1 last sample at 59.9 s.
Channels integrated at native sampling rates.

## Power-flow decomposition
For common duration T, SEC_V = P_e/(3.6e6 Q), P_e=E_e/T, Q=V/T.
SEC_V,d/SEC_V,0 = (P_e,d/P_e,0)/(Q_d/Q_0). Exact per configuration. Means of percentage changes are descriptive, not algebraically combinable as ratios of group means.

## Statistical treatment
Consecutive cycles correlated; per-cycle tests overstate precision. Earlier checks concerned superseded pressure-based R_EH analysis, not SEC_V. 16 configurations per cooler are descriptive units, not independent replicates. No causal attribution: leakage labels follow fixed chronological pattern; matching controls three recorded settings only.

## Simscape model
- MathWorks Simscape triplex reciprocating-pump example [3], archive tag 25.2.2.7.
- MATLAB R2026b Update 1 (26.2.0.3433840), Simscape 26.2.
- Archive declared compatible with R2025b; results not verified on R2025b.
- Physics-based simulation framework; no physical triplex pump available; not validated against measurements.

## Instrumentation and definitions (Simscape)
- DC source, series current sensor, inlet/outlet pressure sensors referenced to atmospheric reservoirs at 0.101325 MPa.
- Crank-speed measurement, PI speed controller with pump-side feedback commanding motor-drive torque.
- Logged pressures gauge-relative.
- Delta p = p_out - p_in.
- P_h = Delta p Q.
- P_e = V_dc I (source boundary).
- E_e = integral P_e dt, W_h = integral P_h dt, V = integral Q dt.
- R_EH = E_e/W_h, SEC_V = E_e/(3.6e6 V).
- P_e not motor-winding terminal power; P_h pressure power (no elevation/velocity head).

## Speed reference
- Declared gearbox ratio 2:1.
- TRP_Par.Spec.target_spd = 958 rpm.
- Active controller reference = 958 x 1.0731 = 1028.03 rpm.
- 1.0731 not gearbox ratio; purpose unresolved; not altered.

## Source voltage
- V_dc taken as 24 V. Not confirmed from archive parameter; open check.

## Healthy-run protocol
Healthy runs 3, 6, 9, 12 s analysed with helper-selected windows of complete crank revolutions. Duration and solver sensitivity assessed.

## Provisional healthy results
See experimental_log.md. No converged healthy operating point. No Case A leakage sweep run.

## Out of scope
Bearing friction, inlet restriction, optimisation, digital-twin status, validation, energy closure, complete torque balance, emission factors.

## Figures
- Fig 1 optional experimental platform schematic.
- Fig 2 mean SEC_V by cooler and leakage label.
- Fig 3 matched SEC_V changes by configuration.
- Fig 4 mean electrical power and FS1 flow changes.
- Fig 5 Simscape schematic (only from model).
- Fig 6 Simscape crank speed and electrical power over 12 s.
- Fig 7 solver tolerance comparison (optional).

## References
[1] N. Helwig, E. Pignanelli, A. Schütze, Condition Monitoring of Hydraulic Systems, UCI ML Repository, dataset 447, 2015. DOI 10.24432/C5CW21.
[2] N. J. Helwig, Dissertation, Universität des Saarlandes, 2018. DOI 10.22028/D291-27896.
[3] MathWorks, Simscape Triplex Pump example, archive tag 25.2.2.7.
[4] N. Helwig et al., Proc. IEEE I2MTC, 2015, pp. 210-215. DOI 10.1109/I2MTC.2015.7151267.
EOF
echo done