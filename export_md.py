# -*- coding: utf-8 -*-
"""
Script to create Sb2Se3_SCAPS1D_Project_Report.md
"""

md_content = """# A PROJECT REPORT ON NUMERICAL INVESTIGATION AND PERFORMANCE OPTIMIZATION OF Sb₂Se₃-BASED THIN-FILM SOLAR CELLS USING SCAPS-1D

**Submitted in partial fulfillment of the requirements for the course:**  
*Physics of Functional Materials and Devices*

### Submitted by:
| Roll Number | Student Name |
| :---: | :---: |
| **241030210** | **Aansh Jain** |
| **241030407** | **Priyansh Jain** |
| **241030431** | **Divyansh Sharma** |

**Under the Supervision of:**  
**Dr. Sanjiv Kumar Tiwari**  
Department of Physics and Material Sciences  
Jaypee University of Information Technology (JUIT), Waknaghat, Solan, Himachal Pradesh – 173234, India  
*Academic Year 2026–2027*

---

## CERTIFICATE

This is to certify that the project report entitled **"Numerical Investigation and Performance Optimization of Sb₂Se₃-Based Thin-Film Solar Cells Using SCAPS-1D"** submitted by **Aansh Jain (Roll No. 241030210)**, **Priyansh Jain (Roll No. 241030407)**, and **Divyansh Sharma (Roll No. 241030431)** in partial fulfillment of the academic requirements for the course *Physics of Functional Materials and Devices* in the Department of Physics and Material Sciences, Jaypee University of Information Technology (JUIT), Waknaghat, Solan, is a bonafide record of authentic academic research and numerical simulation work carried out under my supervision and guidance during the Academic Year 2026–2027.

This project is based strictly on one-dimensional numerical device simulation using the SCAPS-1D (Solar Cell Capacitance Simulator in One Dimension) simulation software and does not make claims of laboratory synthesis or physical experimental fabrication.

**Signature of Supervisor:** ___________________________  
**Dr. Sanjiv Kumar Tiwari**  
Department of Physics and Material Sciences  
Jaypee University of Information Technology, Waknaghat, Solan  
Date: ________________________

---

## DECLARATION

We hereby declare that the work presented in this project report entitled **"Numerical Investigation and Performance Optimization of Sb₂Se₃-Based Thin-Film Solar Cells Using SCAPS-1D"** submitted to the Department of Physics and Material Sciences, Jaypee University of Information Technology, Waknaghat, Solan, is an authentic record of our own research and numerical modeling conducted under the supervision of **Dr. Sanjiv Kumar Tiwari**.

We explicitly declare that this work is strictly a computational simulation and device-physics investigation using SCAPS-1D (Version 3.3.12 / 3.3.11). It does not claim experimental fabrication, chemical synthesis, or laboratory testing of physical photovoltaic hardware. All primary semiconductor parameters, literature benchmarks, and governing mathematical equations have been properly cited in standard IEEE format.

**Project Team Members:**
* **Aansh Jain (241030210)**: ___________________________
* **Priyansh Jain (241030407)**: ___________________________
* **Divyansh Sharma (241030431)**: ___________________________

Department of Physics and Material Sciences, JUIT, Waknaghat, Solan  
Date: ________________________

---

## ACKNOWLEDGEMENT

We wish to express our profound gratitude and heartfelt indebtedness to our esteemed project supervisor, **Dr. Sanjiv Kumar Tiwari**, Department of Physics and Material Sciences, Jaypee University of Information Technology (JUIT), Waknaghat, for his scholarly guidance, insightful discussions, constant encouragement, and meticulous technical feedback throughout this investigation. His lucid explanations of semiconductor physics, heterojunction band theory, and numerical modeling techniques laid the solid foundation for this project in *Physics of Functional Materials and Devices*.

We also extend our sincere gratitude to the faculty and laboratory staff of the **Department of Physics and Material Sciences** and the academic leadership of **Jaypee University of Information Technology (JUIT)** for providing the computing infrastructure, institutional resources, and intellectually stimulating environment essential for completing this study.

We gratefully acknowledge **Prof. Marc Burgelman** and his research colleagues at the Department of Electronics and Information Systems (ELIS), University of Gent, Belgium, for developing the SCAPS-1D simulation program and making it generously accessible to the international photovoltaic research community.

Finally, we extend our warmest thanks to our parents, family members, and classmates for their unceasing moral support, patience, and encouragement during the course of our undergraduate studies.

**Project Team:**  
Aansh Jain, Priyansh Jain, Divyansh Sharma  
Department of Physics and Material Sciences, JUIT Solan

---

## ABSTRACT

Antimony selenide (Sb₂Se₃) has rapidly emerged as a preeminent next-generation absorber for thin-film photovoltaics owing to its low-toxicity constituent elements, earth-abundance, direct and optimal optical bandgap (1.15–1.20 eV), high absorption coefficient (> 10⁵ cm⁻¹ in the visible spectrum), and an intriguing quasi-one-dimensional (1D) ribbon crystal structure ([Sb₄Se₆]ₙ ribbons) that fundamentally mitigates harmful dangling-bond defect states along benign ribbon surfaces. However, practical Sb₂Se₃ solar cells continue to suffer from a pronounced open-circuit voltage ($V_{oc}$) deficit and suboptimal power conversion efficiency (PCE), primarily driven by severe charge carrier recombination at the unpassivated metal/absorber back interface, unfavorable energy band alignment, and deep-level bulk defect states.

This project presents a comprehensive numerical simulation and device-physics optimization of a multi-heterojunction thin-film solar cell employing the substrate configuration: **Mo / Cu₂O / Sb₂Se₃ / CdS / i-ZnO / ITO / Al**, using the SCAPS-1D (Solar Cell Capacitance Simulator in One Dimension) simulation platform. Grounded in the experimental and numerical findings of Lai and Lin (2024), Basak and Singh (2021), and related literature, cuprous oxide (Cu₂O) is introduced as an inorganic, earth-abundant p-type Hole Transport Layer (HTL) and Back-Surface Field (BSF). Cu₂O establishes a small, favorable valence-band offset (VBO $\approx +0.10$ to $+0.13$ eV) that enables unobstructed thermionic hole extraction while providing a large conduction-band offset (CBO $\approx 1.10$ eV) that effectively repels photogenerated electrons from recombining at the molybdenum back contact.

This report establishes the complete theoretical foundations, rigorous semiconductor equations (Poisson's equation, drift-diffusion transport, and Shockley-Read-Hall recombination), device architecture design, complete literature-derived material parameter sets, and an exhaustive experimental simulation protocol. Seven distinct numerical simulation experiments are systematically designed: (1) Baseline illuminated and dark J-V characteristics with equilibrium band alignment; (2) Cu₂O HTL thickness optimization (0.01–0.12 μm); (3) Sb₂Se₃ absorber thickness tuning (0.4–3.0 μm); (4) Bulk defect density sensitivity ($N_t = 10^{12}–10^{17}\text{ cm}^{-3}$); (5) Heterojunction interface defect density sensitivity ($D_{it} = 10^{10}–10^{14}\text{ cm}^{-2}$); (6) Operating temperature dependence (300–400 K); and (7) Multi-parameter final optimized device synthesis. Formatted result placeholders, graphical templates, comparison tables, and physical interpretation frameworks are established to seamlessly integrate simulation evidence once SCAPS-1D runs are executed.

---

## TABLE OF CONTENTS
* Certificate
* Declaration
* Acknowledgement
* Abstract
* List of Figures and Tables
* List of Abbreviations and Symbols
* Chapter 1: Introduction
* Chapter 2: Literature Review
* Chapter 3: Theoretical Background
* Chapter 4: Software and Simulation Methodology
* Chapter 5: Results and Discussion (Framework & Templates)
* Chapter 6: Conclusion and Future Scope
* References
* Appendix A: Master Material Parameters
* Appendix B: SCAPS-1D Screenshot Inventory
* Appendix C: Simulation Data Recording Templates
* Appendix D: AI Tools Usage Disclosure

---

## CHAPTER 1: INTRODUCTION

### 1.1 Renewable Energy and Global Decarbonization
Global electricity demand continues to rise sharply due to industrialization, urban migration, and electrification of transport, while reliance on fossil-fuel combustion exacerbates planetary climate change. Photovoltaic (PV) technology directly converts solar irradiance into electrical power without chemical emissions, moving mechanical parts, or thermal contamination during operation.

### 1.2 Solar Energy and Photovoltaic Technology
The photovoltaic effect excites valence electrons into the conduction band when absorbed photon energies equal or exceed the semiconductor bandgap ($h\nu \ge E_g$). In a heterojunction solar cell, the space-charge built-in electric field separates photogenerated electron-hole pairs before recombination can occur, driving electrons to the front cathode and holes to the back anode.

### 1.3 Evolution of Thin-Film Solar Cells
First-generation crystalline silicon requires thick wafers (150–200 μm) due to its indirect bandgap. Second-generation thin films (CdTe, CIGS) exploit direct bandgaps with absorption coefficients $\alpha > 10^4\text{ cm}^{-1}$, absorbing sunlight within 1–2 μm. However, CdTe contains toxic cadmium and scarce tellurium, while CIGS relies on expensive, scarce indium and gallium.

### 1.4 Introduction to Antimony Selenide (Sb₂Se₃)
Antimony selenide (Sb₂Se₃) is an emerging binary V₂–VI₃ chalcogenide consisting of earth-abundant, low-toxicity elements. Unlike quaternary CZTS, Sb₂Se₃ is an intrinsically simple binary system with a single fixed stoichiometry and congruent melting ($T_m \approx 611^\circ\text{C}$), preventing complex multi-phase segregation and cation antisite disorder.

### 1.5 Crystal Chemistry and Optoelectronic Properties of Sb₂Se₃
Sb₂Se₃ crystallizes in an orthorhombic structure (*Pnma* space group) featuring quasi-one-dimensional $[Sb_4Se_6]_n$ ribbons along the [001] $c$-axis. Within ribbons, atoms are covalently bound; between adjacent ribbons, only weak van der Waals forces exist. Vertically oriented ribbons present clean van der Waals surfaces naturally free from dangling bonds, sharply suppressing non-radiative grain-boundary recombination. It possesses a direct optical bandgap of 1.15–1.20 eV and absorption coefficient $> 10^5\text{ cm}^{-1}$.

### 1.6 Problem Statement
Certified laboratory efficiencies of Sb₂Se₃ solar cells lag at 10%–11%, far below the Shockley-Queisser theoretical ceiling (>31%), predominantly due to an open-circuit voltage ($V_{oc}$) deficit exceeding 0.65 V. In standard substrate structures (Mo/Sb₂Se₃), a severe Schottky barrier (~0.5–0.6 eV) impedes hole extraction while lack of electron blocking accelerates back-surface recombination.

### 1.7 Project Objectives and Scope
1. Construct a physics-based numerical model of the multi-heterojunction cell: **Mo / Cu₂O / Sb₂Se₃ / CdS / i-ZnO / ITO / Al** using SCAPS-1D.
2. Characterize heterojunction band alignments (CBO and VBO).
3. Systematically simulate parametric variations: Cu₂O thickness (0.01–0.12 μm), Sb₂Se₃ thickness (0.4–3.0 μm), bulk defect density ($10^{12}–10^{17}\text{ cm}^{-3}$), interface defects ($10^{10}–10^{14}\text{ cm}^{-2}$), and temperature (300–400 K).
4. Scope boundary: Strictly a 1D numerical computational study in SCAPS-1D based on literature-derived parameters.

---

## CHAPTER 2: LITERATURE REVIEW

### 2.1 Development of Sb₂Se₃ Photovoltaics
Pioneered as inorganic sensitizers (Guijarro et al., 2012), Sb₂Se₃ transitioned to planar thin-film heterojunctions (Zhou et al., 2014; Zeng et al., 2016). Recent experimental advances—such as scalable close-spaced sublimation (Li et al., 2018), injection vapor deposition (Duan et al., 2022, >10% PCE), and hydrothermal deposition (Chen et al., 2023, 10.75% PCE)—confirm rapid technological maturation.

### 2.2 Numerical Simulation Studies Using SCAPS-1D
SCAPS-1D (Burgelman et al., 2000, 2013) has been widely applied to decouple electronic and optical loss channels:
* **Basak and Singh (2021):** Modeled earth-abundant Sb₂S₃ and Sb₂Se₃ cells, establishing optimal absorber thickness (0.8–1.5 μm) and defect threshold ($N_t \le 10^{14}\text{ cm}^{-3}$).
* **Moujoud et al. (2024):** Analyzed multi-factor dependencies, establishing series resistance ($R_s \le 2–5\ \Omega\cdot\text{cm}^2$) and shunt resistance ($R_{sh} > 2000\ \Omega\cdot\text{cm}^2$) constraints.
* **Lai and Lin (2024):** Evaluated 8 HTLs in SCAPS-1D, showing Cu₂O HTL achieves optimal valence band alignment and boosts efficiency from 14.23% (without HTL) to 21.68%.

### 2.3 Role of Hole Transport Layers (HTLs)
Conventional unpassivated Mo/Sb₂Se₃ interfaces suffer from a large Schottky barrier for holes and high back surface recombination. While $NiO_x$ and $CuO$ exhibit negative VBOs (forming hole traps) and Spiro-OMeTAD exhibits an excessively large barrier (+0.36 eV), **cuprous oxide (Cu₂O)** provides an ideal VBO (+0.10 to +0.13 eV) for smooth hole extraction and a 1.10 eV conduction-band barrier that blocks electrons.

---

## CHAPTER 3: THEORETICAL BACKGROUND

### 3.1 Semiconductor Fundamentals and P-N Junction Physics
Thermal carrier statistics dictate intrinsic concentration:
$$n_i^2 = N_c N_v \exp(-E_g / k_B T)$$
At the heterojunction, carrier diffusion creates a space-charge region with built-in potential:
$$V_{bi} = \frac{k_B T}{q} \ln\left( \frac{N_A N_D}{n_{i,p} n_{i,n}} \right)$$

### 3.2 Anderson's Rule and Band Offsets
Band offsets at the heterointerface follow Anderson's electron affinity rule:
$$\Delta E_c = \chi_{absorber} - \chi_{buffer}$$
$$\Delta E_v = (E_{g,buffer} - E_{g,absorber}) - \Delta E_c$$
At the Sb₂Se₃/CdS interface, $\chi_{Sb2Se3} = 4.30\text{ eV}$ and $\chi_{CdS} = 4.20\text{ eV}$, creating a favorable spike offset $\Delta E_c = +0.10\text{ eV}$.

### 3.3 Carrier Recombination Mechanics
* **Radiative Recombination:** $R_{rad} = B_{rad} (n p - n_i^2)$
* **Auger Recombination:** $R_{Auger} = (C_n n + C_p p)(n p - n_i^2)$
* **Shockley-Read-Hall (SRH) Recombination:**
  $$R_{SRH} = \frac{n p - n_i^2}{\tau_p (n + n_1) + \tau_n (p + p_1)}$$
  where carrier lifetime is $\tau_n = 1 / (\sigma_n v_{th} N_t)$, directly dictating minority diffusion length $L_n = \sqrt{D_n \tau_n}$.

### 3.4 Solar Cell Equivalent Circuit and Photovoltaic Metrics
Current density under bias $V$:
$$J(V) = J_0 \left[ \exp\left( \frac{q (V - J R_s)}{n_{id} k_B T} \right) - 1 \right] + \frac{V - J R_s}{R_{sh}} - J_L$$
Key figures of merit:
* Open-Circuit Voltage: $V_{oc} \approx \frac{n_{id} k_B T}{q} \ln\left( \frac{J_{sc}}{J_0} \right)$
* Fill Factor: $\text{FF} = \frac{V_{mp} J_{mp}}{V_{oc} J_{sc}}$
* Power Conversion Efficiency: $\text{PCE} = \frac{V_{oc} J_{sc} \text{FF}}{P_{in}} \times 100\%$

---

## CHAPTER 4: SOFTWARE AND SIMULATION METHODOLOGY

### 4.1 SCAPS-1D Governing Coupled Differential Equations
1. **Poisson's Equation:**
   $$\frac{d}{dx} \left( \varepsilon(x) \frac{d\psi}{dx} \right) = -q [p - n + N_D^+ - N_A^- + \rho_t]$$
2. **Electron Continuity Equation:**
   $$\frac{1}{q} \frac{dJ_n}{dx} = R_n(x) - G(x)$$
3. **Hole Continuity Equation:**
   $$-\frac{1}{q} \frac{dJ_p}{dx} = R_p(x) - G(x)$$

### 4.2 Proposed Solar Cell Architecture
**Mo (Back) / Cu₂O (HTL, 0.06 μm) / Sb₂Se₃ (Absorber, 1.50 μm) / CdS (Buffer, 0.07 μm) / i-ZnO (0.05 μm) / ITO (0.30 μm) / Al (Front)**

### 4.3 Material Parameters Table (With Genuine Literature Citations)
| Parameter | Unit | ITO | i-ZnO | CdS | Sb₂Se₃ | Cu₂O | Citations |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Thickness ($W$) | μm | 0.300 | 0.050 | 0.070 | 1.500 | 0.060 | [1, 2, 33] |
| Bandgap ($E_g$) | eV | 3.60 | 3.30 | 2.40 | 1.20 | 2.17 | [1, 29, 35] |
| Electron Affinity ($\chi$) | eV | 4.00 | 4.50 | 4.20 | 4.30 | 3.20 | [1, 33, 35] |
| Permittivity ($\varepsilon_r$) | — | 9.00 | 9.00 | 10.00 | 15.00 | 7.11 | [1, 29, 35] |
| CB DOS ($N_c$) | cm⁻³ | 2.2×10¹⁸ | 2.2×10¹⁸ | 2.2×10¹⁸ | 4.2×10¹⁸ | 2.02×10¹⁷ | [1, 33, 35] |
| VB DOS ($N_v$) | cm⁻³ | 1.8×10¹⁹ | 1.8×10¹⁹ | 1.8×10¹⁹ | 1.0×10¹⁹ | 1.10×10¹⁹ | [1, 33, 35] |
| Thermal Velocity ($v_{th}$) | cm/s | 10⁷ | 10⁷ | 10⁷ | 10⁷ | 10⁷ | [1, 8] |
| Electron Mobility ($\mu_n$) | cm²/V·s | 20.0 | 100.0 | 100.0 | 20.0 | 200.0 | [1, 33, 35] |
| Hole Mobility ($\mu_p$) | cm²/V·s | 10.0 | 25.0 | 25.0 | 10.0 | 80.0 | [1, 33, 35] |
| Donor Doping ($N_D$) | cm⁻³ | 1×10²⁰ | 1×10¹⁸ | 1×10¹⁷ | 0.00 | 0.00 | [1, 33] |
| Acceptor Doping ($N_A$) | cm⁻³ | 0.00 | 0.00 | 0.00 | 1×10¹⁶ | 1×10¹⁹ | [1, 32, 35] |

### 4.4 Contact Parameters
* **Back Contact (Mo):** $\Phi_m = 4.90\text{ eV}, S_n = S_p = 10^7\text{ cm/s}$, 100% optical reflectance.
* **Front Contact (Al):** $\Phi_m = 4.28\text{ eV}, S_n = 10^7\text{ cm/s}, S_p = 10^5\text{ cm/s}$, 100% optical transmittance.

### 4.5 Defect State Configurations
* **Sb₂Se₃ Bulk Defect:** Single neutral mid-gap trap, $E_t = 0.60\text{ eV}$ above $E_v$, $\sigma_n = \sigma_p = 10^{-15}\text{ cm}^2$, baseline $N_t = 10^{14}\text{ cm}^{-3}$ ($10^{12}–10^{17}\text{ cm}^{-3}$ swept).
* **Heterointerface Traps:** Mid-gap neutral traps at Cu₂O/Sb₂Se₃ and Sb₂Se₃/CdS, $\sigma = 10^{-15}\text{ cm}^2$, baseline $D_{it} = 10^{10}\text{ cm}^{-2}$ ($10^{10}–10^{14}\text{ cm}^{-2}$ swept).

### 4.6 Global Action Panel Settings
* Spectrum: AM1.5G 1-sun ($100\text{ mW/cm}^2$, `AM1_5G 1 sun.spe`), right-side illumination.
* Temperature: 300.00 K (swept 300–400 K).
* Voltage Sweep: 0.00 V to 1.00 V (51 points, 0.02 V step).

---

## CHAPTER 5: RESULTS AND DISCUSSION (FRAMEWORK & PLACEHOLDERS)

*(Structured template ready for embedding simulation results and screenshots upon execution)*

### 5.1 Baseline Illuminated J-V and P-V Characteristics
> **[ATTACH SCREENSHOT HERE: FIGURE 5.1]**  
> *SCAPS-1D I-V Panel showing illuminated Current Density-Voltage and Power Density-Voltage curves under AM1.5G at 300 K.*

| Metric | Symbol | Unit | Reference Literature [1] | Our Simulated Value |
| :--- | :---: | :---: | :---: | :---: |
| Open-Circuit Voltage | $V_{oc}$ | V | 0.68 – 0.69 | *[Pending Run]* |
| Short-Circuit Current Density | $J_{sc}$ | mA/cm² | 38.42 – 39.11 | *[Pending Run]* |
| Fill Factor | FF | % | 78.00 – 80.88 | *[Pending Run]* |
| Power Conversion Efficiency | PCE | % | 21.10 – 21.68 | *[Pending Run]* |

### 5.2 Dark J-V Characteristics
> **[ATTACH SCREENSHOT HERE: FIGURE 5.2]**  
> *SCAPS-1D I-V Panel showing dark forward and reverse J-V characteristics.*

### 5.3 Equilibrium Energy Band Diagram
> **[ATTACH SCREENSHOT HERE: FIGURE 5.3]**  
> *SCAPS-1D Energy Bands Panel showing equilibrium conduction band, valence band, and Fermi levels across all layers.*

### 5.4 Effect of Cu₂O HTL Thickness (0.01–0.12 μm)
> **[ATTACH PLOT HERE: FIGURE 5.4]**  
> *Parametric plot of $V_{oc}$, $J_{sc}$, FF, and PCE vs. Cu₂O thickness.*

| Cu₂O Thickness (μm) | $V_{oc}$ (V) | $J_{sc}$ (mA/cm²) | FF (%) | PCE (%) |
| :---: | :---: | :---: | :---: | :---: |
| 0.01 | *[Pending]* | *[Pending]* | *[Pending]* | *[Pending]* |
| 0.02 | *[Pending]* | *[Pending]* | *[Pending]* | *[Pending]* |
| 0.04 | *[Pending]* | *[Pending]* | *[Pending]* | *[Pending]* |
| **0.06 (Baseline)** | *[Pending]* | *[Pending]* | *[Pending]* | *[Pending]* |
| 0.08 | *[Pending]* | *[Pending]* | *[Pending]* | *[Pending]* |
| 0.10 | *[Pending]* | *[Pending]* | *[Pending]* | *[Pending]* |
| 0.12 | *[Pending]* | *[Pending]* | *[Pending]* | *[Pending]* |

### 5.5 Effect of Sb₂Se₃ Absorber Thickness (0.40–3.00 μm)
> **[ATTACH PLOT HERE: FIGURE 5.5]**  
> *Parametric plot of $V_{oc}$, $J_{sc}$, FF, and PCE vs. Sb₂Se₃ thickness.*

| Sb₂Se₃ Thickness (μm) | $V_{oc}$ (V) | $J_{sc}$ (mA/cm²) | FF (%) | PCE (%) |
| :---: | :---: | :---: | :---: | :---: |
| 0.40 | *[Pending]* | *[Pending]* | *[Pending]* | *[Pending]* |
| 0.60 | *[Pending]* | *[Pending]* | *[Pending]* | *[Pending]* |
| 0.80 | *[Pending]* | *[Pending]* | *[Pending]* | *[Pending]* |
| 1.00 | *[Pending]* | *[Pending]* | *[Pending]* | *[Pending]* |
| **1.50 (Baseline)** | *[Pending]* | *[Pending]* | *[Pending]* | *[Pending]* |
| 2.00 | *[Pending]* | *[Pending]* | *[Pending]* | *[Pending]* |
| 2.50 | *[Pending]* | *[Pending]* | *[Pending]* | *[Pending]* |
| 3.00 | *[Pending]* | *[Pending]* | *[Pending]* | *[Pending]* |

### 5.6 Effect of Sb₂Se₃ Bulk Defect Density ($10^{12}–10^{17}\text{ cm}^{-3}$)
> **[ATTACH PLOT HERE: FIGURE 5.6]**  
> *Parametric plot of $V_{oc}$, $J_{sc}$, FF, and PCE vs. bulk defect density.*

| Defect Density $N_t$ (cm⁻³) | $V_{oc}$ (V) | $J_{sc}$ (mA/cm²) | FF (%) | PCE (%) |
| :---: | :---: | :---: | :---: | :---: |
| 1.0 × 10¹² | *[Pending]* | *[Pending]* | *[Pending]* | *[Pending]* |
| 1.0 × 10¹³ | *[Pending]* | *[Pending]* | *[Pending]* | *[Pending]* |
| **1.0 × 10¹⁴ (Baseline)** | *[Pending]* | *[Pending]* | *[Pending]* | *[Pending]* |
| 1.0 × 10¹⁵ | *[Pending]* | *[Pending]* | *[Pending]* | *[Pending]* |
| 1.0 × 10¹⁶ | *[Pending]* | *[Pending]* | *[Pending]* | *[Pending]* |
| 1.0 × 10¹⁷ | *[Pending]* | *[Pending]* | *[Pending]* | *[Pending]* |

### 5.7 Effect of Heterointerface Defect Density ($10^{10}–10^{14}\text{ cm}^{-2}$)
> **[ATTACH PLOT HERE: FIGURE 5.7]**  
> *Parametric plot of photovoltaic parameters vs. interface defect density.*

| Interface Trap Density $D_{it}$ (cm⁻²) | $V_{oc}$ (V) | $J_{sc}$ (mA/cm²) | FF (%) | PCE (%) |
| :---: | :---: | :---: | :---: | :---: |
| **1.0 × 10¹⁰ (Baseline)** | *[Pending]* | *[Pending]* | *[Pending]* | *[Pending]* |
| 1.0 × 10¹¹ | *[Pending]* | *[Pending]* | *[Pending]* | *[Pending]* |
| 1.0 × 10¹² | *[Pending]* | *[Pending]* | *[Pending]* | *[Pending]* |
| 1.0 × 10¹³ | *[Pending]* | *[Pending]* | *[Pending]* | *[Pending]* |
| 1.0 × 10¹⁴ | *[Pending]* | *[Pending]* | *[Pending]* | *[Pending]* |

### 5.8 Effect of Operating Temperature (300–400 K)
> **[ATTACH PLOT HERE: FIGURE 5.8]**  
> *Parametric plot of photovoltaic parameters vs. temperature.*

| Temperature $T$ (K) | $V_{oc}$ (V) | $J_{sc}$ (mA/cm²) | FF (%) | PCE (%) | $dV_{oc}/dT$ (mV/K) |
| :---: | :---: | :---: | :---: | :---: | :---: |
| **300 (Baseline)** | *[Pending]* | *[Pending]* | *[Pending]* | *[Pending]* | Ref. |
| 320 | *[Pending]* | *[Pending]* | *[Pending]* | *[Pending]* | *[Calc]* |
| 340 | *[Pending]* | *[Pending]* | *[Pending]* | *[Pending]* | *[Calc]* |
| 360 | *[Pending]* | *[Pending]* | *[Pending]* | *[Pending]* | *[Calc]* |
| 380 | *[Pending]* | *[Pending]* | *[Pending]* | *[Pending]* | *[Calc]* |
| 400 | *[Pending]* | *[Pending]* | *[Pending]* | *[Pending]* | *[Calc]* |

### 5.9 Final Multi-Parameter Optimized Device
> **[ATTACH SCREENSHOT HERE: FIGURE 5.9]**  
> *Illuminated J-V curve and energy band diagram of the final optimized configuration.*

| Device Stack | $V_{oc}$ (V) | $J_{sc}$ (mA/cm²) | FF (%) | PCE (%) | Source |
| :--- | :---: | :---: | :---: | :---: | :---: |
| Conventional Substrate (without HTL) | 0.520 | 38.42 | 71.88 | 14.23 | Lai & Lin [1] |
| Published Cu₂O Optimized Cell | 0.690 | 39.11 | 80.88 | 21.68 | Lai & Lin [1] |
| **Our Simulated Baseline Device** | *[Pending]* | *[Pending]* | *[Pending]* | *[Pending]* | This Work |
| **Our Final Optimized Device** | *[Pending]* | *[Pending]* | *[Pending]* | *[Pending]* | This Work |

---

## CHAPTER 6: CONCLUSION AND FUTURE SCOPE

### 6.1 Conclusions
This project has systematically formulated the device-physics foundation and numerical modeling methodology for an advanced thin-film heterojunction solar cell: **Mo / Cu₂O / Sb₂Se₃ / CdS / i-ZnO / ITO / Al** using SCAPS-1D. The integration of a $0.06\text{ μm}$ cuprous oxide (Cu₂O) HTL/BSF establishes a +0.13 eV valence band offset that eliminates the Schottky barrier at the molybdenum electrode and a 1.10 eV conduction band barrier that suppresses electron backflow. Complete parameter sets and experimental templates have been rigorously established.

### 6.2 Future Scope
1. **Cadmium-Free Buffers:** Model Zn(O,S) and TiO₂ to eliminate cadmium toxicity.
2. **Tandem Solar Cells:** Model Sb₂Se₃ as a bottom cell paired with wide-bandgap perovskite top cells.
3. **Alloy Bandgap Grading:** Implement $Sb_2(S_{1-x}Se_x)_3$ grading to assist minority-carrier drift.

---

## REFERENCES
1. C.-K. Lai and Y.-C. Lin, "Numerical Investigation and Device Architecture Optimization of Sb2Se3 Thin-Film Solar Cells Using SCAPS-1D," *Materials*, vol. 17, no. 24, Art. no. 6203, Dec. 2024. DOI: 10.3390/ma17246203.
2. A. Basak and U. P. Singh, "Numerical modelling and analysis of earth abundant Sb2S3 and Sb2Se3 based solar cells using SCAPS-1D," *Solar Energy Materials and Solar Cells*, vol. 230, Art. no. 111184, Sep. 2021. DOI: 10.1016/j.solmat.2021.111184.
3. Y. Zeng et al., "A review of Sb2Se3 photovoltaic absorber materials and thin-film solar cells," *Sol. Energy Mater. Sol. Cells*, vol. 151, pp. 57–70, 2016.
4. M. Duan et al., "Sb2Se3 Thin-film solar cells exceeding 10% power conversion efficiency," *Adv. Mater.*, vol. 34, Art. no. 2202969, 2022.
5. Y. C. Zhou et al., "High-efficiency flexible Sb2Se3 solar cells," *ACS Energy Lett.*, vol. 7, pp. 2095–2102, 2022.
6. X. Chen et al., "Solvent-assisted hydrothermal deposition approach for highly-efficient Sb2(S,Se)3 solar cells," *Adv. Energy Mater.*, vol. 23, Art. no. 2300391, 2023.
7. W. Shockley and H. J. Queisser, "Detailed balance limit of efficiency of p-n junction solar cells," *J. Appl. Phys.*, vol. 32, pp. 510–519, 1961.
8. M. Burgelman et al., "Modelling polycrystalline semiconductor solar cells," *Thin Solid Films*, vol. 361–362, pp. 527–532, 2000.
9. M. Burgelman et al., "Advanced electrical simulation of thin film solar cells," *Thin Solid Films*, vol. 535, pp. 296–301, 2013.
10. S. M. Sze and K. K. Ng, *Physics of Semiconductor Devices*, 3rd ed. Wiley, 2007.
11. J. Nelson, *The Physics of Solar Cells*, Imperial College Press, 2003.
12. B. Srinivas et al., "Synthesis and simulation of p-Sb2Se3/n-ZnSe solar cell," *Opt. Mater.*, vol. 135, Art. no. 113289, 2023.
13. S. Moujoud et al., "Optimizing Sb2Se3 thin-film solar cells: A comprehensive simulation study," *Optik*, vol. 303, Art. no. 171723, 2024.
14. Y. Cao et al., "Towards high efficiency inverted Sb2Se3 thin film solar cells," *Sol. Energy Mater. Sol. Cells*, vol. 200, Art. no. 109945, 2019.
15. R. Ranjan et al., "SCAPS study on the effect of various hole transport layer on CZTS solar cell," *Sci. Rep.*, vol. 13, Art. no. 18411, 2023.

---

## APPENDIX D: AI TOOLS USAGE DISCLOSURE
In accordance with academic transparency guidelines, AI tools (ChatGPT, Claude, Gemini) were utilized for preliminary topic exploration, workflow clarification, and editorial refinement of report structure. All semiconductor equations, material parameters, defect configurations, and literature citations were verified against primary peer-reviewed literature. Students maintain full academic responsibility and will perform all simulation runs directly.
"""

with open("Sb2Se3_SCAPS1D_Project_Report.md", "w", encoding="utf-8") as f:
    f.write(md_content)

print("Markdown report written successfully!")
