# Existing-Work Overlap Assessment

**Deliverable:** LIT_04
**Purpose:** Identify the published work that most substantially overlaps the proposed contribution, state honestly what each overlap implies, and specify how the paper can differentiate itself without inventing novelty.

Citation numbers refer to `LIT_01_reference_database.csv`.

---

## 1. Summary judgement

The proposed paper has **no single direct competitor** that performs exactly the same combination of (i) a UCI/ZeMA energy-ratio association analysis and (ii) a CAT 1051-like Simscape seal-leakage SEC sensitivity study. That is not the same as being novel in every component. Each component has close prior art:

- The **simulation framework** is a MathWorks example, not the authors' creation.
- The **leakage-severity → performance** idea is established for axial-piston pumps.
- The **triplex efficiency/pulsation** characterisation is established experimentally.
- The **energy-based condition monitoring** idea is established.
- The **digital-twin + pump energy** framing is established.
- The **UCI/ZeMA dataset** is heavily used for classification.

The paper's defensible space is therefore **the end-to-end leakage-to-SEC chain for a triplex pump, plus a deliberately separated two-stream evidence structure**. It is a bounded methodological and application contribution, not a new physical mechanism. The overlap assessment below is written to make that boundary explicit.

---

## 2. High-overlap work

### 2.1 MathWorks, *Simscape Triplex Pump with Faults* [13]

**Overlap:** Very high on the simulation side. The model already implements a triplex plunger pump with 120° crankpins, coupled electrical–mechanical–hydraulic behaviour, a seal-leak primitive on Plunger 1, blocked-inlet and bearing-wear faults, and a predictive-maintenance workflow. The project's model is archive 25.2.2.7 of this example.

**What must be conceded:** The simulation framework is not a contribution. The fault primitives are not a contribution. The model architecture is not a contribution.

**Differentiation:** The paper can contribute (a) a documented provenance and consistency audit of the model's CAT 1051 parameters against the data sheet [12], (b) a controlled multi-level seal-leak-area sweep with complete-revolution windows and repeatability evidence, (c) an explicit SEC/DEP-oriented reporting frame, and (d) a clear statement that the model is unvalidated. None of these is a new model; together they are a useful application study. Note also that the example's default parameters already target the CAT 1051 and its housing geometry derives from the manufacturer's STEP file, so the baseline parameterisation is not an author contribution either. Any deviation from the defaults must be documented rather than presented as new modelling work.

**Risk if not handled:** A reviewer who knows the MathWorks example will conclude that the paper is re-labelling a vendor demo. This is the single largest rejection risk.

---

### 2.2 Pathak et al., *The effect of increasing eccentricity and leakage on the performance of an axial piston pump* [18]

**Overlap:** High on the technical logic. The paper simulates increasing leakage severity (via eccentricity and clearance) and reports a threshold followed by monotonic decline and saturation of outlet pressure and discharge. This is structurally the same kind of severity sweep the present paper performs.

**What must be conceded:** Leakage-severity simulation is not new; threshold/non-linearity is not new; the general finding that severe leakage degrades performance is not new.

**Differentiation:** Pathak et al. study an **axial-piston** pump and report **pressure and discharge**, not electrical energy per useful delivered volume. The present paper studies a **triplex plunger** pump and reports **flow, hydraulic power and SEC together**, with a separate unchanged-command versus equal-service framing. That is a real difference, but it is an extension rather than a new principle.

**Risk if not handled:** A reviewer may say "this is Pathak et al. with a different pump model." The paper should cite Pathak explicitly and state the delta.

---

### 2.3 Johnson et al., *Data analytics and pump control in a wastewater treatment plant* [3]

**Overlap:** High on the energy-degradation logic. The paper shows that maintenance changed a pump's true weighted efficiency from 78.8% to 84.9% and quantifies the energy value of that change. It is direct evidence that degradation/maintenance affects specific energy in a real plant.

**What must be conceded:** The link between maintenance condition and energy performance is already demonstrated in the field, for centrifugal pumps.

**Differentiation:** Johnson et al. use field data and centrifugal pumps; they do not use a labelled leakage severity, a triplex pump, or a physics-based model. The present paper's experimental stream is an association analysis on a public rig; its simulation stream is a controlled triplex sensitivity. The contribution is not "maintenance saves energy."

**Risk if not handled:** A reviewer may ask why a new paper is needed when field evidence already exists. The answer must be: field evidence aggregates causes and does not isolate seal leakage in a triplex machine; the present paper provides a controlled, reproducible, mechanism-specific sensitivity and a transparent association.

---

### 2.4 Aakre et al., *Volumetric efficiency and pressure pulsations of a triplex reciprocating supercritical CO2 pump* [14]

**Overlap:** High on the asset class. This is an experimental characterisation of a triplex reciprocating pump, including volumetric efficiency and pressure pulsations across speed and pressure.

**What must be conceded:** Triplex efficiency characterisation is not new; triplex pulsation behaviour is not new.

**Differentiation:** Aakre et al. do not inject a seal leak, do not sweep leakage severity, and do not report SEC per delivered duty. Their efficiency metrics are volumetric and mechanical, not electrical-energy-per-useful-volume. The present paper's contribution is the leakage-severity-to-SEC mapping, not triplex efficiency measurement.

**Risk if not handled:** A reviewer may conflate the two. The paper should cite Aakre as the experimental triplex-efficiency baseline and state that it does not address leakage severity or SEC.

---

## 3. Moderate-overlap work

### 3.1 Bergada et al. [17] and Zhao et al. [16] — leakage physics

**Overlap:** These papers establish the physical model of clearance leakage in positive-displacement pumps: pressure-driven gap flow, eccentricity, deformation, flow ripple, volumetric-efficiency loss.

**Concession:** The paper's orifice-area abstraction is a simplification of established physics, not a new leakage law.

**Differentiation:** The paper does not claim a new leakage model. It uses a model primitive to study system-level energy consequences. It must state that direct leakage flow is not measured and that the orifice area is not a physical seal area.

---

### 3.2 Bedotti et al. [20] — energy-based condition monitoring

**Overlap:** Uses a thermodynamic-efficiency method as a condition indicator for an axial-piston pump.

**Concession:** Energy-based condition monitoring is not new.

**Differentiation:** Bedotti et al. do not quantify a leakage-severity SEC penalty and do not use the UCI/ZeMA dataset. The present paper's R_EH association is a different application, not a new diagnostic method.

---

### 3.3 Zhou et al. [25] and Aguilera et al. [26] — digital twin + energy

**Overlap:** Both combine a physics-based model with data for energy-related decisions. Zhou et al. report 9.78% energy savings from digital-twin scheduling; Aguilera et al. track fouling-related performance loss and optimise operation.

**Concession:** "Digital twin for pump energy" is already occupied. The present paper must not claim it.

**Differentiation:** Neither paper is a controlled seal-leakage SEC sensitivity for a triplex pump, and neither is an observational association on UCI/ZeMA. The present paper is explicitly not a digital twin (no connected asset, no bidirectional data), and should say so using the Kritzinger taxonomy [22].

---

### 3.4 UCI/ZeMA classification studies [30,32,35–38]

**Overlap:** Heavy use of the same dataset, including the pump-leakage label.

**Concession:** The dataset is not new; leakage-class classification is not new; high classification accuracy is not a contribution.

**Differentiation:** These studies map sensor data to condition classes. The present paper maps a labelled condition to an **energy ratio** (R_EH) with matched/stratified controls and uncertainty. That is a different question, but it is an incremental application, not a new dataset or a new physical finding.

**Risk:** If the experimental pipeline is not corrected and independently reproduced, a reviewer may treat the R_EH numbers as an unreproducible re-analysis. The paper should either complete the corrected pipeline or present the association as provisional and clearly labelled.

---

### 3.5 Energy-audit literature [1,2,9–11]

**Overlap:** Establishes specific energy, system efficiency and the industrial importance of degradation.

**Concession:** SEC is not new; the general degradation-energy problem is not new.

**Differentiation:** The paper uses these as framing and method, not as results. It must not present an energy-audit finding as a contribution.

---

### 3.6 Peng et al. [24] — pump digital-twin review

**Overlap:** Defines the current state of pump digital-twin architectures.

**Concession:** A pump digital twin requires data perception and reduced-order modelling; the present model has neither in the required sense.

**Differentiation:** The paper is a digital **model**, not a twin. The review supports the terminology and the limitation, not the contribution.

---

## 4. Overlap matrix

| Work | Overlapping element | Overlap | What the paper must concede | Defensible differentiation |
|---|---|---|---|---|
| MathWorks [13] | Triplex model, fault primitives, predictive-maintenance workflow | **Very high** | Framework and fault primitives are vendor-supplied | Provenance audit; controlled multi-level SEC sweep; explicit non-validation; evidence taxonomy |
| Pathak et al. [18] | Leakage-severity → performance simulation | **High** | Severity-sweep concept and monotonic decline are established | Triplex architecture; SEC as outcome; flow + hydraulic power + SEC together; equal-service framing |
| Johnson et al. [3] | Maintenance/degradation → specific energy in field data | **High** | Degradation-energy link is established in the field | Labelled leakage class; triplex model; controlled sensitivity; separate association stream |
| Aakre et al. [14] | Triplex efficiency and pulsation measurement | **High** | Triplex efficiency characterisation is established | Leakage-severity sweep; SEC per useful duty; no claim of new efficiency measurement |
| Bergada et al. [17] | Clearance leakage → flow ripple / volumetric loss | **Moderate** | Leakage physics is established | System-level energy consequence; orifice abstraction explicitly acknowledged |
| Zhao et al. [16] | Plunger-pair leakage model | **Moderate** | Component leakage modelling is established | System-level SEC; no claim of a new leakage law |
| Bedotti et al. [20] | Energy/thermodynamic efficiency as condition indicator | **Moderate** | Energy-based CM is established | R_EH association on UCI/ZeMA; leakage-severity SEC mapping |
| Zhou et al. [25] | Digital twin + pump energy optimisation | **Moderate** | DT-for-pump-energy is occupied | Not a DT; no scheduling/optimisation; controlled leakage sensitivity |
| Aguilera et al. [26] | Physics-based model + degradation/fouling energy loss | **Moderate** | Degradation-aware DT framework is established | Triplex seal leakage; no connected asset; no optimisation claim |
| Helwig et al. [30], UCI studies [32,35–38] | UCI/ZeMA dataset and leakage labels | **Moderate** | Dataset and classification are not new | Energy-ratio association with stratification; different question, incremental |
| Kaya et al. [1], Cardoso et al. [2], DOE [9,10], ISO/ASME [11] | SEC, system efficiency, degradation significance | **Low–moderate** | SEC and energy auditing are not new | Bounded application to a leakage condition; no new metric |
| Peng et al. [24] | Pump DT architectures | **Low–moderate** | A true pump DT requires data integration | Terminology compliance; digital model, not twin |

---

## 5. What the paper must not claim

Based on the overlaps above, the following claims would be false or indefensible:

1. "We develop a physics-based digital twin of a triplex pump." — The model is a vendor example and is unconnected to an asset.
2. "We develop a validated Simscape model." — No physical validation exists.
3. "We are the first to show that leakage degrades pump performance." — [16–18] and [3] already establish this.
4. "We introduce specific energy as a pump metric." — [1,2,9–11] establish it.
5. "We introduce a digital twin for pump energy optimisation." — [25,26] occupy this.
6. "We introduce energy-based condition monitoring." — [20] establishes it.
7. "The UCI/ZeMA data validate the CAT model." — Different systems; no validation.
8. "Our model predicts CAT 1051 performance." — Unvalidated, abstract leak area, no physical calibration.
9. "We quantify the degradation energy penalty at equal service." — Unless Case B is completed, the reported case is unchanged-command, not equal service.
10. "Our framework is generally applicable to industrial pumping systems." — Only one model and one rig are studied; transferability is not established.

---

## 6. What the paper can defensibly claim as differentiation

1. **A bounded end-to-end chain for a triplex-like machine:** seal-orifice area → delivered flow → hydraulic power → SEC, reported together with windows, repeatability and solver sensitivity. This is a narrower and more complete reporting of the chain than [14], [16], [17] or [18].
2. **A deliberate evidence separation:** an observational association on a public hydraulic rig and a model sensitivity on a different physical system, with an explicit statement that neither validates the other. This is not a standard move in the reviewed literature.
3. **A provenance and terminology discipline:** a documented mapping from the CAT 1051 data sheet to model parameters, and consistent use of "digital model"/"physics-based simulation framework" rather than "digital twin."
4. **A reproducible negative/limiting result:** if the equal-service case cannot be completed, the paper can still report that the unchanged-command case is not an equal-service penalty and explain why. That is a useful methodological caution, though it weakens the quantitative contribution.

The combination of (1) and (2) is the strongest defensible positioning. Neither alone is sufficient: (1) without (2) looks like a vendor-demo application; (2) without (1) looks like a terminology essay.

---

## 7. Residual novelty risk

Even with the above positioning, a reviewer may argue that the paper is **incremental**: a new pump model application plus a re-analysis of a public dataset. That criticism is partly fair. The paper's defence must be:

- The **specific chain and metric** (SEC at a defined service condition) are not reported for a triplex pump in the reviewed literature.
- The **evidence separation** is a methodological choice that addresses a real confusion in applied pump papers.
- The **negative/limiting findings** (no validation, no equal-service case, abstract leak area) are reported honestly rather than hidden.

If the authors want a stronger novelty claim, the only credible route is to **complete the equal-service (duty-restoring) case** and report a true degradation energy penalty with uncertainty. Without that, the paper should present itself as an evidence-bounded methods/application study, not as a definitive quantification.
