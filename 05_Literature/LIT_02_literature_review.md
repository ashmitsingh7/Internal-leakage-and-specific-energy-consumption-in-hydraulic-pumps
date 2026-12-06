# Literature Review — Degradation-Induced Specific-Energy Penalties in Pumping Systems

**Deliverable:** LIT_02
**Project:** *Quantifying Degradation-Induced Specific Energy Penalties in Industrial Pumping Systems: An Experimental Association Study and a Provisional Physics-Based Triplex-Pump Simulation*
**Prepared:** 23 November 2026
**Evidence boundary:** This review is independent of the experimental pipeline correction and of the Simscape model. It does not report or endorse any numerical result from the project. It assesses what the published literature establishes, what remains unresolved, and how the proposed paper can be positioned without overclaiming.

Citation numbers in this document correspond to `ref_id` in `LIT_01_reference_database.csv`.

---

## 1. Review scope and method

The review covers four areas:

- **A.** Energy efficiency and degradation in industrial pumping systems.
- **B.** Reciprocating and triplex positive-displacement pumps.
- **C.** Physics-based simulation and digital twins.
- **D.** Data-driven degradation analysis, including the UCI/ZeMA hydraulic-system dataset.

Sources were identified through targeted searches of Crossref, publisher pages (Elsevier, Springer, IEEE, ASME, MDPI, De Gruyter, PLOS), the UCI Machine Learning Repository, Zenodo, and official manufacturer/standards documentation. Priority was given to peer-reviewed journal and conference papers and to authoritative standards and manufacturer documents. Every Crossref-registered DOI was resolved through the Crossref API and its title, authors, year, venue, volume, issue and pages were checked against the returned metadata; the two dataset DOIs were checked through DataCite. Non-DOI sources (standards, technical reports, manufacturer data sheets, software documentation) were checked against the publisher's own page. The verification record is in `LIT_08_citation_verification_report.md`.

This is a **targeted, argument-driven review**, not a PRISMA-style systematic review. It is sufficient to establish the state of the art and the defensible contribution boundary for a conference paper. It is not a claim of exhaustive coverage, and the absence of a paper from this review is not evidence that no such paper exists.

A note on terminology used throughout: **specific energy consumption (SEC)** is electrical energy divided by useful delivered volume (kWh/m³); **hydraulic work** is the time integral of pressure difference times useful flow; **R_EH** is the dimensionless ratio of electrical energy to hydraulic work. **Association** means a statistical relationship in observational data. **Sensitivity** means a controlled change in a model output when a model parameter is varied. **Validation** means quantitative comparison of a model against independent experimental data with stated uncertainty. These four terms are not interchangeable, and a central finding of this review is that the literature often blurs them.

---

## 2. Area A — Energy efficiency and degradation in industrial pumping systems

### 2.1 Pumping systems as an energy problem

The industrial importance of pumping is not in dispute. Kaya et al. [1] measured flow, pressure, temperature and electrical input for pumps in a large industrial facility and calculated pump and motor efficiencies; they found that efficiencies were frequently below reference values and that maintenance of pumps whose efficiency had begun to decline was one of the main saving opportunities. Cardoso et al. [2] surveyed 65 pump groups in 24 water-supply stations and reported that measured efficiencies averaged about ten percentage points below supplier reference values, with oversizing, valve problems and off-design operation as the dominant causes. Johnson et al. [3] analysed ten 2,610 kW centrifugal pumps in a wastewater plant and showed that maintenance of a single pump raised its true weighted efficiency from 78.8% to 84.9%, and that system-level interventions produced about 4.3% energy savings. The U.S. DOE sourcebook [9] and tip sheet [10] codify the same logic: measure electrical input, credit only the required head and flow, and treat the difference as an efficiency gap. ISO/ASME 14414:2019 [11] standardises pump-system energy assessment as a distinct activity with defined boundaries and indicators.

Two consequences follow for the present paper. First, **the general claim that pump degradation wastes energy is already established** and cannot be presented as a new finding. Second, **specific energy is an established industrial metric**, not a contribution of this paper. The paper must therefore use SEC as an accepted measurement lens and locate its novelty elsewhere.

### 2.2 What degradation does to performance

The evidence that wear and clearance changes reduce hydraulic performance is strong, but it is concentrated in centrifugal machines. Li [7] showed experimentally that oil viscosity and wear-ring clearance materially change the head–flow–power characteristic of an industrial centrifugal pump. Duran-Sarmiento et al. [6] compared two nominally identical peripheral pumps, one with a new impeller and one with a deliberately machined impeller, and found reductions of 55% in peak head and 63% in the power communicated to the fluid, far larger than the 5.2% reduction in impeller diameter. The DOE sourcebook [9] states that pump efficiency can degrade by 10–25% before replacement; this is an aggregate industry figure, not a controlled measurement, and should be cited as such.

For positive-displacement machines, the degradation literature is more component-oriented. Leakage through clearance gaps is treated as a flow loss that reduces volumetric efficiency [16,17,18]. Pathak et al. [18] simulated increasing eccentricity and clearance in an axial-piston pump and found that outlet pressure and discharge remain largely unaffected up to a critical severity, after which they decline monotonically and saturate. That threshold behaviour is important: it implies that a degradation–energy relationship need not be linear, and that a small leak may produce little measurable energy penalty until a critical clearance is reached.

### 2.3 The attribution problem

A recurrent theme is that an observed efficiency gap is **not** uniquely attributable to degradation. Cardoso et al. [2] explicitly list oversizing, valve problems and off-design operation alongside wear. Zhu and Wang [8] treat the energy-efficiency gap as a diagnostic quantity that must be decomposed before interventions are chosen. Lavrič et al. [5] show that replacing an oversized variable-speed drive package can yield around 30% savings without any degradation being present. The implication is methodological: a credible degradation-energy study must either control the operating point and condition variables, or state clearly that it is reporting an association rather than a causal effect. This is precisely the distinction the present paper needs to make between its experimental association stream and its simulation sensitivity stream.

### 2.4 Energy-based condition monitoring

Energy can also be used as a condition indicator. Bedotti et al. [20] applied a thermodynamic-efficiency method to an axial-piston pump and showed that an energy-efficiency-based quantity can serve as a condition-monitoring signal. The broader hydraulic-pump diagnosis literature, however, is dominated by vibration, pressure and machine-learning classification; Yang et al. [39] review this literature and note the dominance of signal-processing and data-driven diagnosis rather than energy-performance integration. This creates a genuine, if modest, opening: **condition indicators are usually mapped to fault classes, not to energy performance**. The present paper's use of R_EH and SEC as energy-side quantities, alongside a labelled leakage condition, is a different application of the same data. It is not a new diagnostic method, and it should not be described as one.

### 2.5 What Area A establishes and what it leaves open

**Established:** pumping is energy-intensive; efficiency gaps are common; wear and clearance loss reduce hydraulic performance; SEC and system-efficiency assessment are standard; energy can be a condition indicator.

**Open:** a duty-referenced, uncertainty-quantified specific-energy penalty attributable to a defined degradation mechanism, particularly for positive-displacement pumps; separation of the degradation share from design/operation/control causes; and evidence on whether energy indicators respond monotonically to leakage severity.

---

## 3. Area B — Reciprocating and triplex positive-displacement pumps

### 3.1 Working principle and reference geometry

A triplex pump has three plungers driven by a common crankshaft with crankpins 120° out of phase. At least one chamber is discharging at almost all crank angles, which smooths the output relative to simplex or duplex machines. The CAT 1051 data sheet [12] gives bore 24 mm, stroke 30 mm, rated speed 958 rpm, rated flow 38 lpm and a pressure range of 6.9–152 bar. These values are the reference against which the project's CAT 1051-like model should be described. The MathWorks Simscape example [13] implements exactly this architecture and exposes fault primitives for seal leakage, blocked inlet, bearing wear and broken motor windings. The existence of that example is decisive for the paper's framing: **the simulation framework is not novel**. It is a vendor-supplied, documented model. The paper's contribution can only be what it does with the model.

### 3.2 Flow pulsation, valve dynamics and multi-cylinder interaction

Triplex pumps are smoother than simplex pumps but are not pulsation-free. Aakre et al. [14] measured volumetric and mechanical efficiency and discharge pressure pulsations of a triplex reciprocating pump over 100–1000 rpm and 60–160 bar inlet pressure. Volumetric efficiency rose with speed before plateauing; mechanical efficiency rose approximately linearly with speed; pressure pulsations increased with speed and were only partly attenuated by a buffer volume. Wang et al. [15] modelled and measured the discharge valve of a reciprocating plunger pump and showed that valve spring stiffness changes volumetric efficiency. Wang et al. [19] used a three-dimensional CFD model of a five-cylinder high-pressure plunger pump to show that adjacent cylinders significantly affect valve motion and that valve opening lag is a primary driver of pulsation, with fluid compressibility accounting for about 66% of the lag.

These studies matter for two reasons. First, they show that **instantaneous flow and pressure are shaped by valve dynamics and compressibility, not only by leakage**. A leakage-only model therefore cannot reproduce all of the physics. Second, they justify the use of complete-revolution windows for time-averaged metrics: a short or non-revolution-aligned window can mix pulsation phase into the comparison. The project's decision to use 18 complete revolutions is consistent with this literature, although the convergence of the healthy baseline remains a separate question.

### 3.3 Leakage physics in plunger pumps

The physical description of plunger-pair leakage is well developed. Bergada et al. [17] modelled axial-piston leakage using Couette–Poiseuille and Reynolds equations and showed good agreement with measurements when groove and clearance effects were included; leakage is distributed across several gaps and contributes to output flow ripple. Zhao et al. [16] extended the analysis to eccentric and inclined plunger pairs, including deformation, and quantified how posture, material and clearance change leakage and sealing performance. These are component-level models. They establish that leakage is pressure-driven, clearance-dependent, distributed and dynamic.

A Simscape seal-leak primitive is normally a fixed isothermal orifice area. That is a **strong abstraction** of the component-level physics: it collapses a distributed, deforming, possibly cavitating gap into a single area. The present paper must say so explicitly. The abstraction is defensible for a controlled sensitivity study, but it is not a physical seal area and it cannot be used to infer a real leak rate.

### 3.4 Leakage-to-energy chain

The chain from leakage to energy is conceptually simple but rarely quantified end-to-end:

1. Leakage reduces the flow delivered to the load at a given speed and pressure.
2. If the load requires a fixed flow, the pump must run faster or displace more, which changes electrical input.
3. Hydraulic power delivered to the load may fall, stay roughly constant, or rise depending on the control strategy.
4. SEC—electrical energy per useful delivered volume—can therefore rise even when electrical power is almost unchanged.

Aakre et al. [14] quantify efficiency and pulsation but not a leakage-severity energy penalty. Pathak et al. [18] quantify leakage-severity performance decline but report pressure and discharge, not SEC. Bergada et al. [17] quantify leakage and flow ripple but not system energy. Zhao et al. [16] quantify component leakage but not system energy. **The end-to-end leakage-to-SEC chain is therefore under-reported.** This is the most credible simulation-side gap identified in this review, and it is narrower and more defensible than a claim that leakage effects on pumps are unknown.

### 3.5 What Area B establishes and what it leaves open

**Established:** triplex kinematics and reference geometry; valve/pulsation/compressibility effects; distributed clearance leakage physics; efficiency characterisation of triplex pumps; existence of a documented Simscape triplex model with fault primitives.

**Open:** a controlled, reproducible leakage-severity curve that reports delivered flow, hydraulic power and SEC together; an explicit equal-service (duty-restoring) versus unchanged-command comparison; uncertainty and repeatability of such a curve; and any physical calibration of an orifice abstraction against measured seal leakage.

---

## 4. Area C — Physics-based simulation and digital twins

### 4.1 The terminology problem

The digital-twin literature is unusually clear about definitions, and unusually often ignored in applied papers. Grieves and Vickers [21] describe the digital twin as a physical/virtual pairing supported by bidirectional data and information flow. Kritzinger et al. [22] formalise the distinction: a **digital model** has no automated data exchange; a **digital shadow** has one-way physical-to-virtual flow; a **digital twin** requires bidirectional automatic flow. Jones et al. [23] review definitions and find that physical connection, fidelity and purpose are recurring distinguishing characteristics. Peng et al. [24] review pump-specific digital-twin architectures and emphasise data perception and reduced-order modelling as central elements.

By these definitions, an unconnected Simscape model parameterised from a data sheet is a **digital model**, not a digital shadow and not a digital twin. The project's own file already states this: the twin report describes a "digital twin platform (software, not connected to a physical asset)." The paper must use that language consistently. Calling the model a digital twin would be a terminology error that a competent reviewer will catch immediately, and it would undermine the paper's otherwise strong evidence discipline.

### 4.2 Applied pump digital twins

Two applied papers are particularly relevant. Zhou et al. [25] build a digital-twin platform for a water-supply pump station, use it to predict pump-unit availability, and reschedule pumps with an improved genetic algorithm; they report an average energy saving of 9.78%. Aguilera et al. [26] develop a digital-twin framework for a large heat pump subject to fouling, combining a physics-based model with measured data for real-time monitoring and optimisation. Both papers combine a physics-based model with measured data and use it for energy-related decisions. They therefore occupy the space that a naive "digital twin for pump energy" paper would claim. The present paper must distinguish itself: it does **not** optimise scheduling, does **not** detect fouling in a connected asset, and does **not** claim a validated twin. Its object is narrower—a controlled leakage-severity sensitivity and a separate observational association.

### 4.3 Calibration and validation

Oberkampf and Trucano [27] distinguish verification (solving the equations correctly) from validation (comparison with experimental data and quantified uncertainty). ASME V&V 20-2009 [29] and the interpretive discussion by Eça et al. [28] reinforce that validation is a data-comparison activity, not a plausibility argument. The project has no physical leakage-flow measurement and no hardware data for the CAT-like model. It therefore cannot calibrate the leak primitive and cannot validate the model. Solver and window sensitivity can establish numerical repeatability, but repeatability is not validation. This distinction should be stated once, clearly, in the methods and again in the limitations.

### 4.4 Reporting a sensitivity study honestly

The literature offers good models for honest reporting: state the model provenance, the parameter source, the solver settings, the window definition, the sensitivity range, the repeatability evidence, and the absence of physical validation. What is less common is a paper that deliberately pairs an unvalidated sensitivity study with an independent observational dataset and explains why the pairing is useful without being a validation. That is the methodological space the present paper can occupy. It is a **framing contribution**, not a physical discovery, and it should be presented as such.

### 4.5 What Area C establishes and what it leaves open

**Established:** precise digital-twin definitions; pump-specific twin architectures; applied twins for scheduling and fouling; validation standards; the distinction between verification, repeatability and validation.

**Open:** reporting conventions for provisional, unvalidated physics-based sensitivity studies; a defensible way to combine such a study with an independent observational dataset without implying mutual validation; and validated degradation-aware triplex benchmarks.

---

## 5. Area D — Data-driven degradation analysis and the UCI/ZeMA dataset

### 5.1 Dataset provenance

The UCI/ZeMA hydraulic-system dataset was introduced by Helwig et al. [30] and is distributed through UCI [33] and Zenodo [34]. It contains 2,205 cycles of 60 s from a hydraulic test rig with a primary working circuit and a secondary cooling–filtration circuit. Seventeen channels are recorded at 1, 10 and 100 Hz: six pressures (PS1–PS6), motor power (EPS1), two flows (FS1, FS2), four temperatures (TS1–TS4), vibration (VS1), cooling efficiency (CE), cooling power (CP) and an efficiency factor (SE). The profile supplies four component-condition variables—cooler, valve, internal pump leakage and accumulator—plus a stable flag. Internal pump leakage is labelled 0 (none), 1 (weak) and 2 (severe). The dataset is licensed CC BY 4.0 [33].

Three facts about the dataset are decisive for the present paper. First, it is a **hydraulic test rig** whose pump is not documented as a triplex plunger machine and is certainly not the CAT 1051. Second, the leakage variable is a **condition label**, not a measured leakage flow or clearance. Third, the dataset contains **no direct measurement of useful hydraulic duty**; any SEC or R_EH must be constructed from selected pressure and flow channels, and the choice of channels and time window materially affects the result. These facts do not make the dataset unusable. They define the limits of what it can support.

### 5.2 Established use: classification, not energy

The dataset's established use is condition classification and anomaly detection. Helwig et al. [30] applied multivariate statistics; Helwig et al. [31] addressed sensor-fault detection and compensation; Schneider et al. [32] developed automatic feature extraction for cyclical time series. Kim and Heo [35] extracted 2,335 features and compared machine-learning and deep-learning classifiers. König and Helmi [36] used one-dimensional CNNs and showed that cooler and valve conditions are highly classifiable while pump and accumulator conditions are harder. Mallak and Fathi [37] combined an LSTM autoencoder detector with diagnostic classifiers. Gareev et al. [38] used a gated convolutional autoencoder and partially simulated data. Yang et al. [39] review hydraulic-pump fault diagnosis more broadly and confirm the dominance of vibration/pressure signal processing and machine learning.

This body of work establishes that **pump leakage class is learnable from sensor data**. It does not establish an energy penalty, and it does not quantify how much of an energy change is associated with leakage after controlling for operating conditions. An energy-ratio association analysis is therefore a different use of the dataset, but it is an incremental application, not a new physical law.

### 5.3 Statistical association methods

The natural first comparison is a two-group mean difference. Welch's unequal-variance t-test [40] is standard and appropriate when group variances differ. However, the dataset has a crossed condition structure: 48 combinations of cooler, valve and accumulator conditions, with pump leakage classes distributed across them. A pooled comparison can therefore be confounded by those conditions. The defensible approach is stratified or matched comparison within condition strata, with an effect size and confidence interval, plus a block or cluster treatment of temporal dependence. The project's historical analysis reports a pooled Welch difference in R_EH of 0.4488 (t = 12.03) and a stratified difference of 0.4457, with a block-Welch difference of 0.4479 (t = 3.84) using 36 versus 37 blocks. Those numbers are **provisional historical outputs**, not independently reproduced results, and the pipeline that generated them is under correction. The literature supports the method; it does not certify the numbers.

### 5.4 Limitations for energy claims

The dataset cannot support:

- a causal claim that leakage caused an energy change;
- transfer of its leakage classes or SEC values to a triplex pump or to CAT 1051;
- a claim of measured leakage flow;
- an unqualified claim of general pump-efficiency degradation;
- a claim that the rig's energy behaviour is representative of industrial pumping systems.

It can support a **bounded association**: within stable cycles and within matched condition strata, a higher labelled pump-leakage class is associated with a higher electrical-energy-to-hydraulic-work ratio, with a stated effect size and uncertainty. That is a legitimate but modest claim, and it must be phrased as association.

### 5.5 What Area D establishes and what it leaves open

**Established:** dataset provenance and labels; strong classification/anomaly-detection baselines; statistical tools for association; the dataset's limitations.

**Open:** energy-ratio association analyses with proper stratification and dependence handling; a transparent link from condition indicators to energy performance; and any cross-system transfer. The last is not merely open—it is unsupported by the literature and should not be attempted.

---

## 6. Synthesis — where the actual gap is

The literature supports four conclusions.

**First, the general problem is not a gap.** Pump degradation, efficiency loss, leakage physics, energy auditing, specific energy and digital-twin concepts are all mature. A paper that claims to discover that degradation increases energy consumption would be rejected on the basis of [1]–[18] alone.

**Second, the specific end-to-end quantification is under-reported.** The chain *seal-leakage severity → delivered flow → hydraulic power → SEC at a defined service condition* is not reported as a single, reproducible curve for a triplex pump. The closest precedents are component-level leakage models [16,17], an axial-piston leakage-severity simulation [18], and triplex efficiency/pulsation measurements [14]. None of them reports the full chain, and none separates equal-service from unchanged-command operation.

**Third, the evidence-type distinction is a real methodological gap.** Applied pump papers tend either to validate a model against data or to perform data-driven diagnosis. A paper that deliberately runs an observational association analysis and an independent numerical sensitivity study, states that they concern different physical systems, and refuses to let one validate the other, is unusual. That is a framing contribution, and it is the most defensible novelty the present paper has.

**Fourth, transferability is not established.** Centrifugal, axial-piston and triplex-plunger pumps have different loss physics and different control behaviour. Even within positive-displacement machines, axial-piston leakage findings do not transfer directly to triplex plunger seals. The paper must not transfer UCI/ZeMA values to the CAT-like model, and must not present the model as evidence about the rig or vice versa.

The strongest defensible gap statement is therefore:

> **The reviewed literature does not provide a duty-referenced, uncertainty-aware quantification of how a controlled seal-leakage severity in a triplex positive-displacement pump maps to delivered flow, hydraulic power and specific energy consumption, nor a disciplined template for reporting such a model sensitivity alongside an independent observational association without implying validation.**

This gap is real but narrow. The present paper can address part of it. It cannot close it, because the model is unvalidated, the leak area is an abstraction, the equal-service case is not yet demonstrated, and the experimental dataset concerns a different hydraulic system.

---

## 7. Evidence streams and what each can support

| Stream | Source | What it can support | What it cannot support |
|---|---|---|---|
| Experimental association | UCI/ZeMA rig [30,33,34] | A bounded association between labelled pump-leakage class and an explicitly defined energy/hydraulic-work ratio, after stable-cycle exclusion and matched/stratified analysis | Causality; measured leakage flow; transfer to triplex pumps or CAT 1051; a general efficiency law |
| Numerical sensitivity | CAT 1051-like Simscape model [12,13] | A reproducible model-internal sensitivity of flow, hydraulic power and SEC to an abstract seal-orifice area; numerical repeatability; solver/window sensitivity | Physical validation; measured leakage flow; a real seal area; a general degradation law; a validated digital twin |
| Literature/standards | [1]–[40] | Problem motivation, metric definitions, physical mechanisms, terminology, validation expectations | Project-specific numerical results |

The two empirical streams are **complementary in role, not confirmatory in evidence**. The experimental stream shows that an energy-side association exists in a real (but different) hydraulic system. The simulation stream shows that a leakage-like parameter produces a monotonic model response in a triplex-like system. Neither validates the other. A paper that says this clearly is more credible than one that implies a validation chain.

---

## 8. Implications for the paper's positioning

1. **Do not claim a new physical law.** The physics of leakage and efficiency loss is established [16–18].
2. **Do not claim the simulation framework.** It is MathWorks' model [13]; the CAT geometry is from the manufacturer [12].
3. **Do not use "digital twin" or "validated."** Use "physics-based simulation framework" and "digital model" [21–23].
4. **Do claim the bounded, end-to-end SEC sensitivity**—if it is reported with provenance, windows, repeatability and explicit non-validation.
5. **Do claim the evidence taxonomy**—the deliberate separation of association, sensitivity and validation—as a methodological contribution.
6. **Qualify the experimental claim** as association, with stratification and uncertainty, and state that the dataset concerns a different hydraulic system.
7. **Either complete the equal-service case or state that it is not reported.** An unchanged-command result is "not equal service" and cannot be presented as a degradation energy penalty at constant duty.

---

## 9. References

The numbered references below are the entries in `LIT_01_reference_database.csv`. Full bibliographic details, objectives, methods, findings, limitations and relevance are recorded there.

[1] Kaya et al., *Energy efficiency in pumps*, Energy Conversion and Management 49(6):1662–1673, 2008. https://doi.org/10.1016/j.enconman.2007.11.010
[2] Cardoso et al., *Assessment of pump's performance in water supply systems*, European Journal of Sustainable Development 6(2):217–226, 2017. https://doi.org/10.14207/ejsd.2017.v6n2p217
[3] Johnson, Simon & Slocum, *Data analytics and pump control in a wastewater treatment plant*, Applied Energy 299:117289, 2021. https://doi.org/10.1016/j.apenergy.2021.117289
[4] Hieninger, Schmidt-Vollus & Schlücker, *Improving energy efficiency of individual centrifugal pump systems using model-free and on-line optimization methods*, Applied Energy 304:117311, 2021. https://doi.org/10.1016/j.apenergy.2021.117311
[5] Lavrič, Drobnič & Fišer, *Model-based assessment of energy efficiency in industrial pump systems*, Applied Sciences 14(22):10430, 2024. https://doi.org/10.3390/app142210430
[6] Duran-Sarmiento et al., *Performance analysis of PKM 60 peripheral pumps as a consequence of impeller wearing*, IOP Conf. Ser. Mater. Sci. Eng. 1253:012010, 2022. https://doi.org/10.1088/1757-899X/1253/1/012010
[7] Li, *An experimental study on the effect of oil viscosity and wear-ring clearance on the performance of an industrial centrifugal pump*, ASME J. Fluids Eng. 134(1):014501, 2012. https://doi.org/10.1115/1.4005671
[8] Zhu & Wang, *Energy savings bottleneck diagnosis and optimization decision method for industrial auxiliary system based on energy efficiency gap analysis*, Energy 263:126119, 2023. https://doi.org/10.1016/j.energy.2022.126119
[9] U.S. DOE & Hydraulic Institute, *Improving pumping system performance: a sourcebook for industry*, 2nd ed., 2006. https://www.energy.gov/sites/prod/files/2014/05/f16/pump.pdf
[10] U.S. DOE, *Test for pumping system efficiency*, Pumping Systems Tip Sheet #4, DOE/GO-102005-2158, 2005. https://www1.eere.energy.gov/manufacturing/tech_assistance/pdfs/test_pumping_system__pumping_systemts4.pdf
[11] ISO/ASME 14414:2019, *Pump system energy assessment*. https://www.iso.org/standard/71534.html
[12] CAT Pumps, *Model 1051 data sheet*, PN 99DAT017 Rev G, 2020. https://www.catpumps.com/sites/default/files/2020-09/1051_G_0.pdf
[13] MathWorks, *Simscape Triplex Pump with Faults (sm_pump_triplex)*, model archive 25.2.2.7. https://github.com/mathworks/Simscape-Triplex-Pump
[14] Aakre, Anderson & Brooks, *Volumetric efficiency and pressure pulsations of a triplex reciprocating supercritical CO2 pump*, J. Supercritical Fluids 168:105072, 2021. https://doi.org/10.1016/j.supflu.2020.105072
[15] Wang et al., *Dynamic behavior of reciprocating plunger pump discharge valve based on fluid structure interaction and experimental analysis*, PLOS ONE 10(10):e0140396, 2015. https://doi.org/10.1371/journal.pone.0140396
[16] Zhao et al., *Flow characteristics of asymmetric plunger pairs in high-pressure plunger pumps*, ASME J. Tribology 147(4):044102, 2025. https://doi.org/10.1115/1.4066953
[17] Bergada et al., *A complete analysis of axial piston pump leakage and output flow ripples*, Applied Mathematical Modelling 36(4):1731–1751, 2012. https://doi.org/10.1016/j.apm.2011.09.016
[18] Pathak et al., *The effect of increasing eccentricity and leakage on the performance of an axial piston pump*, Proc. IMechE Part C 238(20):9909–9923, 2024. https://doi.org/10.1177/09544062241262898
[19] Wang et al., *Effects of inter-cylinder interaction on valve motion and flow characteristics in high-pressure plunger pumps*, J. Applied Fluid Mechanics 19(11), 2026. https://doi.org/10.47176/jafm.19.11.4390
[20] Bedotti et al., *Condition monitoring based on thermodynamic efficiency method for an axial piston pump*, BATH/ASME FPMC 2018, V001T01A004. https://doi.org/10.1115/FPMC2018-8808
[21] Grieves & Vickers, *Digital twin: mitigating unpredictable, undesirable emergent behavior in complex systems*, in Transdisciplinary Perspectives on Complex Systems, Springer, 2016, pp. 85–113. https://doi.org/10.1007/978-3-319-38756-7_4
[22] Kritzinger et al., *Digital twin in manufacturing: a categorical literature review and classification*, IFAC-PapersOnLine 51(11):1016–1022, 2018. https://doi.org/10.1016/j.ifacol.2018.08.474
[23] Jones et al., *Characterising the digital twin: a systematic literature review*, CIRP J. Manufacturing Science and Technology 29:36–52, 2020. https://doi.org/10.1016/j.cirpj.2020.02.002
[24] Peng et al., *Digital twin architectures for industrial pumps*, Physics of Fluids 38(8):081304, 2026. https://doi.org/10.1063/5.0345480
[25] Zhou et al., *Digital twin-based pump station dynamic scheduling for energy-saving optimization in water supply system*, Water Resources Management 38(8):2773–2789, 2024. https://doi.org/10.1007/s11269-024-03791-2
[26] Aguilera et al., *Real-time monitoring and optimization of a large-scale heat pump prone to fouling – towards a digital twin framework*, Applied Energy 365:123274, 2024. https://doi.org/10.1016/j.apenergy.2024.123274
[27] Oberkampf & Trucano, *Verification and validation in computational fluid dynamics*, Progress in Aerospace Sciences 38(3):209–272, 2002. https://doi.org/10.1016/S0376-0421(02)00005-2
[28] Eça, Dowding & Roache, *On the interpretation and scope of the V&V 20 standard*, ASME J. Verification, Validation and Uncertainty Quantification 7(2):021005, 2022. https://doi.org/10.1115/1.4053854
[29] ASME, *V&V 20-2009: Standard for verification and validation in computational fluid dynamics and heat transfer*, 2009.
[30] Helwig, Pignanelli & Schütze, *Condition monitoring of a complex hydraulic system using multivariate statistics*, IEEE I2MTC 2015, pp. 210–215. https://doi.org/10.1109/I2MTC.2015.7151267
[31] Helwig, Pignanelli & Schütze, *Detecting and compensating sensor faults in a hydraulic condition monitoring system*, SENSOR 2015, pp. 641–646. https://doi.org/10.5162/sensor2015/D8.1
[32] Schneider, Helwig & Schütze, *Automatic feature extraction and selection for classification of cyclical time series data*, tm – Technisches Messen 84(3):198–206, 2017. https://doi.org/10.1515/teme-2016-0072
[33] Helwig, Pignanelli & Schütze, *Condition monitoring of hydraulic systems* [dataset], UCI Machine Learning Repository, 2018. https://doi.org/10.24432/C5CW21
[34] Schneider, Klein & Bastuck, *Condition monitoring of hydraulic systems data set at ZeMA* [dataset], Zenodo, 2018. https://doi.org/10.5281/zenodo.1323611
[35] Kim & Heo, *Anomaly detection with feature extraction based on machine learning using hydraulic system IoT sensor data*, Sensors 22(7):2479, 2022. https://doi.org/10.3390/s22072479
[36] König & Helmi, *Sensitivity analysis of sensors in a hydraulic condition monitoring system using CNN models*, Sensors 20(11):3307, 2020. https://doi.org/10.3390/s20113307
[37] Mallak & Fathi, *Sensor and component fault detection and diagnosis for hydraulic machinery integrating LSTM autoencoder detector and diagnostic classifiers*, Sensors 21(2):433, 2021. https://doi.org/10.3390/s21020433
[38] Gareev et al., *Improved fault diagnosis in hydraulic systems with gated convolutional autoencoder and partially simulated data*, Sensors 21(13):4410, 2021. https://doi.org/10.3390/s21134410
[39] Yang et al., *Current status and applications for hydraulic pump fault diagnosis: a review*, Sensors 22(24):9714, 2022. https://doi.org/10.3390/s22249714
[40] Welch, *The generalization of "Student's" problem when several different population variances are involved*, Biometrika 34(1–2):28–35, 1947. https://doi.org/10.1093/biomet/34.1-2.28
