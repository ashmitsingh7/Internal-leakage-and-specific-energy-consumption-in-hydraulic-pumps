# Digital-twin platform report

Status: **digital twin platform (software, not connected to a physical asset)**

UCI folder: `/home/singh/data/uci_hydraulic`
Sweep file: `not given`

## Measured data: UCI hydraulic test rig (not a triplex pump)

Cycles used: 1449 (stable only).

Leakage class summary of R_EH (= E_e / W_h, dimensionless):

|   pump_leakage | label          |   n_cycles |   R_EH_mean |   R_EH_sd |   E_e_mean_J |   W_h_mean_J |
|---------------:|:---------------|-----------:|------------:|----------:|-------------:|-------------:|
|              0 | no leakage     |        489 |     1.50266 |  0.316605 |       148195 |     100414   |
|              1 | weak leakage   |        480 |     1.85029 |  0.677829 |       151146 |      88900.7 |
|              2 | severe leakage |        480 |     1.95143 |  0.755059 |       152464 |      86009.5 |

Welch comparison, class 2 minus class 0: diff R_EH = 0.4488, t = 12.03 (n = 480, 489). This is a difference in the data, not a validation.

## Simulation sweep: not included (no --sweep given).

## Not claimed

- No digital twin of a physical pump: no asset or live data is connected.
- No validation of the triplex model: the UCI rig is a different system.
- No fitted parameters: parameter fitting is not implemented.
