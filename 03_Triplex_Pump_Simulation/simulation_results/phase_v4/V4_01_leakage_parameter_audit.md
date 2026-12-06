# V4 Leakage Parameter Audit

## Parameter

- Name: `leak_cyl_area_WKSP`
- Units: m^2
- Meaning: fixed orifice area for the seal-leak fault in the Simscape hydraulic plunger model.
- Range used in prior work: factors `0.004` to `0.036` times the 1e-4 m^2 inlet check-valve maximum area, yielding `4e-7` to `3.6e-6 m^2`.
- Nominal/healthy convention: `1e-9 m^2`; this is documented as the model's `No leak` nominal value. It is not a physically verified genuine zero area.

## Mechanism

The parameter script defines `leak_cyl_area_WKSP = TRP_Par.Check_Valve.In.Max_Area*0.03`. The nominal variable is `leak_cyl_area_WKSP_nominal = 1e-9 m^2`. The library model uses an isothermal-liquid fixed-orifice block with runtime constant orifice area. The Pump mask exposes the parameter as `leak_cyl1_area`, `leak_cyl2_area`, or `leak_cyl3_area` and routes it to the selected plunger. V4 enables it on Plunger 1, matching the prior sweep implementation.

The leak orifice is pressure-dependent: flow through an orifice varies with the local pressure difference and fluid properties. It is bidirectional in the general fixed-orifice component unless model orientation/connections restrict it; V4 does not assert a measured leakage sign or claim that it represents a physical seal gap.

## Relationship to the check valves

The seal leak is separate from the inlet and outlet check valves. It is connected across the plunger-side hydraulic chamber path in the library variant. It can divert volume away from the delivered outlet path without modifying the check-valve maximum areas or the 7 bar model pressure source. Leakage flow is not inferred solely from lost delivered flow; direct leakage flow availability must be verified from the degraded Simscape log.

## Physical interpretation limit

`leak_cyl_area_WKSP` is a model abstraction and a run-time area parameter, not a CAT 1051 measured seal area or leakage coefficient. Scaling it by a check-valve area factor is a model sweep convention. It does not prove an experimentally measured degradation relationship.

## Test justification

The prior authorized matrix used factors of `0.004` through `0.036`. V4 retains a controlled subset: healthy nominal `1e-9`, low `4e-7`, moderate `1.2e-6`, high `2.4e-6`, and upper `3.6e-6 m^2`. This subset spans the same 0.4% to 3.6% of the `1e-4 m^2` reference area and avoids extending beyond the documented exploratory range.
