# Citation Verification Report

**Deliverable:** LIT_08
**Scope:** all 40 records in `LIT_01_reference_database.csv`
**Re-verification date:** 23 November 2026
**Verifier:** independent literature-review pass (no access to the project's experimental pipeline or Simscape model)
**Result:** 40/40 records resolved to an authoritative record; 3 bibliographic corrections applied; 0 fabricated or unlocatable references.

---

## 1. Method

Each record was checked in three steps.

1. **Identifier resolution.** Every DOI was re-resolved live through the Crossref REST API (`https://api.crossref.org/works/{doi}`) on the re-verification date. Returned metadata were compared field by field with the stored record: title, first author, publication year, container title, volume, issue and page/article number. Dataset DOIs were resolved through the DataCite API, because Crossref returns HTTP 404 for DataCite-registered DOIs by design.
2. **Non-DOI sources.** Standards, technical reports, manufacturer documents and software repositories were checked against the publisher's or owner's own page. Where a catalogue page blocked automated access, the record was checked through the publisher's search-indexed page and through an independent standards distributor.
3. **Claim spot-checks.** Quantitative claims quoted in `LIT_02`, `LIT_04`, `LIT_05`, `LIT_06` and `LIT_07` were compared with the abstract or publisher summary of the cited work. This report distinguishes **metadata verification** (authoritative) from **full-text claim verification** (partial; see §6).

A record is marked **Verified** only when the identifier resolves and the core bibliographic fields agree. A record is marked **Verified with note** when it resolves but a year, page range or URL needs qualification.

---

## 2. Summary

| Category | Count | Records |
|---|---|---|
| Crossref DOI resolved, metadata matched | 32 | 1–8, 14–28, 30–32, 35–40 |
| DataCite DOI resolved (dataset) | 2 | 33, 34 |
| Non-DOI authoritative source verified | 6 | 9, 10, 11, 12, 13, 29 |
| Unresolved or unlocatable | 0 | — |
| **Total** | **40** | — |

Three corrections were made during this pass:

1. **Ref 11 (ISO/ASME 14414:2019):** the stored URL `https://www.iso.org/standard/67780.html` resolves to **ISO 4586-2:2015**, a completely different standard (high-pressure decorative laminates). The correct catalogue record is `https://www.iso.org/standard/71534.html`. Corrected in the database and in the reference list of `LIT_02`.
2. **Ref 26 (Aguilera et al., 2024):** the originally submitted abstract cited *Applied Energy* vol. 363, article 123064. The correct record is **vol. 365, article 123274**, DOI `10.1016/j.apenergy.2024.123274`. The database and all drafts use the corrected values.
3. **Ref 33 (UCI dataset):** the DOI metadata gives publication year **2015**, while the UCI repository page records the dataset as **donated 25 April 2018**. The reference uses 2018, which matches the repository release; see §4.3.

---

## 3. Record-by-record verification

“Route” abbreviations: **CR** = Crossref API metadata match; **DC** = DataCite API metadata match; **PUB** = publisher/owner page; **STD** = standards catalogue plus distributor record.

| # | Citation (short) | Identifier | Route | Result / note |
|---|---|---|---|---|
| 1 | Kaya et al. (2008), *Energy efficiency in pumps* | 10.1016/j.enconman.2007.11.010 | CR | Verified: *Energy Conversion and Management* 49(6):1662–1673. |
| 2 | Cardoso et al. (2017), *Assessment of pump's performance…* | 10.14207/ejsd.2017.v6n2p217 | CR | Verified: *European Journal of Sustainable Development* 6(2). Crossref has no page range; stored 217–226 comes from the publisher PDF. |
| 3 | Johnson et al. (2021), *Data analytics and pump control…* | 10.1016/j.apenergy.2021.117289 | CR | Verified: *Applied Energy* 299:117289. |
| 4 | Hieninger et al. (2021), *Improving energy efficiency…* | 10.1016/j.apenergy.2021.117311 | CR | Verified: *Applied Energy* 304:117311. |
| 5 | Lavrič et al. (2024), *Model-based assessment…* | 10.3390/app142210430 | CR | Verified: *Applied Sciences* 14(22):10430. |
| 6 | Duran-Sarmiento et al. (2022), *Performance analysis of PKM 60…* | 10.1088/1757-899X/1253/1/012010 | CR | Verified: *IOP Conf. Ser. Mater. Sci. Eng.* 1253:012010. |
| 7 | Li (2012), *Oil viscosity and wear-ring clearance…* | 10.1115/1.4005671 | CR | Verified: *ASME J. Fluids Engineering* 134(1):014501. |
| 8 | Zhu & Wang (2023), *Energy savings bottleneck diagnosis…* | 10.1016/j.energy.2022.126119 | CR | Verified: *Energy* 263:126119. |
| 9 | U.S. DOE & Hydraulic Institute (2006), *Sourcebook* | energy.gov PDF | PUB | Verified: 2nd edition PDF retrievable (HTTP 200); document identity and title confirmed. No DOI exists. |
| 10 | U.S. DOE (2005), *Test for pumping system efficiency* | eere.energy.gov PDF | PUB | Verified: tip sheet DOE/GO-102005-2158 retrievable (HTTP 200). No DOI exists. |
| 11 | ISO/ASME 14414:2019, *Pump system energy assessment* | iso.org/standard/71534.html | STD | **Corrected.** Confirmed Edition 2, 2019-01, published 2019-01-30, 56 pp., ISO/TC 115, ICS 23.080. Old URL pointed to ISO 4586-2:2015. |
| 12 | CAT Pumps (2020), *Model 1051 data sheet* | catpumps.com PDF | PUB | Verified: PN 99DAT017 Rev G (9/20). Confirmed bore 24 mm, stroke 30 mm, 958 rpm, 10 gpm / 38 lpm, 6.9–152 bar. |
| 13 | MathWorks (2024), *Simscape Triplex Pump with Faults* | github.com/mathworks/Simscape-Triplex-Pump | PUB | Verified: repository and `sm_pump_triplex.slx` exist; README confirms 120° crankpins, seal-leak/blocked-inlet/bearing-wear/broken-winding faults, and **CAT 1051 default parameters**. |
| 14 | Aakre et al. (2021), *Volumetric efficiency and pressure pulsations…* | 10.1016/j.supflu.2020.105072 | CR | Verified: *J. Supercritical Fluids* 168:105072. |
| 15 | Wang et al. (2015), *Dynamic behavior of reciprocating plunger pump discharge valve…* | 10.1371/journal.pone.0140396 | CR | Verified: *PLOS ONE* 10(10):e0140396. |
| 16 | Zhao et al. (2025), *Flow characteristics of asymmetric plunger pairs…* | 10.1115/1.4066953 | CR | Verified with note: *ASME J. Tribology* 147(4):044102. Crossref `issued` = 2024 (online first); issue date is 2025. Stored year follows the issue. |
| 17 | Bergada et al. (2012), *Axial piston pump leakage and output flow ripples* | 10.1016/j.apm.2011.09.016 | CR | Verified: *Applied Mathematical Modelling* 36(4):1731–1751. |
| 18 | Pathak et al. (2024), *Increasing eccentricity and leakage…* | 10.1177/09544062241262898 | CR | Verified: *Proc. IMechE Part C* 238(20):9909–9923. |
| 19 | Wang et al. (2026), *Inter-cylinder interaction…* | 10.47176/jafm.19.11.4390 | CR | Verified: *J. Applied Fluid Mechanics* 19(11). Future-dated 2026 issue; DOI resolves. |
| 20 | Bedotti et al. (2018), *Condition monitoring based on thermodynamic efficiency…* | 10.1115/FPMC2018-8808 | CR | Verified: BATH/ASME FPMC 2018, paper V001T01A004. |
| 21 | Grieves & Vickers (2016), *Digital twin…* | 10.1007/978-3-319-38756-7_4 | CR | Verified: Springer chapter, pp. 85–113. |
| 22 | Kritzinger et al. (2018), *Digital twin in manufacturing…* | 10.1016/j.ifacol.2018.08.474 | CR | Verified: *IFAC-PapersOnLine* 51(11):1016–1022. |
| 23 | Jones et al. (2020), *Characterising the digital twin…* | 10.1016/j.cirpj.2020.02.002 | CR | Verified: *CIRP JMST* 29:36–52. |
| 24 | Peng et al. (2026), *Digital twin architectures for industrial pumps* | 10.1063/5.0345480 | CR | Verified: *Physics of Fluids* 38(8):081304. |
| 25 | Zhou et al. (2024), *Digital twin-based pump station scheduling…* | 10.1007/s11269-024-03791-2 | CR | Verified: *Water Resources Management* 38(8):2773–2789. |
| 26 | Aguilera et al. (2024), *Real-time monitoring… heat pump prone to fouling* | 10.1016/j.apenergy.2024.123274 | CR | **Corrected.** Verified: *Applied Energy* 365:123274. The submitted abstract's vol. 363 / 123064 is wrong. |
| 27 | Oberkampf & Trucano (2002), *Verification and validation in CFD* | 10.1016/S0376-0421(02)00005-2 | CR | Verified: *Progress in Aerospace Sciences* 38(3):209–272. |
| 28 | Eça et al. (2022), *Interpretation and scope of V&V 20* | 10.1115/1.4053854 | CR | Verified: *ASME J. VVUQ* 7(2):021005. Title mismatch flag was only an XML entity (`V&amp;V`); content correct. |
| 29 | ASME (2009), *V&V 20-2009* | asme.org catalogue | PUB | Verified: standard page retrievable (HTTP 200); title and designation confirmed. No DOI exists. |
| 30 | Helwig et al. (2015), *Condition monitoring… multivariate statistics* | 10.1109/I2MTC.2015.7151267 | CR | Verified: IEEE I2MTC 2015, pp. 210–215. |
| 31 | Helwig et al. (2015), *Detecting and compensating sensor faults…* | 10.5162/sensor2015/D8.1 | CR | Verified: *Proceedings SENSOR 2015*, pp. 641–646. |
| 32 | Schneider et al. (2017), *Automatic feature extraction…* | 10.1515/teme-2016-0072 | CR | Verified: *tm – Technisches Messen* 84(3):198–206. |
| 33 | Helwig et al. (2018), UCI hydraulic dataset | 10.24432/C5CW21 | DC | Verified with note: UCI Machine Learning Repository, dataset 447. DataCite `publicationYear` = 2015; UCI page says donated 2018-04-25. Stored year 2018 follows the repository release. |
| 34 | Schneider et al. (2018), ZeMA dataset | 10.5281/zenodo.1323611 | DC | Verified: Zenodo, 2018, creators Schneider/Klein/Bastuck. |
| 35 | Kim & Heo (2022), *Anomaly detection… hydraulic IoT data* | 10.3390/s22072479 | CR | Verified: *Sensors* 22(7):2479. |
| 36 | König & Helmi (2020), *Sensitivity analysis of sensors…* | 10.3390/s20113307 | CR | Verified: *Sensors* 20(11):3307. |
| 37 | Mallak & Fathi (2021), *LSTM autoencoder and diagnostic classifiers* | 10.3390/s21020433 | CR | Verified: *Sensors* 21(2):433. |
| 38 | Gareev et al. (2021), *Gated convolutional autoencoder…* | 10.3390/s21134410 | CR | Verified: *Sensors* 21(13):4410. |
| 39 | Yang et al. (2022), *Hydraulic pump fault diagnosis: a review* | 10.3390/s22249714 | CR | Verified: *Sensors* 22(24):9714. |
| 40 | Welch (1947), *Generalization of “Student's” problem…* | 10.1093/biomet/34.1-2.28 | CR | Verified: *Biometrika* 34(1–2):28–35. |

---

## 4. Discrepancies and how they were resolved

### 4.1 Aguilera et al. — volume and article number

The extended abstract supplied with the project cites *Applied Energy* **363**, article **123064**. Crossref returns *Applied Energy* **365**, article **123274**, DOI `10.1016/j.apenergy.2024.123274`. The DOI resolves and the returned title matches the cited title exactly. The abstract's values are wrong and have been replaced everywhere in this review. This is the only substantive bibliographic error inherited from the project materials.

### 4.2 ISO/ASME 14414:2019 — wrong catalogue URL

The database's ISO URL pointed to standard record **67780**, which is ISO 4586-2:2015 (decorative laminates). The correct record is **71534**. The correct page confirms ISO/ASME 14414:2019, Edition 2, published January 2019, 56 pages, ISO/TC 115, ICS 23.080, last confirmed 2024. The corrected URL is now used in `LIT_01` and `LIT_02`. This error would have been embarrassing in a reference list but did not affect any argument, because the standard's title and content were cited correctly.

### 4.3 UCI dataset — year convention

DataCite metadata for `10.24432/C5CW21` gives publication year 2015; the UCI repository page records the donation date as 25 April 2018. Both are defensible depending on whether one cites the DOI's registered year or the repository release. The review uses **2018** and should keep it consistent with the Zenodo companion record (2018). If the target venue validates references against DOI metadata, change to 2015 and state “dataset created 2015; released 2018” in the data-availability section.

### 4.4 Zhao et al. — online-first versus issue year

Crossref `issued` is 2024; the article appears in *ASME Journal of Tribology* 147(4), April 2025. The reference uses 2025. This is consistent with normal journal citation practice and does not require change, but a venue that auto-checks Crossref will flag it.

### 4.5 Eça et al. — false title mismatch

The automated comparison flagged ref 28 because Crossref returns the title with an HTML entity (`V&amp;V`). After entity decoding the title matches. No action.

### 4.6 Future-dated 2026 records

Refs 19 and 24 carry 2026 issue dates. Both DOIs resolve and both records are internally consistent (volume/issue/article). They are legitimate online-issue records, not placeholder citations. No action.

---

## 5. Non-DOI sources: verification detail

| Source | What was verified | Residual risk |
|---|---|---|
| DOE/Hydraulic Institute sourcebook [9] | PDF retrievable; title, edition and publisher confirmed; the 10–25% degradation statement is in the document as cited | Guidance document, not peer-reviewed; figure is an aggregate, must be cited as such |
| DOE tip sheet [10] | PDF retrievable; DOE/GO-102005-2158 confirmed; definition of system efficiency and useful-service accounting confirmed | Short guidance document; no uncertainty analysis |
| ISO/ASME 14414:2019 [11] | Catalogue record confirmed (Edition 2, 2019-01, 56 pp., TC 115); title and scope confirmed | Full text is paywalled; scope and definitions were checked via the official abstract and distributor preview |
| CAT Pumps 1051 data sheet [12] | PDF downloaded and parsed; PN 99DAT017 Rev G; bore, stroke, speed, flow and pressure range confirmed | Manufacturer rated-point data; no degradation data; does not validate a model |
| MathWorks example [13] | Repository exists; README confirms architecture, fault types and CAT 1051 defaults; model file present | Vendor example, not a validated twin; the archive version used by the project (25.2.2.7) should be pinned in the paper |
| ASME V&V 20-2009 [29] | ASME catalogue page retrievable; designation and title confirmed | Full text is paywalled; the interpretation relies on [27,28] and the standard's published scope |

**New finding from this verification pass:** the MathWorks README states that the example's **default parameters are for the CAT Pumps model 1051** and that its housing geometry derives from the manufacturer's STEP file. This is stronger than “a model that can be parameterised to CAT 1051”. It means the baseline parameterisation is also vendor-supplied, and the paper must not present “parameterising the model to CAT 1051” as a contribution. `LIT_04`, `LIT_05`, `LIT_06` and `LIT_07` were revised accordingly: the contribution is a provenance/consistency audit of the defaults plus the controlled SEC sweep, not the parameterisation itself.

---

## 6. What is verified and what is not

**Verified:** every identifier, author list, year, venue, volume, issue and page/article number in `LIT_01`; the existence and scope of every non-DOI source; the corrected Aguilera record; the corrected ISO URL.

**Partially verified:** the specific numerical findings quoted from cited papers (for example the 78.8%→84.9% efficiency change in [3], the 55%/63% reductions in [6], the 9.78% saving in [25], the threshold behaviour in [18], and the efficiency trends in [14]). These were checked against abstracts and publisher summaries. They are consistent with the cited records, but a final full-text check is recommended for any number that appears verbatim in the manuscript. This review did not have full-text access to every paywalled article.

**Not literature and therefore not verifiable here:** the project's own numbers. The historical UCI/ZeMA effect sizes (pooled 0.4488, t = 12.03; stratified 0.4457; block-Welch 0.4479, t = 3.84) and the V4 Configuration A simulation values (flow 0.000627404 → 0.000579393 m³/s; hydraulic power 464.5169 → 427.4979 W; SEC 0.2746181 → 0.2955989 kWh/m³) are **project outputs**, not citations. They remain provisional and must be regenerated or confirmed before submission. No citation can validate them.

---

## 7. Residual citation risks before submission

1. **Ref 11 URL:** corrected, but confirm the final reference style does not reintroduce the old link.
2. **Ref 26:** confirm the Aguilera volume/article number against the publisher PDF, not only Crossref, if the venue requires publisher-verified details.
3. **Ref 33 year:** decide between 2015 (DOI metadata) and 2018 (repository release) and apply consistently in the reference list and data-availability statement.
4. **Refs 19 and 24:** confirm that the 2026 issues are final and paginated at proof stage; if they are still online-first, cite the DOI with “in press”.
5. **Ref 13 version:** pin the exact MathWorks archive version used (25.2.2.7) in the methods, because the repository evolves.
6. **Full-text numbers:** verify the handful of quoted percentages against the PDFs if the venue or reviewers request it.
7. **Self-citation and project reports:** none of the 40 records is a project report, thesis or unpublished manuscript. No grey literature is used as evidence for a technical claim.

---

## 8. Verification statement

On the basis of the checks above, the 40-record database is **fit for use in a peer-reviewed submission**, subject to the residual risks in §7. No reference was fabricated, no DOI was invented, and no citation was retained on the basis of a title or snippet alone. The two corrections that materially change the manuscript are the Aguilera record and the ISO URL; the MathWorks default-parameter finding materially changes the **claim**, not the citation, and has been propagated to the contribution and overlap documents.
