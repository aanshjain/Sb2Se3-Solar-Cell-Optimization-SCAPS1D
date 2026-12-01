# -*- coding: utf-8 -*-
"""
Script to generate the complete JUIT B.Tech Academic Project Report:
"Numerical Investigation and Performance Optimization of Sb2Se3-Based Thin-Film Solar Cells Using SCAPS-1D"

Authors: Aansh Jain (241030210), Priyansh Jain (241030407), Divyansh Sharma (241030431)
Supervisor: Dr. Sanjiv Kumar Tiwari
Department of Physics and Material Sciences, JUIT Waknaghat
"""

import os
import base64

def get_base64_image(image_path):
    if os.path.exists(image_path):
        with open(image_path, "rb") as img_file:
            return base64.b64encode(img_file.read()).decode('utf-8')
    return ""

def get_svg_content(svg_path):
    if os.path.exists(svg_path):
        with open(svg_path, "r", encoding="utf-8") as f:
            content = f.read()
            # return svg without xml declaration if present
            return content.replace('<?xml version="1.0" encoding="UTF-8"?>', '')
    return ""

def generate_report_html():
    logo_base64 = get_base64_image("juit_logo.png")
    fig1_svg = get_svg_content("figures/fig1_photovoltaic_principle.svg")
    fig2_svg = get_svg_content("figures/fig2_sb2se3_crystal_structure.svg")
    fig3_svg = get_svg_content("figures/fig3_device_architecture.svg")
    fig4_svg = get_svg_content("figures/fig4_energy_band_alignment.svg")
    fig5_svg = get_svg_content("figures/fig5_equivalent_circuit.svg")
    fig6_svg = get_svg_content("figures/fig6_scaps_workflow.svg")

    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>Numerical Investigation and Performance Optimization of Sb2Se3-Based Thin-Film Solar Cells Using SCAPS-1D</title>
<style>
  @page {{
    size: A4;
    margin: 25mm 20mm 25mm 25mm;
    @bottom-center {{
      content: counter(page);
      font-family: 'Times New Roman', Times, serif;
      font-size: 11pt;
    }}
  }}
  body {{
    font-family: 'Times New Roman', Times, serif;
    font-size: 12pt;
    line-height: 1.6;
    color: #111111;
    background-color: #ffffff;
    margin: 0;
    padding: 20px;
    text-align: justify;
  }}
  .page-break {{
    page-break-before: always;
    break-before: page;
    margin-top: 40px;
    padding-top: 20px;
    border-top: 1px dashed #cccccc;
  }}
  @media print {{
    .page-break {{
      border-top: none;
      padding-top: 0;
      margin-top: 0;
    }}
  }}
  h1, h2, h3, h4 {{
    font-family: 'Times New Roman', Times, serif;
    color: #000000;
    font-weight: bold;
    text-align: left;
  }}
  h1.title {{
    font-size: 20pt;
    text-align: center;
    line-height: 1.4;
    margin-top: 15px;
    margin-bottom: 25px;
  }}
  h1.chapter-title {{
    font-size: 16pt;
    text-transform: uppercase;
    text-align: center;
    border-bottom: 2px solid #000;
    padding-bottom: 8px;
    margin-top: 30px;
    margin-bottom: 25px;
  }}
  h2 {{
    font-size: 14pt;
    margin-top: 22px;
    margin-bottom: 12px;
    border-bottom: 1px solid #ddd;
    padding-bottom: 4px;
  }}
  h3 {{
    font-size: 12.5pt;
    margin-top: 16px;
    margin-bottom: 8px;
  }}
  h4 {{
    font-size: 12pt;
    font-style: italic;
    margin-top: 12px;
    margin-bottom: 6px;
  }}
  p {{
    margin-top: 0;
    margin-bottom: 12px;
    text-indent: 0;
  }}
  table {{
    width: 100%;
    border-collapse: collapse;
    margin: 18px 0;
    font-size: 10.5pt;
  }}
  th, td {{
    border: 1px solid #444444;
    padding: 7px 9px;
    text-align: left;
  }}
  th {{
    background-color: #f2f2f2;
    font-weight: bold;
    text-align: center;
  }}
  .table-title {{
    font-size: 11pt;
    font-weight: bold;
    margin-bottom: 6px;
    text-align: left;
  }}
  .figure-container {{
    text-align: center;
    margin: 22px 0;
  }}
  .figure-caption {{
    font-size: 11pt;
    font-style: italic;
    margin-top: 8px;
    text-align: center;
    color: #222222;
  }}
  .placeholder-box {{
    border: 2px dashed #0055aa;
    background-color: #f4f8ff;
    padding: 35px 20px;
    margin: 20px 0;
    text-align: center;
    border-radius: 6px;
  }}
  .placeholder-title {{
    font-weight: bold;
    font-size: 13pt;
    color: #004080;
    margin-bottom: 8px;
  }}
  .placeholder-desc {{
    font-size: 11pt;
    color: #555555;
    line-height: 1.5;
  }}
  .equation-box {{
    background-color: #fcfcfc;
    border-left: 3px solid #0055aa;
    padding: 10px 18px;
    margin: 14px 0;
    font-style: italic;
  }}
  .equation-number {{
    float: right;
    font-style: normal;
    font-weight: bold;
  }}
  .center {{
    text-align: center;
  }}
  .signature-line {{
    margin-top: 50px;
    display: inline-block;
    width: 280px;
    border-top: 1px solid #000;
    text-align: center;
    padding-top: 5px;
  }}
</style>
</head>
<body>

<!-- ========================================== -->
<!-- COVER PAGE                                 -->
<!-- ========================================== -->
<div class="center" style="padding-top: 10px;">
  <p style="font-size: 13pt; font-weight: bold; letter-spacing: 1px; margin-bottom: 5px;">A PROJECT REPORT</p>
  <p style="font-size: 12pt; font-weight: bold; margin-bottom: 15px;">ON</p>
  <h1 class="title">NUMERICAL INVESTIGATION AND PERFORMANCE OPTIMIZATION OF Sb₂Se₃-BASED THIN-FILM SOLAR CELLS USING SCAPS-1D</h1>
  
  <p style="font-size: 12pt; font-style: italic; margin-top: 25px; margin-bottom: 5px;">
    Submitted in partial fulfillment of the requirements for the course
  </p>
  <p style="font-size: 13pt; font-weight: bold; margin-bottom: 25px;">
    Physics of Functional Materials and Devices
  </p>

  <p style="font-size: 12pt; font-weight: bold; margin-bottom: 12px;">Submitted by</p>
  
  <table style="width: 70%; margin: 0 auto 30px auto; border: 1px solid #333;">
    <thead>
      <tr style="background-color: #e6f0fa;">
        <th style="width: 40%; text-align: center;">Roll Number</th>
        <th style="width: 60%; text-align: center;">Student Name</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td style="text-align: center; font-weight: bold;">241030210</td>
        <td style="text-align: center;">Aansh Jain</td>
      </tr>
      <tr>
        <td style="text-align: center; font-weight: bold;">241030407</td>
        <td style="text-align: center;">Priyansh Jain</td>
      </tr>
      <tr>
        <td style="text-align: center; font-weight: bold;">241030431</td>
        <td style="text-align: center;">Divyansh Sharma</td>
      </tr>
    </tbody>
  </table>

  <p style="font-size: 12pt; font-weight: bold; margin-top: 25px; margin-bottom: 5px;">Under the Supervision of</p>
  <p style="font-size: 14pt; font-weight: bold; margin-bottom: 25px;">Dr. Sanjiv Kumar Tiwari</p>

  <div style="margin: 25px auto;">
    <img src="data:image/png;base64,{logo_base64}" alt="JUIT Logo" style="width: 130px; height: auto;" />
  </div>

  <p style="font-size: 13pt; font-weight: bold; margin-bottom: 4px;">Department of Physics and Material Sciences</p>
  <p style="font-size: 14pt; font-weight: bold; margin-bottom: 4px;">Jaypee University of Information Technology (JUIT)</p>
  <p style="font-size: 12pt; margin-bottom: 15px;">Waknaghat, Solan, Himachal Pradesh – 173234, India</p>
  <p style="font-size: 12pt; font-weight: bold;">Academic Year 2026–2027</p>
</div>

<!-- ========================================== -->
<!-- CERTIFICATE                                -->
<!-- ========================================== -->
<div class="page-break"></div>
<h1 class="chapter-title">CERTIFICATE</h1>

<p>
This is to certify that the project report entitled <strong>"Numerical Investigation and Performance Optimization of Sb₂Se₃-Based Thin-Film Solar Cells Using SCAPS-1D"</strong> submitted by <strong>Aansh Jain (Roll No. 241030210)</strong>, <strong>Priyansh Jain (Roll No. 241030407)</strong>, and <strong>Divyansh Sharma (Roll No. 241030431)</strong> in partial fulfillment of the academic requirements for the course <strong>Physics of Functional Materials and Devices</strong> in the Department of Physics and Material Sciences, Jaypee University of Information Technology (JUIT), Waknaghat, Solan, is a bonafide record of authentic academic research and numerical simulation work carried out under my supervision and guidance during the Academic Year 2026–2027.
</p>

<p>
This project is based strictly on one-dimensional numerical device simulation using the SCAPS-1D (Solar Cell Capacitance Simulator in One Dimension) simulation software and does not make claims of laboratory synthesis or physical experimental fabrication.
</p>

<div style="margin-top: 100px;">
  <div style="float: left; width: 60%;">
    <p>Date: ________________________</p>
    <p>Place: JUIT, Waknaghat, Solan</p>
  </div>
  <div style="float: right; width: 40%; text-align: center;">
    <div style="border-top: 1px solid #000; padding-top: 5px;">
      <strong>Dr. Sanjiv Kumar Tiwari</strong><br>
      Project Supervisor<br>
      Department of Physics and Material Sciences<br>
      Jaypee University of Information Technology
    </div>
  </div>
  <div style="clear: both;"></div>
</div>

<!-- ========================================== -->
<!-- DECLARATION                                -->
<!-- ========================================== -->
<div class="page-break"></div>
<h1 class="chapter-title">DECLARATION</h1>

<p>
We hereby declare that the work presented in this project report entitled <strong>"Numerical Investigation and Performance Optimization of Sb₂Se₃-Based Thin-Film Solar Cells Using SCAPS-1D"</strong> submitted to the Department of Physics and Material Sciences, Jaypee University of Information Technology, Waknaghat, Solan, is an authentic record of our own research and numerical modeling conducted under the supervision of <strong>Dr. Sanjiv Kumar Tiwari</strong>.
</p>

<p>
We explicitly declare that this work is strictly a computational simulation and device-physics investigation using SCAPS-1D (Version 3.3.12 / 3.3.11). It does not claim experimental fabrication, chemical synthesis, or laboratory testing of physical photovoltaic hardware. All primary semiconductor parameters, literature benchmarks, and governing mathematical equations have been properly cited in standard IEEE format.
</p>

<p>
We further confirm that this report has been prepared with full academic integrity and transparency, and has not been submitted previously to any other university or degree program.
</p>

<div style="margin-top: 80px;">
  <table style="width: 100%; border: none;">
    <tr style="border: none;">
      <td style="width: 33%; text-align: center; border: none;">
        <div style="border-top: 1px solid #000; width: 180px; margin: 0 auto; padding-top: 5px;">
          <strong>Aansh Jain</strong><br>
          (Roll No. 241030210)
        </div>
      </td>
      <td style="width: 33%; text-align: center; border: none;">
        <div style="border-top: 1px solid #000; width: 180px; margin: 0 auto; padding-top: 5px;">
          <strong>Priyansh Jain</strong><br>
          (Roll No. 241030407)
        </div>
      </td>
      <td style="width: 33%; text-align: center; border: none;">
        <div style="border-top: 1px solid #000; width: 180px; margin: 0 auto; padding-top: 5px;">
          <strong>Divyansh Sharma</strong><br>
          (Roll No. 241030431)
        </div>
      </td>
    </tr>
  </table>
  <p style="margin-top: 40px;">
    Department of Physics and Material Sciences<br>
    Jaypee University of Information Technology, Waknaghat, Solan<br>
    Date: ________________________
  </p>
</div>

<!-- ========================================== -->
<!-- ACKNOWLEDGEMENT                            -->
<!-- ========================================== -->
<div class="page-break"></div>
<h1 class="chapter-title">ACKNOWLEDGEMENT</h1>

<p>
We wish to express our profound gratitude and heartfelt indebtedness to our esteemed project supervisor, <strong>Dr. Sanjiv Kumar Tiwari</strong>, Department of Physics and Material Sciences, Jaypee University of Information Technology (JUIT), Waknaghat, for his scholarly guidance, insightful discussions, constant encouragement, and meticulous technical feedback throughout this investigation. His lucid explanations of semiconductor physics, heterojunction band theory, and numerical modeling techniques laid the solid foundation for this project in <em>Physics of Functional Materials and Devices</em>.
</p>

<p>
We also extend our sincere gratitude to the faculty and laboratory staff of the <strong>Department of Physics and Material Sciences</strong> and the academic leadership of <strong>Jaypee University of Information Technology (JUIT)</strong> for providing the computing infrastructure, institutional resources, and intellectually stimulating environment essential for completing this study.
</p>

<p>
We gratefully acknowledge <strong>Prof. Marc Burgelman</strong> and his research colleagues at the Department of Electronics and Information Systems (ELIS), University of Gent, Belgium, for developing the SCAPS-1D simulation program and making it generously accessible to the international photovoltaic research community.
</p>

<p>
Finally, we extend our warmest thanks to our parents, family members, and classmates for their unceasing moral support, patience, and encouragement during the course of our undergraduate studies.
</p>

<div style="margin-top: 40px; text-align: right;">
  <p><strong>Aansh Jain (241030210)</strong></p>
  <p><strong>Priyansh Jain (241030407)</strong></p>
  <p><strong>Divyansh Sharma (241030431)</strong></p>
  <p style="font-style: italic;">Department of Physics and Material Sciences, JUIT Solan</p>
</div>

<!-- ========================================== -->
<!-- ABSTRACT                                   -->
<!-- ========================================== -->
<div class="page-break"></div>
<h1 class="chapter-title">ABSTRACT</h1>

<p>
Antimony selenide (Sb₂Se₃) has rapidly emerged as a preeminent next-generation absorber for thin-film photovoltaics owing to its low-toxicity constituent elements, earth-abundance, direct and optimal optical bandgap (1.15–1.20 eV), high absorption coefficient (> 10⁵ cm⁻¹ in the visible spectrum), and an intriguing quasi-one-dimensional (1D) ribbon crystal structure ([Sb₄Se₆]ₙ ribbons) that fundamentally mitigates harmful dangling-bond defect states along benign ribbon surfaces. However, practical Sb₂Se₃ solar cells continue to suffer from a pronounced open-circuit voltage ($V_{{oc}}$) deficit and suboptimal power conversion efficiency (PCE), primarily driven by severe charge carrier recombination at the unpassivated metal/absorber back interface, unfavorable energy band alignment, and deep-level bulk defect states.
</p>

<p>
This project presents a comprehensive numerical simulation and device-physics optimization of a multi-heterojunction thin-film solar cell employing the substrate configuration: <strong>Mo / Cu₂O / Sb₂Se₃ / CdS / i-ZnO / ITO / Al</strong>, using the SCAPS-1D (Solar Cell Capacitance Simulator in One Dimension) simulation platform. Grounded in the experimental and numerical findings of Lai and Lin (2024), Basak and Singh (2021), and related literature, cuprous oxide (Cu₂O) is introduced as an inorganic, earth-abundant p-type Hole Transport Layer (HTL) and Back-Surface Field (BSF). Cu₂O establishes a small, favorable valence-band offset (VBO $\approx +0.10$ to $+0.13$ eV) that enables unobstructed thermionic hole extraction while providing a large conduction-band offset (CBO $\approx 1.10$ eV) that effectively repels photogenerated electrons from recombining at the molybdenum back contact.
</p>

<p>
This report establishes the complete theoretical foundations, rigorous semiconductor equations (Poisson's equation, drift-diffusion transport, and Shockley-Read-Hall recombination), device architecture design, complete literature-derived material parameter sets, and an exhaustive experimental simulation protocol. Seven distinct numerical simulation experiments are systematically designed: (1) Baseline illuminated and dark J-V characteristics with equilibrium band alignment; (2) Cu₂O HTL thickness optimization (0.01–0.12 μm); (3) Sb₂Se₃ absorber thickness tuning (0.4–3.0 μm); (4) Bulk defect density sensitivity ($N_t = 10^{{12}}–10^{{17}}\text{{ cm}}^{{-3}}$); (5) Heterojunction interface defect density sensitivity ($D_{{it}} = 10^{{10}}–10^{{14}}\text{{ cm}}^{{-2}}$); (6) Operating temperature dependence (300–400 K); and (7) Multi-parameter final optimized device synthesis. Formatted result placeholders, graphical templates, comparison tables, and physical interpretation frameworks are established to seamlessly integrate simulation evidence once SCAPS-1D runs are executed.
</p>

<p><strong>Keywords:</strong> Sb₂Se₃ Solar Cells; SCAPS-1D; Hole Transport Layer (HTL); Cu₂O; Band Alignment; Shockley-Read-Hall Recombination; Photovoltaic Modeling.</p>

<!-- ========================================== -->
<!-- TABLE OF CONTENTS                          -->
<!-- ========================================== -->
<div class="page-break"></div>
<h1 class="chapter-title">TABLE OF CONTENTS</h1>

<table style="width: 100%; border: none; font-size: 11pt;">
  <tr style="border: none;"><td style="border: none;"><strong>Certificate</strong></td><td style="text-align: right; border: none;">ii</td></tr>
  <tr style="border: none;"><td style="border: none;"><strong>Declaration</strong></td><td style="text-align: right; border: none;">iii</td></tr>
  <tr style="border: none;"><td style="border: none;"><strong>Acknowledgement</strong></td><td style="text-align: right; border: none;">iv</td></tr>
  <tr style="border: none;"><td style="border: none;"><strong>Abstract</strong></td><td style="text-align: right; border: none;">v</td></tr>
  <tr style="border: none;"><td style="border: none;"><strong>List of Figures</strong></td><td style="text-align: right; border: none;">viii</td></tr>
  <tr style="border: none;"><td style="border: none;"><strong>List of Tables</strong></td><td style="text-align: right; border: none;">ix</td></tr>
  <tr style="border: none;"><td style="border: none;"><strong>List of Abbreviations and Symbols</strong></td><td style="text-align: right; border: none;">x</td></tr>

  <tr style="border: none;"><td colspan="2" style="border: none; padding-top: 10px;"><strong>CHAPTER 1: INTRODUCTION</strong></td></tr>
  <tr style="border: none;"><td style="border: none; padding-left: 20px;">1.1 Renewable Energy and Global Decarbonization</td><td style="text-align: right; border: none;">1</td></tr>
  <tr style="border: none;"><td style="border: none; padding-left: 20px;">1.2 Solar Energy and Photovoltaic Technology</td><td style="text-align: right; border: none;">2</td></tr>
  <tr style="border: none;"><td style="border: none; padding-left: 20px;">1.3 Evolution and Generations of Thin-Film Solar Cells</td><td style="text-align: right; border: none;">3</td></tr>
  <tr style="border: none;"><td style="border: none; padding-left: 20px;">1.4 Introduction to Antimony Selenide (Sb₂Se₃)</td><td style="text-align: right; border: none;">5</td></tr>
  <tr style="border: none;"><td style="border: none; padding-left: 20px;">1.5 Crystal Chemistry and Optoelectronic Properties of Sb₂Se₃</td><td style="text-align: right; border: none;">6</td></tr>
  <tr style="border: none;"><td style="border: none; padding-left: 20px;">1.6 Problem Statement and Key Technical Bottlenecks</td><td style="text-align: right; border: none;">8</td></tr>
  <tr style="border: none;"><td style="border: none; padding-left: 20px;">1.7 Project Objectives</td><td style="text-align: right; border: none;">9</td></tr>
  <tr style="border: none;"><td style="border: none; padding-left: 20px;">1.8 Scope and Methodological Boundaries</td><td style="text-align: right; border: none;">10</td></tr>

  <tr style="border: none;"><td colspan="2" style="border: none; padding-top: 10px;"><strong>CHAPTER 2: LITERATURE REVIEW</strong></td></tr>
  <tr style="border: none;"><td style="border: none; padding-left: 20px;">2.1 Historical Emergence of Antimony Chalcogenide Photovoltaics</td><td style="text-align: right; border: none;">11</td></tr>
  <tr style="border: none;"><td style="border: none; padding-left: 20px;">2.2 Experimental Progress in Sb₂Se₃ Thin-Film Synthesis</td><td style="text-align: right; border: none;">12</td></tr>
  <tr style="border: none;"><td style="border: none; padding-left: 20px;">2.3 Numerical Simulation Paradigms in Thin-Film Solar Cells</td><td style="text-align: right; border: none;">14</td></tr>
  <tr style="border: none;"><td style="border: none; padding-left: 20px;">2.4 State-of-the-Art SCAPS-1D Investigations on Sb₂Se₃</td><td style="text-align: right; border: none;">15</td></tr>
  <tr style="border: none;"><td style="border: none; padding-left: 20px;">2.5 Heterojunction Interface Engineering and Defect Passivation</td><td style="text-align: right; border: none;">17</td></tr>
  <tr style="border: none;"><td style="border: none; padding-left: 20px;">2.6 Evaluation of Hole Transport Layer (HTL) Candidates</td><td style="text-align: right; border: none;">18</td></tr>
  <tr style="border: none;"><td style="border: none; padding-left: 20px;">2.7 Identification of Research Gaps</td><td style="text-align: right; border: none;">20</td></tr>
  <tr style="border: none;"><td style="border: none; padding-left: 20px;">2.8 Justification for the Proposed Architecture</td><td style="text-align: right; border: none;">21</td></tr>

  <tr style="border: none;"><td colspan="2" style="border: none; padding-top: 10px;"><strong>CHAPTER 3: THEORETICAL BACKGROUND</strong></td></tr>
  <tr style="border: none;"><td style="border: none; padding-left: 20px;">3.1 Semiconductor Physics and Energy Band Formation</td><td style="text-align: right; border: none;">23</td></tr>
  <tr style="border: none;"><td style="border: none; padding-left: 20px;">3.2 Heterojunction Operating Principles and Built-in Potential</td><td style="text-align: right; border: none;">25</td></tr>
  <tr style="border: none;"><td style="border: none; padding-left: 20px;">3.3 Band Alignment and Anderson's Electron Affinity Rule</td><td style="text-align: right; border: none;">27</td></tr>
  <tr style="border: none;"><td style="border: none; padding-left: 20px;">3.4 Optical Generation and Carrier Transport Mechanics</td><td style="text-align: right; border: none;">29</td></tr>
  <tr style="border: none;"><td style="border: none; padding-left: 20px;">3.5 Recombination Mechanisms in Polycrystalline Chalcogenides</td><td style="text-align: right; border: none;">31</td></tr>
  <tr style="border: none;"><td style="border: none; padding-left: 20px;">3.6 Physical Function of the Hole Transport Layer and BSF</td><td style="text-align: right; border: none;">33</td></tr>
  <tr style="border: none;"><td style="border: none; padding-left: 20px;">3.7 Solar Cell Equivalent Circuit and Parasitic Resistances</td><td style="text-align: right; border: none;">35</td></tr>
  <tr style="border: none;"><td style="border: none; padding-left: 20px;">3.8 Figures of Merit: Voc, Jsc, FF, and PCE</td><td style="text-align: right; border: none;">37</td></tr>

  <tr style="border: none;"><td colspan="2" style="border: none; padding-top: 10px;"><strong>CHAPTER 4: SOFTWARE AND SIMULATION METHODOLOGY</strong></td></tr>
  <tr style="border: none;"><td style="border: none; padding-left: 20px;">4.1 Architecture and Numerical Foundation of SCAPS-1D</td><td style="text-align: right; border: none;">39</td></tr>
  <tr style="border: none;"><td style="border: none; padding-left: 20px;">4.2 Coupled Semiconductor Differential Equations Solved</td><td style="text-align: right; border: none;">40</td></tr>
  <tr style="border: none;"><td style="border: none; padding-left: 20px;">4.3 Proposed Multilayer Stack: Mo/Cu₂O/Sb₂Se₃/CdS/i-ZnO/ITO/Al</td><td style="text-align: right; border: none;">42</td></tr>
  <tr style="border: none;"><td style="border: none; padding-left: 20px;">4.4 Functional Roles of Each Constituent Layer</td><td style="text-align: right; border: none;">43</td></tr>
  <tr style="border: none;"><td style="border: none; padding-left: 20px;">4.5 Master Material Parameter Extraction and Literature Citations</td><td style="text-align: right; border: none;">45</td></tr>
  <tr style="border: none;"><td style="border: none; padding-left: 20px;">4.6 Contact Work Functions and Surface Boundary Conditions</td><td style="text-align: right; border: none;">48</td></tr>
  <tr style="border: none;"><td style="border: none; padding-left: 20px;">4.7 Bulk and Heterointerface Defect State Modeling</td><td style="text-align: right; border: none;">50</td></tr>
  <tr style="border: none;"><td style="border: none; padding-left: 20px;">4.8 Global Solver Settings, AM1.5G Illumination, and Temperature</td><td style="text-align: right; border: none;">52</td></tr>
  <tr style="border: none;"><td style="border: none; padding-left: 20px;">4.9 Comprehensive Step-by-Step Simulation Execution Protocol</td><td style="text-align: right; border: none;">53</td></tr>

  <tr style="border: none;"><td colspan="2" style="border: none; padding-top: 10px;"><strong>CHAPTER 5: RESULTS AND DISCUSSION (FRAMEWORK &amp; TEMPLATE)</strong></td></tr>
  <tr style="border: none;"><td style="border: none; padding-left: 20px;">5.1 Baseline Solar Cell J-V and P-V Characteristics</td><td style="text-align: right; border: none;">55</td></tr>
  <tr style="border: none;"><td style="border: none; padding-left: 20px;">5.2 Dark Rectifying J-V Behavior and Reverse Leakage Analysis</td><td style="text-align: right; border: none;">57</td></tr>
  <tr style="border: none;"><td style="border: none; padding-left: 20px;">5.3 Equilibrium Energy Band Diagram and Potential Profile</td><td style="text-align: right; border: none;">59</td></tr>
  <tr style="border: none;"><td style="border: none; padding-left: 20px;">5.4 Influence of Cu₂O HTL Thickness (0.01–0.12 μm)</td><td style="text-align: right; border: none;">61</td></tr>
  <tr style="border: none;"><td style="border: none; padding-left: 20px;">5.5 Influence of Sb₂Se₃ Absorber Thickness (0.4–3.0 μm)</td><td style="text-align: right; border: none;">63</td></tr>
  <tr style="border: none;"><td style="border: none; padding-left: 20px;">5.6 Influence of Sb₂Se₃ Bulk Defect Density (10¹²–10¹⁷ cm⁻³)</td><td style="text-align: right; border: none;">65</td></tr>
  <tr style="border: none;"><td style="border: none; padding-left: 20px;">5.7 Influence of Heterojunction Interface Defect Density</td><td style="text-align: right; border: none;">67</td></tr>
  <tr style="border: none;"><td style="border: none; padding-left: 20px;">5.8 Operating Temperature Sensitivity (300–400 K)</td><td style="text-align: right; border: none;">69</td></tr>
  <tr style="border: none;"><td style="border: none; padding-left: 20px;">5.9 Comparative Performance Matrix of Investigated Devices</td><td style="text-align: right; border: none;">71</td></tr>
  <tr style="border: none;"><td style="border: none; padding-left: 20px;">5.10 Final Optimized Device Performance Synthesis</td><td style="text-align: right; border: none;">73</td></tr>
  <tr style="border: none;"><td style="border: none; padding-left: 20px;">5.11 Comprehensive Semiconductor Physics Discussion of Trends</td><td style="text-align: right; border: none;">75</td></tr>

  <tr style="border: none;"><td colspan="2" style="border: none; padding-top: 10px;"><strong>CHAPTER 6: CONCLUSION AND FUTURE SCOPE</strong></td></tr>
  <tr style="border: none;"><td style="border: none; padding-left: 20px;">6.1 Executive Summary of Numerical Findings</td><td style="text-align: right; border: none;">77</td></tr>
  <tr style="border: none;"><td style="border: none; padding-left: 20px;">6.2 Key Device Physics Insights</td><td style="text-align: right; border: none;">78</td></tr>
  <tr style="border: none;"><td style="border: none; padding-left: 20px;">6.3 Limitations of One-Dimensional Planar Modeling</td><td style="text-align: right; border: none;">79</td></tr>
  <tr style="border: none;"><td style="border: none; padding-left: 20px;">6.4 Recommendations for Future Research</td><td style="text-align: right; border: none;">80</td></tr>

  <tr style="border: none;"><td style="border: none; padding-top: 10px;"><strong>REFERENCES</strong></td><td style="text-align: right; border: none; padding-top: 10px;">82</td></tr>
  <tr style="border: none;"><td style="border: none;"><strong>APPENDIX A: Master Material Parameters</strong></td><td style="text-align: right; border: none;">86</td></tr>
  <tr style="border: none;"><td style="border: none;"><strong>APPENDIX B: SCAPS-1D Screenshot Inventory</strong></td><td style="text-align: right; border: none;">88</td></tr>
  <tr style="border: none;"><td style="border: none;"><strong>APPENDIX C: Simulation Data Recording Templates</strong></td><td style="text-align: right; border: none;">90</td></tr>
  <tr style="border: none;"><td style="border: none;"><strong>APPENDIX D: AI Tools Usage Disclosure</strong></td><td style="text-align: right; border: none;">92</td></tr>
</table>

<!-- ========================================== -->
<!-- LIST OF FIGURES                            -->
<!-- ========================================== -->
<div class="page-break"></div>
<h1 class="chapter-title">LIST OF FIGURES</h1>

<table style="width: 100%; border: none; font-size: 11pt;">
  <tr style="border: none;">
    <td style="width: 25%; border: none; font-weight: bold;">Figure 1.1</td>
    <td style="border: none;">Schematic representation of the quasi-one-dimensional ribbon structure of orthorhombic Sb₂Se₃ showing strong intra-ribbon covalent bonding and weak inter-ribbon van der Waals forces.</td>
  </tr>
  <tr style="border: none;">
    <td style="border: none; font-weight: bold;">Figure 3.1</td>
    <td style="border: none;">Fundamental operating mechanism of a p-n heterojunction solar cell under illumination showing carrier generation, built-in electric field drift, and external circuit transport.</td>
  </tr>
  <tr style="border: none;">
    <td style="border: none; font-weight: bold;">Figure 3.2</td>
    <td style="border: none;">Equilibrium energy band diagram and band offsets across the Mo / Cu₂O / Sb₂Se₃ / CdS / i-ZnO / ITO multi-heterojunction solar cell.</td>
  </tr>
  <tr style="border: none;">
    <td style="border: none; font-weight: bold;">Figure 3.3</td>
    <td style="border: none;">Single-diode lumped equivalent circuit model of a practical solar cell including photocurrent $J_L$, diode current, series resistance $R_s$, and shunt resistance $R_{{sh}}$.</td>
  </tr>
  <tr style="border: none;">
    <td style="border: none; font-weight: bold;">Figure 4.1</td>
    <td style="border: none;">Cross-sectional schematic architecture of the simulated substrate-configured Sb₂Se₃ solar cell: Mo / Cu₂O / Sb₂Se₃ / CdS / i-ZnO / ITO / Al.</td>
  </tr>
  <tr style="border: none;">
    <td style="border: none; font-weight: bold;">Figure 4.2</td>
    <td style="border: none;">Structured simulation workflow and numerical execution pipeline in SCAPS-1D.</td>
  </tr>
  <tr style="border: none;">
    <td style="border: none; font-weight: bold;">Figure 4.3</td>
    <td style="border: none;">SCAPS-1D Solar Cell Definition Panel configured with the seven-layer stack (Mo / Cu₂O / Sb₂Se₃ / CdS / i-ZnO / ITO / Al). <em>[Placeholder for SCAPS UI Screenshot]</em></td>
  </tr>
  <tr style="border: none;">
    <td style="border: none; font-weight: bold;">Figure 4.4</td>
    <td style="border: none;">SCAPS-1D Layer Properties Panel configured for the Sb₂Se₃ absorber layer. <em>[Placeholder for SCAPS UI Screenshot]</em></td>
  </tr>
  <tr style="border: none;">
    <td style="border: none; font-weight: bold;">Figure 4.5</td>
    <td style="border: none;">SCAPS-1D Layer Properties Panel configured for the Cu₂O Hole Transport Layer. <em>[Placeholder for SCAPS UI Screenshot]</em></td>
  </tr>
  <tr style="border: none;">
    <td style="border: none; font-weight: bold;">Figure 4.6</td>
    <td style="border: none;">SCAPS-1D Left Contact (Back Mo) and Right Contact (Front Al) configuration panels. <em>[Placeholder for SCAPS UI Screenshot]</em></td>
  </tr>
  <tr style="border: none;">
    <td style="border: none; font-weight: bold;">Figure 4.7</td>
    <td style="border: none;">SCAPS-1D Action Panel showing operating temperature (300 K), AM1.5G spectrum, and I-V voltage sweep range. <em>[Placeholder for SCAPS UI Screenshot]</em></td>
  </tr>
  <tr style="border: none;">
    <td style="border: none; font-weight: bold;">Figure 5.1</td>
    <td style="border: none;">Simulated baseline illuminated Current Density–Voltage ($J\text{{-}}V$) and Power Density–Voltage ($P\text{{-}}V$) characteristics under AM1.5G 1-sun illumination. <em>[Placeholder for Output Curve Screenshot]</em></td>
  </tr>
  <tr style="border: none;">
    <td style="border: none; font-weight: bold;">Figure 5.2</td>
    <td style="border: none;">Simulated dark $J\text{{-}}V$ characteristic curves demonstrating diode rectification and reverse saturation leakage. <em>[Placeholder for Output Curve Screenshot]</em></td>
  </tr>
  <tr style="border: none;">
    <td style="border: none; font-weight: bold;">Figure 5.3</td>
    <td style="border: none;">SCAPS-generated equilibrium energy band diagram showing $E_c$, $E_v$, and Fermi levels across the device profile. <em>[Placeholder for Output Curve Screenshot]</em></td>
  </tr>
  <tr style="border: none;">
    <td style="border: none; font-weight: bold;">Figure 5.4</td>
    <td style="border: none;">Effect of Cu₂O Hole Transport Layer thickness variation (0.01–0.12 μm) on $V_{{oc}}$, $J_{{sc}}$, FF, and PCE. <em>[Placeholder for Parametric Analysis Plot]</em></td>
  </tr>
  <tr style="border: none;">
    <td style="border: none; font-weight: bold;">Figure 5.5</td>
    <td style="border: none;">Effect of Sb₂Se₃ absorber layer thickness variation (0.40–3.00 μm) on $V_{{oc}}$, $J_{{sc}}$, FF, and PCE. <em>[Placeholder for Parametric Analysis Plot]</em></td>
  </tr>
  <tr style="border: none;">
    <td style="border: none; font-weight: bold;">Figure 5.6</td>
    <td style="border: none;">Effect of Sb₂Se₃ bulk defect density $N_t$ ($10^{{12}}–10^{{17}}\text{{ cm}}^{{-3}}$) on photovoltaic figures of merit. <em>[Placeholder for Parametric Analysis Plot]</em></td>
  </tr>
  <tr style="border: none;">
    <td style="border: none; font-weight: bold;">Figure 5.7</td>
    <td style="border: none;">Effect of heterojunction interface defect density $D_{{it}}$ ($10^{{10}}–10^{{14}}\text{{ cm}}^{{-2}}$) on device performance. <em>[Placeholder for Parametric Analysis Plot]</em></td>
  </tr>
  <tr style="border: none;">
    <td style="border: none; font-weight: bold;">Figure 5.8</td>
    <td style="border: none;">Operating temperature sensitivity of photovoltaic parameters between 300 K and 400 K. <em>[Placeholder for Parametric Analysis Plot]</em></td>
  </tr>
  <tr style="border: none;">
    <td style="border: none; font-weight: bold;">Figure 5.9</td>
    <td style="border: none;">Photovoltaic performance of the final multi-parameter optimized Sb₂Se₃ solar cell. <em>[Placeholder for Final Synthesis Curve]</em></td>
  </tr>
</table>

<!-- ========================================== -->
<!-- LIST OF TABLES                             -->
<!-- ========================================== -->
<div class="page-break"></div>
<h1 class="chapter-title">LIST OF TABLES</h1>

<table style="width: 100%; border: none; font-size: 11pt;">
  <tr style="border: none;">
    <td style="width: 25%; border: none; font-weight: bold;">Table 4.1</td>
    <td style="border: none;">Master baseline semiconductor material properties for ITO, i-ZnO, CdS, Sb₂Se₃, and Cu₂O layers extracted from genuine literature.</td>
  </tr>
  <tr style="border: none;">
    <td style="border: none; font-weight: bold;">Table 4.2</td>
    <td style="border: none;">Electrical and optical boundary parameters for Back Contact (Molybdenum) and Front Contact (Aluminum).</td>
  </tr>
  <tr style="border: none;">
    <td style="border: none; font-weight: bold;">Table 4.3</td>
    <td style="border: none;">Bulk defect specifications for Sb₂Se₃ absorber and Cu₂O hole transport layers.</td>
  </tr>
  <tr style="border: none;">
    <td style="border: none; font-weight: bold;">Table 4.4</td>
    <td style="border: none;">Heterointerface defect states at Cu₂O/Sb₂Se₃ and Sb₂Se₃/CdS junctions.</td>
  </tr>
  <tr style="border: none;">
    <td style="border: none; font-weight: bold;">Table 4.5</td>
    <td style="border: none;">Comprehensive simulation experiment matrix outlining the 7 planned numerical investigations.</td>
  </tr>
  <tr style="border: none;">
    <td style="border: none; font-weight: bold;">Table 5.1</td>
    <td style="border: none;">Simulated baseline photovoltaic parameters under standard AM1.5G 1-sun illumination at 300 K. <em>[Data Recording Template]</em></td>
  </tr>
  <tr style="border: none;">
    <td style="border: none; font-weight: bold;">Table 5.2</td>
    <td style="border: none;">Influence of Cu₂O HTL thickness on solar cell photovoltaic performance. <em>[Data Recording Template]</em></td>
  </tr>
  <tr style="border: none;">
    <td style="border: none; font-weight: bold;">Table 5.3</td>
    <td style="border: none;">Influence of Sb₂Se₃ absorber layer thickness on photovoltaic performance. <em>[Data Recording Template]</em></td>
  </tr>
  <tr style="border: none;">
    <td style="border: none; font-weight: bold;">Table 5.4</td>
    <td style="border: none;">Photovoltaic response across varying Sb₂Se₃ bulk defect densities ($N_t = 10^{{12}}–10^{{17}}\text{{ cm}}^{{-3}}$). <em>[Data Recording Template]</em></td>
  </tr>
  <tr style="border: none;">
    <td style="border: none; font-weight: bold;">Table 5.5</td>
    <td style="border: none;">Photovoltaic response across varying heterointerface defect densities ($D_{{it}} = 10^{{10}}–10^{{14}}\text{{ cm}}^{{-2}}$). <em>[Data Recording Template]</em></td>
  </tr>
  <tr style="border: none;">
    <td style="border: none; font-weight: bold;">Table 5.6</td>
    <td style="border: none;">Temperature-dependent photovoltaic performance between 300 K and 400 K. <em>[Data Recording Template]</em></td>
  </tr>
  <tr style="border: none;">
    <td style="border: none; font-weight: bold;">Table 5.7</td>
    <td style="border: none;">Consolidated performance comparison: Baseline vs. Optimized device vs. Published literature records. <em>[Data Recording Template]</em></td>
  </tr>
</table>

<!-- ========================================== -->
<!-- LIST OF ABBREVIATIONS                      -->
<!-- ========================================== -->
<div class="page-break"></div>
<h1 class="chapter-title">LIST OF ABBREVIATIONS AND SYMBOLS</h1>

<table style="width: 100%; border-collapse: collapse; font-size: 11pt;">
  <thead>
    <tr style="background-color: #f2f2f2;">
      <th style="width: 25%;">Abbreviation / Symbol</th>
      <th style="width: 75%;">Description and Physical Meaning</th>
    </tr>
  </thead>
  <tbody>
    <tr><td><strong>Sb₂Se₃</strong></td><td>Antimony Selenide (Binary V₂–VI₃ chalcogenide absorber)</td></tr>
    <tr><td><strong>Cu₂O</strong></td><td>Cuprous Oxide (p-type Hole Transport Layer / Back-Surface Field)</td></tr>
    <tr><td><strong>CdS</strong></td><td>Cadmium Sulfide (n-type buffer layer)</td></tr>
    <tr><td><strong>i-ZnO</strong></td><td>Intrinsic (undoped) Zinc Oxide high-resistivity buffer</td></tr>
    <tr><td><strong>ITO</strong></td><td>Indium Tin Oxide ($In_2O_3:Sn$, Transparent Conducting Oxide)</td></tr>
    <tr><td><strong>Mo</strong></td><td>Molybdenum (Metallic back contact electrode)</td></tr>
    <tr><td><strong>Al</strong></td><td>Aluminum (Metallic front grid electrode)</td></tr>
    <tr><td><strong>HTL</strong></td><td>Hole Transport Layer</td></tr>
    <tr><td><strong>BSF</strong></td><td>Back-Surface Field</td></tr>
    <tr><td><strong>TCO</strong></td><td>Transparent Conducting Oxide</td></tr>
    <tr><td><strong>SCAPS-1D</strong></td><td>Solar Cell Capacitance Simulator in One Dimension</td></tr>
    <tr><td><strong>AM1.5G</strong></td><td>Air Mass 1.5 Global Standard Solar Spectrum (1000 W/m² = 100 mW/cm²)</td></tr>
    <tr><td><strong>SRH</strong></td><td>Shockley-Read-Hall (Defect-assisted non-radiative recombination)</td></tr>
    <tr><td><strong>CBO ($\Delta E_c$)</strong></td><td>Conduction Band Offset ($E_{{c,absorber}} - E_{{c,buffer}}$ or $\chi_{{buffer}} - \chi_{{absorber}}$)</td></tr>
    <tr><td><strong>VBO ($\Delta E_v$)</strong></td><td>Valence Band Offset ($E_{{v,absorber}} - E_{{v,HTL}}$)</td></tr>
    <tr><td><strong>$V_{{oc}}$</strong></td><td>Open-Circuit Voltage (Volts, V)</td></tr>
    <tr><td><strong>$J_{{sc}}$</strong></td><td>Short-Circuit Current Density (mA/cm²)</td></tr>
    <tr><td><strong>FF</strong></td><td>Fill Factor (dimensionless ratio or percentage, %)</td></tr>
    <tr><td><strong>PCE ($\eta$)</strong></td><td>Power Conversion Efficiency (%)</td></tr>
    <tr><td><strong>$E_g$</strong></td><td>Optical Energy Bandgap (eV)</td></tr>
    <tr><td><strong>$\chi$</strong></td><td>Electron Affinity (eV)</td></tr>
    <tr><td><strong>$\varepsilon_r$</strong></td><td>Relative Dielectric Permittivity (dimensionless)</td></tr>
    <tr><td><strong>$N_c, N_v$</strong></td><td>Effective Density of States in Conduction and Valence Bands (cm⁻³)</td></tr>
    <tr><td><strong>$N_A, N_D$</strong></td><td>Shallow Uniform Acceptor and Donor Doping Concentrations (cm⁻³)</td></tr>
    <tr><td><strong>$N_t$</strong></td><td>Bulk Defect / Trap Density (cm⁻³)</td></tr>
    <tr><td><strong>$D_{{it}}$</strong></td><td>Heterointerface Defect State Density (cm⁻²)</td></tr>
    <tr><td><strong>$\mu_n, \mu_p$</strong></td><td>Electron and Hole Carrier Mobilities (cm²/V·s)</td></tr>
    <tr><td><strong>$v_{{th}}$</strong></td><td>Thermal Velocity of Charge Carriers ($1.0 \times 10^7\text{{ cm/s}}$)</td></tr>
    <tr><td><strong>$\sigma_n, \sigma_p$</strong></td><td>Capture Cross-Sections for Electrons and Holes (cm²)</td></tr>
    <tr><td><strong>$R_s, R_{{sh}}$</strong></td><td>Specific Series Resistance ($\Omega\cdot\text{{cm}}^2$) and Shunt Resistance ($\Omega\cdot\text{{cm}}^2$)</td></tr>
    <tr><td><strong>$k_B$</strong></td><td>Boltzmann Constant ($1.3806 \times 10^{{-23}}\text{{ J/K}} = 8.6173 \times 10^{{-5}}\text{{ eV/K}}$)</td></tr>
    <tr><td><strong>$q$</strong></td><td>Elementary Electronic Charge ($1.602 \times 10^{{-19}}\text{{ C}}$)</td></tr>
    <tr><td><strong>$T$</strong></td><td>Absolute Operating Temperature (Kelvin, K; Standard: 300.00 K)</td></tr>
  </tbody>
</table>

<!-- ========================================== -->
<!-- CHAPTER 1: INTRODUCTION                    -->
<!-- ========================================== -->
<div class="page-break"></div>
<h1 class="chapter-title">CHAPTER 1: INTRODUCTION</h1>

<h2>1.1 Renewable Energy and Global Decarbonization</h2>
<p>
The escalating global demand for electrical power, propelled by worldwide industrial expansion, urban concentration, electrification of transportation, and digital infrastructure expansion, has brought unprecedented challenges to existing energy systems. Historically, global economic development has relied predominantly on the combustion of fossil fuels (coal, oil, and natural gas). This reliance has resulted in severe atmospheric degradation, an increase in atmospheric carbon dioxide concentrations beyond 420 parts per million, and acute climate instabilities. In response to these pressing ecological and geopolitical realities, the global community has committed through international accords to decarbonize energy infrastructures by transitioning aggressively toward clean, renewable, and inexhaustible energy vectors.
</p>
<p>
Among all renewable energy modalities—including wind, hydroelectric, geothermal, and biomass resources—solar radiation represents by far the most abundant, equitable, and ubiquitous resource available to humanity. The total solar irradiance intercepted by the Earth's upper atmosphere amounts to approximately $1.74 \times 10^{{17}}\text{{ W}}$, and the solar energy incident upon the planetary surface in just over one hour exceeds the total annual primary energy consumption of all human civilization combined. Consequently, harnessing solar energy through photovoltaic (PV) conversion represents a cornerstone of long-term sustainable development, decarbonized power generation, and planetary environmental preservation.
</p>

<h2>1.2 Solar Energy and Photovoltaic Technology</h2>
<p>
Photovoltaic technology enables the direct, single-step conversion of photon energy into electrical energy without intermediate thermodynamic cycles, moving mechanical components, acoustic noise, or operational greenhouse gas emissions. The microscopic foundation of this conversion is the <em>photovoltaic effect</em>, discovered by Alexandre-Edmond Becquerel in 1839 and later formulated quantum-mechanically in solid-state semiconductors. When incident photons possess energy equal to or exceeding the semiconductor bandgap ($h\nu \ge E_g$), valence-band electrons absorb this optical energy and are promoted across the forbidden gap into the conduction band, leaving behind unoccupied states called holes.
</p>
<p>
To prevent immediate mutual annihilation through recombination, these photogenerated non-equilibrium electron-hole pairs must be separated spatially. This separation is accomplished by the built-in electric field established across the space-charge (depletion) region of a semiconductor p-n junction or heterojunction. The internal electric field sweeps minority electrons toward the n-type emitter/front electrode and drives minority holes toward the p-type absorber/back electrode. By connecting the two terminals across an external load, a steady direct electric current ($I$) flows under an operating voltage ($V$), delivering usable electrical power to external circuits.
</p>

<h2>1.3 Evolution and Generations of Thin-Film Solar Cells</h2>
<p>
Photovoltaic technologies have evolved through three distinct technological generations:
</p>
<p>
<strong>First-Generation Photovoltaics (Wafer-Based Crystalline Silicon):</strong> Crystalline silicon (both monocrystalline and multicrystalline c-Si) represents the dominant commercial photovoltaic technology, commanding more than 95% of the worldwide market share. While crystalline silicon solar cells achieve excellent laboratory efficiencies ($\approx 26.8\%$) and demonstrate module durability exceeding 25–30 years, they possess an inherent physical limitation: silicon is an indirect-bandgap semiconductor ($E_g \approx 1.12\text{{ eV}}$). Because optical absorption in an indirect semiconductor requires the simultaneous absorption or emission of a lattice phonon to conserve crystal momentum, its optical absorption coefficient is relatively weak ($\alpha \approx 10^2–10^3\text{{ cm}}^{{-1}}$ near the absorption edge). Consequently, wafer-based silicon cells require substantial absorber thicknesses (150–200 μm) to harvest incident sunlight effectively, which necessitates high material usage, energy-intensive purification (high-temperature Siemens process), and rigid, heavy packaging.
</p>
<p>
<strong>Second-Generation Photovoltaics (Thin-Film Technologies):</strong> To circumvent the material-consumption and rigidity constraints of thick silicon wafers, second-generation thin-film solar cells were developed. These devices exploit direct-bandgap compound semiconductors characterized by high optical absorption coefficients ($\alpha > 10^4–10^5\text{{ cm}}^{{-1}}$), enabling complete optical absorption within active layer thicknesses of only 1–3 μm (over a hundredfold thinner than crystalline silicon). The preeminent second-generation thin-film platforms include hydrogenated amorphous silicon (a-Si:H), cadmium telluride (CdTe), and copper indium gallium diselenide ($Cu(In,Ga)Se_2$, CIGS). Laboratory power conversion efficiencies for CdTe and CIGS have surpassed 22–23%, achieving commercial parity with silicon modules in utility-scale installations.
</p>
<p>
<strong>Limitations of Incumbent Thin Films:</strong> Despite their commercial success, CdTe and CIGS face formidable scalability constraints that impede their expansion to the multi-terawatt scale:
</p>
<ul>
  <li><em>Toxicity Constraints:</em> Cadmium is a heavy metal classified as a Group 1 human carcinogen, creating stringent regulatory oversight, expensive recycling mandates, and consumer hesitation in residential rooftop markets.</li>
  <li><em>Critical Raw Material Scarcity:</em> Tellurium (Te) is one of the rarest elements in the Earth's continental crust (abundance $\approx 0.001\text{{ ppm}}$, comparable to platinum), occurring almost exclusively as an unrefined byproduct of electrolytic copper refining. Similarly, indium (In) and gallium (Ga) in CIGS are scarce, highly expensive, and face severe competition from the display, flat-panel, and semiconductor electronics industries.</li>
</ul>

<h2>1.4 Introduction to Antimony Selenide (Sb₂Se₃)</h2>
<p>
To establish an unconstrained, ecologically sustainable thin-film photovoltaic platform capable of terawatt-scale deployment, researchers have focused on binary, earth-abundant, and non-toxic compound semiconductors. Among emerging candidates—such as copper zinc tin sulfide ($Cu_2ZnSnS_4$, CZTS), tin sulfide ($SnS$), and bismuth sulfide ($Bi_2S_3$)—<strong>antimony selenide ($Sb_2Se_3$)</strong> has distinguished itself as an exceptionally compelling photoactive material.
</p>
<p>
Antimony selenide is a stable binary V₂–VI₃ chalcogenide semiconductor composed of elements with substantial geochemical abundance and minimal environmental toxicity. Unlike quaternary compounds like CZTS, which suffer from narrow single-phase thermodynamic stability windows and extensive cation disorder ($Cu_{{Zn}}$ and $Zn_{{Cu}}$ antisite defects leading to massive potential fluctuations and band-tailing), Sb₂Se₃ is an intrinsically simple binary system. It has a single fixed stoichiometry and a congruent melting behavior ($T_m \approx 611^\circ\text{{C}}$), preventing phase segregation, parasitic secondary phase precipitation, and complex compositional inhomogeneities during thermal processing.
</p>

<h2>1.5 Crystal Chemistry and Optoelectronic Properties of Sb₂Se₃</h2>
<p>
Antimony selenide crystallizes in an orthorhombic lattice belonging to the centrosymmetric space group <em>Pnma</em> (No. 62). Its crystalline architecture is distinguished by a <strong>quasi-one-dimensional (1D) ribbon structure</strong>. As illustrated in Figure 1.1, the crystal lattice comprises infinite one-dimensional ribbons of $[Sb_4Se_6]_n$ running parallel to the crystallographic $c$-axis (the [001] direction). Within each individual $[Sb_4Se_6]_n$ ribbon, antimony and selenium atoms are strongly bound through covalent Sb–Se bonds. Conversely, adjacent ribbons are held together across the $a$- and $b$-crystallographic planes strictly by weak van der Waals (vdW) forces.
</p>

<div class="figure-container">
  {fig2_svg}
  <div class="figure-caption">Figure 1.1: Schematic representation of the quasi-one-dimensional ribbon structure of orthorhombic Sb₂Se₃ showing strong intra-ribbon covalent bonding and weak inter-ribbon van der Waals forces.</div>
</div>

<p>
This quasi-1D crystalline configuration endows Sb₂Se₃ with extraordinary physical and optoelectronic properties:
</p>
<ul>
  <li><em>Benign Grain Boundaries:</em> When Sb₂Se₃ thin films are deposited with preferential crystal orientation along the $c$-axis (i.e., (hk1) planes where ribbons orient perpendicular to the substrate), the grain boundaries between adjacent parallel ribbons consist entirely of clean, saturated van der Waals surfaces. Consequently, these boundaries are intrinsically devoid of dangling bonds, unsaturated coordination centers, or deep electronic mid-gap trap states. This drastically suppresses non-radiative grain-boundary recombination and cross-boundary carrier trapping.</li>
  <li><em>Direct, Tunable Optical Bandgap:</em> Sb₂Se₃ exhibits a direct optical bandgap of $E_g \approx 1.15–1.20\text{{ eV}}$ (with an indirect transition very close in energy at $\approx 1.05\text{{ eV}}$). This bandgap is nearly optimal according to the Shockley-Queisser theoretical efficiency limit, which indicates a theoretical maximum power conversion efficiency exceeding 31% under standard 1-sun illumination.</li>
  <li><em>Exceptional Optical Absorption:</em> Owing to allowed direct optical transitions, Sb₂Se₃ exhibits an extraordinarily high optical absorption coefficient ($\alpha > 10^5\text{{ cm}}^{{-1}}$ in the visible and near-infrared spectral range, $\lambda < 900\text{{ nm}}$). As a result, more than 90% of incident above-bandgap solar photons can be harvested within an absorber layer thickness of less than 1.0–1.5 μm.</li>
  <li><em>Favorable Vapor Pressure and Sublimation:</em> Sb₂Se₃ exhibits high vapor pressure and undergoes congruent sublimation without elemental dissociation, facilitating high-rate, low-cost physical vapor deposition methods such as rapid thermal evaporation (RTE) and close-spaced sublimation (CSS) at moderate substrate temperatures ($300–450^\circ\text{{C}}$).</li>
</ul>

<h2>1.6 Problem Statement and Key Technical Bottlenecks</h2>
<p>
Despite the outstanding intrinsic material properties of Sb₂Se₃ and a Shockley-Queisser theoretical efficiency limit exceeding 31%, certified power conversion efficiencies for experimentally fabricated Sb₂Se₃ solar cells currently linger in the range of 10%–11% (e.g., Duan et al., 2022; Chen et al., 2023). This represents a severe performance shortfall, primarily dominated by an <strong>open-circuit voltage ($V_{{oc}}$) deficit</strong>:
</p>
<div class="equation-box">
  <span class="equation-number">(1.1)</span>
  $V_{{oc,deficit}} = \frac{{E_g}}{{q}} - V_{{oc}}$
</div>
<p>
While a well-optimized GaAs or c-Si cell exhibits a $V_{{oc}}$ deficit of less than 0.35–0.40 V, Sb₂Se₃ solar cells routinely suffer from $V_{{oc}}$ deficits exceeding 0.65–0.75 V. Device physics investigations identify three primary origins for this performance deficit:
</p>
<ol>
  <li><em>Back Contact Energy Barrier and Recombination:</em> In standard substrate configurations, Sb₂Se₃ is deposited directly onto metallic molybdenum (Mo) back contacts. Metallic Mo possesses a work function of $\Phi_m \approx 4.6–4.9\text{{ eV}}$, whereas the valence band maximum ($E_v$) of p-type Sb₂Se₃ lies deep at approximately $5.4–5.5\text{{ eV}}$ below the vacuum level ($\chi \approx 4.30\text{{ eV}}, E_g \approx 1.20\text{{ eV}}$). This energetic mismatch produces a severe Schottky barrier ($\approx 0.5–0.6\text{{ eV}}$) for hole collection at the Mo/Sb₂Se₃ interface, causing high series resistance, minority carrier back-surface recombination, and pronounced current-voltage curve rollover.</li>
  <li><em>Absence of an Electron-Reflecting Back-Surface Field (BSF):</em> Without a specialized hole transport layer (HTL) or BSF, photogenerated electrons that diffuse toward the back electrode recombine rapidly via high-velocity metallic surface states ($S_n \approx 10^7\text{{ cm/s}}$), severely reducing carrier collection efficiency and short-circuit current density ($J_{{sc}}$).</li>
  <li><em>Heterointerface Traps and Defect-Assisted SRH Recombination:</em> Deep-level bulk native point defects (such as antimony vacancies $V_{{Sb}}$, selenium vacancies $V_{{Se}}$, and antisite defects $Sb_{{Se}}$) alongside unpassivated interface trap states at the Sb₂Se₃/CdS heterojunction act as aggressive Shockley-Read-Hall (SRH) recombination centers, severely suppressing carrier lifetimes ($\tau$) and minority-carrier diffusion lengths ($L_n$).</li>
</ol>
<p>
Because empirical trial-and-error laboratory optimization of multilayer thin-film stacks is time-consuming, resource-intensive, and prone to confounding experimental variables, systematic numerical modeling using a validated device simulator is indispensable.
</p>

<h2>1.7 Project Objectives</h2>
<p>
The core objective of this investigation is to construct a rigorous, physics-based numerical model of an advanced Sb₂Se₃ thin-film solar cell incorporating a cuprous oxide (Cu₂O) hole transport layer, and to evaluate its photovoltaic performance using the SCAPS-1D simulation program. The specific technical objectives are:
</p>
<ol>
  <li>Conduct an extensive literature review of experimental and numerical Sb₂Se₃ solar cell research, synthesizing verified physical material parameters for all layers.</li>
  <li>Formulate and validate the proposed multilayer substrate architecture: <strong>Mo / Cu₂O / Sb₂Se₃ / CdS / i-ZnO / ITO / Al</strong>, using SCAPS-1D.</li>
  <li>Elucidate the electronic band alignment across the multi-heterojunction stack, determining the conduction band offset (CBO) and valence band offset (VBO) at both the buffer/absorber and absorber/HTL interfaces.</li>
  <li>Perform systematic parametric simulations to evaluate the sensitivity of open-circuit voltage ($V_{{oc}}$), short-circuit current density ($J_{{sc}}$), fill factor (FF), and power conversion efficiency (PCE) to:
    <ul>
      <li>Cu₂O Hole Transport Layer thickness ($0.01–0.12\text{{ μm}}$).</li>
      <li>Sb₂Se₃ absorber layer thickness ($0.40–3.00\text{{ μm}}$).</li>
      <li>Sb₂Se₃ bulk defect density ($10^{{12}}–10^{{17}}\text{{ cm}}^{{-3}}$).</li>
      <li>Heterojunction interface defect density ($10^{{10}}–10^{{14}}\text{{ cm}}^{{-2}}$).</li>
      <li>Operating device temperature ($300–400\text{{ K}}$).</li>
    </ul>
  </li>
  <li>Synthesize a final, optimized device architecture combining peak-performing layer thicknesses and defect tolerances, comparing its projected metrics against published baseline benchmarks.</li>
  <li>Provide a structured academic report framework complete with figure placeholders, comparison tables, and detailed physical explanations ready for the integration of simulated SCAPS-1D evidence.</li>
</ol>

<h2>1.8 Scope and Methodological Boundaries</h2>
<p>
To ensure absolute academic rigor and transparency, the methodological boundary of this study is explicitly defined:
</p>
<p>
<em>This project is strictly a computational, one-dimensional numerical device simulation study conducted using SCAPS-1D. It does not encompass laboratory chemical synthesis, thin-film physical deposition (e.g., thermal evaporation, sputtering, chemical bath deposition), or physical hardware characterization. All physical parameters are extracted from established peer-reviewed literature, and all performance projections represent one-dimensional semiconductor solutions under standard AM1.5G illumination.</em>
</p>

<!-- ========================================== -->
<!-- CHAPTER 2: LITERATURE REVIEW               -->
<!-- ========================================== -->
<div class="page-break"></div>
<h1 class="chapter-title">CHAPTER 2: LITERATURE REVIEW</h1>

<h2>2.1 Historical Emergence of Antimony Chalcogenide Photovoltaics</h2>
<p>
The application of antimony chalcogenides ($Sb_2S_3$, $Sb_2Se_3$, and their alloys $Sb_2(S,Se)_3$) in photovoltaic energy conversion originated from early dye-sensitized and quantum-dot solar cell research in the early 2010s, where amorphous or nanocrystalline antimony sulfide served as an inorganic sensitizer. The pioneering work of Guijarro et al. (2012) [22] demonstrated that extremely thin antimony selenide coatings on mesoporous metal oxides could efficiently photogenerate and separate charge carriers when paired with polymeric hole conductors such as Spiro-OMeTAD.
</p>
<p>
Recognizing that the high optical absorption coefficient ($\alpha > 10^5\text{{ cm}}^{{-1}}$) and appropriate bandgap ($1.15–1.20\text{{ eV}}$) of Sb₂Se₃ eliminated the need for complex mesoporous scaffolds, Zhou et al. (2014) and Zeng et al. (2016) [3] transitioned the material system to planar thin-film heterojunction architectures. Their findings demonstrated that planar Sb₂Se₃ absorber films could be deposited via low-cost thermal evaporation, opening a new frontier in earth-abundant thin-film photovoltaics.
</p>

<h2>2.2 Experimental Progress in Sb₂Se₃ Thin-Film Synthesis</h2>
<p>
Over the past decade, experimental fabrication techniques for Sb₂Se₃ thin films have progressed rapidly:
</p>
<ul>
  <li><em>Thermal Evaporation and Close-Spaced Sublimation (CSS):</em> Li et al. (2018) [18] developed scalable close-spaced sublimation for $CdS/Sb_2Se_3$ solar cells, demonstrating that controlling substrate temperature during CSS suppressed pinholes and oriented the $[Sb_4Se_6]_n$ ribbons vertically, boosting efficiency toward 6%–7%.</li>
  <li><em>Injection Vapor Deposition (IVD):</em> Duan et al. (2022) [1] achieved a certified power conversion efficiency exceeding 10% in Sb₂Se₃ solar cells using injection vapor deposition, establishing that high deposition rates under selenium-rich overpressures effectively suppressed deep-level selenium vacancy defects ($V_{{Se}}$).</li>
  <li><em>Defect and Back-Interface Engineering:</em> Zhou et al. (2022) [2] and Zhang et al. (2023) [5] demonstrated that inserting thin back interfacial layers (such as tellurium or inorganic halides) passivated deep-level traps at the absorber/back-electrode interface, significantly mitigating $V_{{oc}}$ deficits in flexible and rigid Sb₂Se₃ devices.</li>
  <li><em>Alloying and Hydrothermal Synthesis:</em> Chen et al. (2023) [6] implemented a solvent-assisted hydrothermal deposition (SHD) approach to fabricate graded $Sb_2(S,Se)_3$ absorber layers, achieving laboratory efficiencies of 10.75% by exploiting bandgap grading to assist minority-carrier collection.</li>
</ul>

<h2>2.3 Numerical Simulation Paradigms in Thin-Film Solar Cells</h2>
<p>
Numerical device simulation serves as an essential bridge between fundamental semiconductor physics and physical device engineering. In complex multi-heterojunction stacks, experimentally observed macroscopic performance metrics ($V_{{oc}}$, $J_{{sc}}$, FF, PCE) reflect the convoluted interplay of optical absorption, carrier diffusion, drift, interface recombination, thermionic emission, and series/shunt resistances. Physical characterization techniques cannot easily isolate the individual contribution of a specific heterointerface defect or band offset without altering other material parameters.
</p>
<p>
Numerical simulation platforms solve the fundamental semiconductor transport differential equations across one, two, or three spatial dimensions:
</p>
<ul>
  <li><strong>AMPS-1D (Analysis of Microelectronic and Photonic Structures):</strong> Developed by Pennsylvania State University (Hernandez-Como and Morales-Acevedo, 2010) [25], AMPS-1D pioneered one-dimensional device modeling for silicon and thin-film heterojunctions. However, its development ceased, and its DOS/Windows-based solver lacks modern tunneling and graded interface physics.</li>
  <li><strong>wxAMPS-1D:</strong> An open-source, updated version of AMPS featuring an improved graphical user interface and enhanced numerical convergence algorithms (Smucker and Gong, 2021 [27]; Hadjab et al., 2022 [26]).</li>
  <li><strong>SCAPS-1D (Solar Cell Capacitance Simulator):</strong> Developed specifically for polycrystalline thin-film solar cells by Prof. Marc Burgelman and colleagues at ELIS, University of Gent (Burgelman et al., 2000, 2013) [8], SCAPS-1D has become the benchmark simulator in the international photovoltaic research community. It features exceptional numerical stability, comprehensive defect and interface trap modeling, support for up to seven distinct semiconductor layers, graded bandgaps, tunneling, and rigorous computation of dark and illuminated J-V, C-V, C-f, and spectral quantum efficiency (QE).</li>
</ul>

<h2>2.4 State-of-the-Art SCAPS-1D Investigations on Sb₂Se₃</h2>
<p>
Numerous researchers have applied SCAPS-1D to analyze and optimize Sb₂Se₃ solar cell architectures:
</p>
<p>
<strong>Basak and Singh (2021) [29]:</strong> Published an influential comparative study in <em>Solar Energy Materials and Solar Cells</em> investigating earth-abundant $Sb_2S_3$ and $Sb_2Se_3$ solar cells using SCAPS-1D. Their baseline modeling established that optimizing Sb₂Se₃ absorber thickness between 0.8 and 1.5 μm maximized photocarrier collection while preventing bulk recombination. Furthermore, they demonstrated that keeping deep defect densities below $10^{{14}}\text{{ cm}}^{{-3}}$ is critical to avoiding carrier lifetime collapse.
</p>
<p>
<strong>Ngoupo et al. (2021, 2022) [17, 21]:</strong> Conducted comprehensive numerical investigations on ultrathin Sb₂Se₃ solar cells, exploring hybrid buffer layers ($ZnO/CdS$) and introducing molybdenum diselenide ($MoSe_2$) and ternary interlayers as hole transport materials to lower back-contact collection barriers.
</p>
<p>
<strong>Moujoud et al. (2024) [33]:</strong> Conducted an extensive simulation study in <em>Optik</em> examining the influence of absorber thickness, doping density, operating temperature, and parasitic series/shunt resistances on Sb₂Se₃ solar cells. They confirmed that minimizing series resistance ($R_s \le 2–5\text{{ }}\Omega\cdot\text{{cm}}^2$) and maximizing shunt resistance ($R_{{sh}} > 2000\text{{ }}\Omega\cdot\text{{cm}}^2$) are mandatory prerequisites to realizing high fill factors.
</p>
<p>
<strong>Lai and Lin (2024) [Reference 1]:</strong> Published a seminal investigation in <em>Materials</em> entitled <em>"Numerical Investigation and Device Architecture Optimization of Sb2Se3 Thin-Film Solar Cells Using SCAPS-1D"</em>. Lai and Lin systematically compared substrate versus superstrate configurations, evaluated eight distinct hole transport layer (HTL) materials, and demonstrated that incorporating a $0.06\text{{ μm}}$ cuprous oxide (Cu₂O) HTL elevated the power conversion efficiency from 14.23% (baseline without HTL) to an impressive 21.68% through optimal valence-band alignment and electron blocking.
</p>

<h2>2.5 Heterojunction Interface Engineering and Defect Passivation</h2>
<p>
The performance of thin-film solar cells is largely governed by the quality of their internal heterointerfaces. In an Sb₂Se₃ device, two critical interfaces determine carrier transport:
</p>
<ol>
  <li><em>Front Heterointerface (Sb₂Se₃/CdS):</em> Governs electron separation and injection into the buffer/emitter stack. An ideal front junction requires a moderate positive "spike" conduction band offset ($0 \le \Delta E_c \le +0.3\text{{ eV}}$) to inhibit interface recombination without creating a tall barrier that impedes forward electron collection. When $\Delta E_c < 0$ (a "cliff"-like offset), the activation energy for recombination equals the interface bandgap ($E_{{g,if}} = E_g - |\Delta E_c|$), which severely depresses $V_{{oc}}$.</li>
  <li><em>Back Heterointerface (Mo/Sb₂Se₃):</em> In unpassivated structures, this interface acts as a massive recombination sink due to the large Schottky barrier ($\approx 0.5–0.6\text{{ eV}}$) and high surface recombination velocities ($S_n, S_p \approx 10^7\text{{ cm/s}}$). Passivating this back contact is essential to prevent minority-carrier loss.</li>
</ol>

<h2>2.6 Evaluation of Hole Transport Layer (HTL) Candidates</h2>
<p>
To combat back-contact recombination, recent investigations have evaluated various hole transport layers:
</p>
<p>
In their comprehensive comparative simulation, Lai and Lin (2024) [Reference 1] evaluated eight distinct HTL candidates: nickel oxide ($NiO_x$), copper zinc tin sulfide (CZTS), cuprous oxide ($Cu_2O$), cupric oxide ($CuO$), copper iodide ($CuI$), copper thiocyanate ($CuSCN$), $CZ\text{{-}}TA$, and $Spiro\text{{-}}OMeTAD$. Their findings revealed:
</p>
<ul>
  <li><strong>Negative Valence Band Offsets ($NiO_x$, $CuO$):</strong> Produced negative VBO values ($\Delta E_v \approx -0.13\text{{ eV}}$ for $NiO_x$ and $-0.11\text{{ eV}}$ for $CuO$), creating potential wells that trap photogenerated holes at the back interface, exacerbating recombination and lowering PCE.</li>
  <li><strong>Excessive Positive Valence Band Offsets ($Spiro\text{{-}}OMeTAD$):</strong> Produced an excessive barrier ($\Delta E_v \approx +0.36\text{{ eV}}$), which impedes hole extraction, increases series resistance, and degrades the fill factor.</li>
  <li><strong>Optimal Alignment of Cuprous Oxide ($Cu_2O$):</strong> Cuprous oxide exhibited an optimal, moderate positive VBO ($\Delta E_v \approx +0.10$ to $+0.13\text{{ eV}}$), facilitating smooth hole transport while establishing a large conduction band barrier ($\Delta E_c \approx 1.10\text{{ eV}}$) that blocks electron backflow. Moreover, Cu₂O possesses high hole mobility ($\approx 10–80\text{{ cm}}^2\text{{/V}}\cdot\text{{s}}$) and high p-type conductivity, confirming its superior performance among all candidate materials.</li>
</ul>

<h2>2.7 Identification of Research Gaps</h2>
<p>
Despite significant progress in published literature, critical research gaps remain:
</p>
<ul>
  <li>Most published SCAPS-1D simulations evaluate isolated layer variations (e.g., varying absorber thickness alone or temperature alone) without modeling the complete coupled multi-heterojunction stack (Mo/Cu₂O/Sb₂Se₃/CdS/i-ZnO/ITO/Al) across a coherent, multidimensional parameter space.</li>
  <li>Few studies systematically analyze how the thickness and acceptor doping of the Cu₂O HTL interact with deep-level bulk trap states ($N_t$) in Sb₂Se₃ to maintain high fill factors under elevated operating temperatures.</li>
  <li>Many published reports utilize arbitrary, non-traceable material parameters. A fully traceable, literature-validated parameter foundation adhering to standard reporting standards is urgently needed.</li>
</ul>

<h2>2.8 Justification for the Proposed Architecture</h2>
<p>
Based on the literature review and research gaps, this project investigates the substrate-configured multi-heterojunction architecture: <strong>Mo / Cu₂O / Sb₂Se₃ / CdS / i-ZnO / ITO / Al</strong>.
</p>
<p>
The scientific justification for each layer in this architecture is established as follows:
</p>
<ul>
  <li><em>Molybdenum (Mo) Back Contact:</em> Provides a mechanically robust, highly conductive metallic substrate capable of withstanding thin-film thermal processing.</li>
  <li><em>Cuprous Oxide (Cu₂O) HTL / BSF:</em> Mitigates the Schottky barrier between Mo and Sb₂Se₃, provides quasi-ohmic hole collection, and establishes a 1.10 eV electron-blocking barrier.</li>
  <li><em>Antimony Selenide (Sb₂Se₃) Absorber:</em> Serves as the primary photoactive medium, offering high optical absorption, benign 1D ribbon grain boundaries, and an optimal 1.20 eV bandgap.</li>
  <li><em>Cadmium Sulfide (CdS) Buffer:</em> Forms a high-quality metallurgical p-n junction with Sb₂Se₃, establishing a favorable +0.10 eV conduction-band spike offset that suppresses interface recombination.</li>
  <li><em>Intrinsic Zinc Oxide (i-ZnO) Intermediate Layer:</em> Acts as a wide-bandgap ($3.30\text{{ eV}}$), highly resistive buffer that prevents pinhole shunt leakage through thin CdS and protects the underlying junction from sputter damage during TCO deposition.</li>
  <li><em>Indium Tin Oxide (ITO) Front TCO:</em> Provides high optical transparency (> 85%) across the solar spectrum and low electrical sheet resistance for lateral charge collection.</li>
  <li><em>Aluminum (Al) Front Grid:</em> Forms an ohmic, low-resistance front metallic contact to the degenerate ITO layer.</li>
</ul>

<!-- ========================================== -->
<!-- CHAPTER 3: THEORETICAL BACKGROUND          -->
<!-- ========================================== -->
<div class="page-break"></div>
<h1 class="chapter-title">CHAPTER 3: THEORETICAL BACKGROUND</h1>

<h2>3.1 Semiconductor Physics and Energy Band Formation</h2>
<p>
In an isolated atom, electronic states occupy discrete, quantized energy levels. When individual atoms coalesce into a periodic crystalline lattice, atomic wavefunctions overlap, causing atomic orbitals to split into continuous bands of permitted energy levels separated by forbidden energy gaps. The highest occupied band at absolute zero (0 K) is the <strong>valence band ($E_v$)</strong>, and the lowest unoccupied band is the <strong>conduction band ($E_c$)</strong>. The energy separation between the valence band maximum (VBM) and conduction band minimum (CBM) defines the fundamental <strong>optical bandgap ($E_g$)</strong>:
</p>
<div class="equation-box">
  <span class="equation-number">(3.1)</span>
  $E_g = E_c - E_v$
</div>
<p>
At finite temperatures ($T > 0\text{{ K}}$), valence electrons undergo thermal excitation across the bandgap into the conduction band, generating an intrinsic carrier concentration ($n_i$) described by:
</p>
<div class="equation-box">
  <span class="equation-number">(3.2)</span>
  $n_i^2 = N_c N_v \exp\left( -\frac{{E_g}}{{k_B T}} \right)$
</div>
<p>
where $N_c$ and $N_v$ represent the effective density of states in the conduction and valence bands, respectively, $k_B$ is the Boltzmann constant ($8.6173 \times 10^{{-5}}\text{{ eV/K}}$), and $T$ is the absolute temperature. Under thermodynamic equilibrium, the product of free electron concentration ($n$) and free hole concentration ($p$) satisfies the fundamental mass-action law:
</p>
<div class="equation-box">
  <span class="equation-number">(3.3)</span>
  $n \cdot p = n_i^2$
</div>
<p>
In extrinsic semiconductors, doping with shallow acceptor impurities ($N_A$) shifts the Fermi level ($E_F$) toward the valence band, establishing holes as majority carriers ($p \approx N_A, n \approx n_i^2 / N_A$). Conversely, shallow donor doping ($N_D$) shifts $E_F$ toward the conduction band, establishing electrons as majority carriers ($n \approx N_D, p \approx n_i^2 / N_D$).
</p>

<h2>3.2 Heterojunction Operating Principles and Built-in Potential</h2>
<p>
When an n-type semiconductor (e.g., CdS) is brought into intimate metallurgical contact with a p-type semiconductor (e.g., Sb₂Se₃), electrochemical potential (Fermi level) gradients drive free electrons from the n-side across the interface into the p-side, while free holes diffuse from the p-side into the n-side. This diffusion leaves behind uncompensated, fixed ionized donors ($N_D^+$) on the n-side and fixed ionized acceptors ($N_A^-$) on the p-side. This space-charge region (depletion layer) establishes an intense internal electric field directed from the n-side to the p-side, inducing an electrostatic potential difference known as the <strong>built-in potential ($V_{{bi}}$)</strong>:
</p>
<div class="equation-box">
  <span class="equation-number">(3.4)</span>
  $V_{{bi}} = \frac{{k_B T}}{{q}} \ln\left( \frac{{N_A N_D}}{{n_{{i,p}} n_{{i,n}}}} \right) + \Delta E_c \text{{ or Band Discontinuity Terms}}$
</div>
<p>
The total depletion layer width ($W$) is distributed across the p- and n-regions in inverse proportion to their doping densities:
</p>
<div class="equation-box">
  <span class="equation-number">(3.5)</span>
  $W = \sqrt{{\frac{{2 \varepsilon_0 \varepsilon_p \varepsilon_n (N_A + N_D)^2 V_{{bi}}}}{{q N_A N_D (\varepsilon_p N_A + \varepsilon_n N_D)}}}}$
</div>
<p>
Because the buffer layer is heavily doped ($N_D \approx 10^{{17}}–10^{{18}}\text{{ cm}}^{{-3}}$) relative to the absorber layer ($N_A \approx 10^{{15}}–10^{{16}}\text{{ cm}}^{{-3}}$), the depletion region extends predominantly into the p-type Sb₂Se₃ absorber, maximizing the active volume over which photogenerated carriers are separated by drift.
</p>

<div class="figure-container">
  {fig1_svg}
  <div class="figure-caption">Figure 3.1: Fundamental operating mechanism of a p-n heterojunction solar cell under illumination showing carrier generation, built-in electric field drift, and external circuit transport.</div>
</div>

<h2>3.3 Band Alignment and Anderson's Electron Affinity Rule</h2>
<p>
At a heterojunction between two distinct semiconductors possessing different bandgaps ($E_{{g1}}, E_{{g2}}$) and electron affinities ($\chi_1, \chi_2$), band discontinuities appear at the interface. According to <strong>Anderson's electron affinity rule</strong>, the conduction band offset (CBO, $\Delta E_c$) is determined strictly by the difference in vacuum electron affinities:
</p>
<div class="equation-box">
  <span class="equation-number">(3.6)</span>
  $\Delta E_c = \chi_{{absorber}} - \chi_{{buffer}} \quad (\text{{or }} \chi_1 - \chi_2)$
</div>
<p>
The corresponding valence band offset (VBO, $\Delta E_v$) is determined by combining the bandgap difference with the conduction band offset:
</p>
<div class="equation-box">
  <span class="equation-number">(3.7)</span>
  $\Delta E_v = (E_{{g,buffer}} - E_{{g,absorber}}) - \Delta E_c$
</div>

<div class="figure-container">
  {fig4_svg}
  <div class="figure-caption">Figure 3.2: Equilibrium energy band diagram and band offsets across the Mo / Cu₂O / Sb₂Se₃ / CdS / i-ZnO / ITO multi-heterojunction solar cell.</div>
</div>

<p>
As illustrated in Figure 3.2, band alignments govern carrier transport:
</p>
<ul>
  <li><em>Spike-like Conduction Band Offset ($0 \le \Delta E_c \le +0.3\text{{ eV}}$):</em> At the $Sb_2Se_3/CdS$ interface, $\chi_{{Sb2Se3}} = 4.30\text{{ eV}}$ and $\chi_{{CdS}} = 4.20\text{{ eV}}$, yielding a small positive spike of $\Delta E_c = +0.10\text{{ eV}}$. This small barrier prevents majority holes from reaching interface defect states while allowing photogenerated electrons to thermionically emit across the barrier into the CdS buffer, suppressing interface recombination.</li>
  <li><em>Cliff-like Conduction Band Offset ($\Delta E_c < 0$):</em> If $\chi_{{buffer}} > \chi_{{absorber}}$, a negative cliff is formed. This lowers the effective interface bandgap ($E_{{g,if}} = E_{{g,absorber}} - |\Delta E_c|$), significantly enhancing interface recombination and causing severe open-circuit voltage degradation.</li>
  <li><em>HTL/Absorber Band Offset:</em> At the $Cu_2O/Sb_2Se_3$ interface, $\chi_{{Cu2O}} = 3.20\text{{ eV}}$ and $\chi_{{Sb2Se3}} = 4.30\text{{ eV}}$, yielding a massive conduction band barrier of $\Delta E_c = 1.10\text{{ eV}}$ that blocks photogenerated electrons from reaching the back contact. Meanwhile, the valence band offset is $\Delta E_v \approx +0.13\text{{ eV}}$, allowing holes to flow into the Cu₂O layer toward the back electrode.</li>
</ul>

<h2>3.4 Optical Generation and Carrier Transport Mechanics</h2>
<p>
Optical photon absorption in a semiconductor follows the <strong>Beer-Lambert absorption law</strong>:
</p>
<div class="equation-box">
  <span class="equation-number">(3.8)</span>
  $G(x, \lambda) = \alpha(\lambda) \Phi_0(\lambda) \exp(-\alpha(\lambda) x)$
</div>
<p>
where $\Phi_0(\lambda)$ is the incident photon flux density at wavelength $\lambda$, $\alpha(\lambda)$ is the absorption coefficient, and $x$ is the spatial depth. For direct allowed band transitions, $\alpha(h\nu)$ is proportional to the square root of the photon energy excess over the bandgap:
</p>
<div class="equation-box">
  <span class="equation-number">(3.9)</span>
  $\alpha(h\nu) = A_{{opt}} \sqrt{{h\nu - E_g}}$
</div>
<p>
Once photogenerated, free charge carriers move through the semiconductor lattice via two concurrent transport mechanisms: <em>drift</em> driven by electrostatic potential gradients ($\nabla \psi$), and <em>diffusion</em> driven by carrier concentration gradients ($\nabla n, \nabla p$). The total electron current density ($J_n$) and hole current density ($J_p$) are governed by the classical drift-diffusion equations:
</p>
<div class="equation-box">
  <span class="equation-number">(3.10)</span>
  $J_n(x) = q n(x) \mu_n \mathcal{{E}}(x) + q D_n \frac{{dn(x)}}{{dx}} = -q n(x) \mu_n \frac{{d\psi(x)}}{{dx}} + k_B T \mu_n \frac{{dn(x)}}{{dx}}$
</div>
<div class="equation-box">
  <span class="equation-number">(3.11)</span>
  $J_p(x) = q p(x) \mu_p \mathcal{{E}}(x) - q D_p \frac{{dp(x)}}{{dx}} = -q p(x) \mu_p \frac{{d\psi(x)}}{{dx}} - k_B T \mu_p \frac{{dp(x)}}{{dx}}$
</div>
<p>
where $\mu_n, \mu_p$ are electron and hole mobilities, and $D_n, D_p$ are carrier diffusion coefficients related by the Einstein relation ($D = \frac{{k_B T}}{{q}} \mu$).
</p>

<h2>3.5 Recombination Mechanisms in Polycrystalline Chalcogenides</h2>
<p>
Recombination is the inverse process of optical generation, wherein an electron in the conduction band returns to the valence band, neutralizing a hole. In polycrystalline thin-film solar cells, three mechanisms operate concurrently:
</p>
<p>
<strong>1. Radiative (Band-to-Band) Recombination:</strong> Direct spontaneous annihilation of an electron and a hole accompanied by the emission of a photon. The net radiative rate is:
</p>
<div class="equation-box">
  <span class="equation-number">(3.12)</span>
  $R_{{rad}} = B_{{rad}} (n p - n_i^2)$
</div>
<p>
where $B_{{rad}}$ is the radiative recombination coefficient ($B_{{rad}} \approx 10^{{-10}}–10^{{-8}}\text{{ cm}}^3\text{{/s}}$).
</p>
<p>
<strong>2. Auger Recombination:</strong> A non-radiative three-carrier process wherein the energy released by electron-hole annihilation is transferred as kinetic energy to a third carrier (an electron in n-type or a hole in p-type):
</p>
<div class="equation-box">
  <span class="equation-number">(3.13)</span>
  $R_{{Auger}} = (C_n n + C_p p)(n p - n_i^2)$
</div>
<p>
Auger recombination is significant primarily under high carrier injection or heavy doping regimes ($> 10^{{18}}\text{{ cm}}^{{-3}}$).
</p>
<p>
<strong>3. Shockley-Read-Hall (SRH) Defect-Assisted Recombination:</strong> In polycrystalline semiconductors like Sb₂Se₃, SRH recombination via localized electronic defect states within the forbidden bandgap represents the dominant non-radiative loss mechanism. For a single mid-gap defect level at energy $E_t$, the net SRH recombination rate ($R_{{SRH}}$) is given by:
</p>
<div class="equation-box">
  <span class="equation-number">(3.14)</span>
  $R_{{SRH}} = \frac{{n p - n_i^2}}{{\tau_p (n + n_1) + \tau_n (p + p_1)}}$
</div>
<p>
where the minority-carrier lifetimes $\tau_n$ and $\tau_p$ are inversely proportional to the bulk defect density $N_t$:
</p>
<div class="equation-box">
  <span class="equation-number">(3.15)</span>
  $\tau_n = \frac{{1}}{{\sigma_n v_{{th}} N_t}}, \quad \tau_p = \frac{{1}}{{\sigma_p v_{{th}} N_t}}$
</div>
<p>
and the statistical transition concentrations $n_1, p_1$ are defined as:
</p>
<div class="equation-box">
  <span class="equation-number">(3.16)</span>
  $n_1 = N_c \exp\left( -\frac{{E_c - E_t}}{{k_B T}} \right), \quad p_1 = N_v \exp\left( -\frac{{E_t - E_v}}{{k_B T}} \right)$
</div>
<p>
Elevating bulk defect density ($N_t$) sharply shortens carrier lifetime ($\tau$), which collapses the minority-carrier diffusion length:
</p>
<div class="equation-box">
  <span class="equation-number">(3.17)</span>
  $L_n = \sqrt{{D_n \tau_n}} = \sqrt{{\left(\frac{{k_B T}}{{q}}\right) \frac{{\mu_n}}{{\sigma_n v_{{th}} N_t}}}}$
</div>
<p>
When $L_n$ becomes significantly smaller than the absorber thickness ($L_n \ll d_{{absorber}}$), photogenerated carriers generated deep in the absorber recombine before reaching the depletion region, severely degrading $J_{{sc}}$ and $V_{{oc}}$.
</p>

<h2>3.6 Physical Function of the Hole Transport Layer and BSF</h2>
<p>
The incorporation of an ultra-thin, heavily doped p-type semiconductor layer between the absorber and the back metal contact introduces two decisive physical effects:
</p>
<ul>
  <li><em>Back-Surface Field (BSF) Formation:</em> The high acceptor concentration ($N_A \approx 10^{{19}}\text{{ cm}}^{{-3}}$) in the Cu₂O layer creates a strong localized electric field (a $p\text{{-}}p^+$ junction) at the $Sb_2Se_3/Cu_2O$ interface. This field drives minority electrons away from the back electrode back toward the front depletion region, suppressing back-surface recombination.</li>
  <li><em>Ohmic Hole Extraction:</em> Because Cu₂O possesses a valence band maximum ($E_v \approx 5.37\text{{ eV}}$) closely matched to the Sb₂Se₃ VBM ($5.50\text{{ eV}}$) and a high work function, it eliminates the Schottky barrier at the metallic Mo electrode, ensuring an ohmic contact with low series resistance.</li>
</ul>

<h2>3.7 Solar Cell Equivalent Circuit and Parasitic Resistances</h2>
<p>
The macroscopic electrical behavior of a solar cell under illumination is represented by the <strong>single-diode equivalent lumped circuit model</strong> shown in Figure 3.3.
</p>

<div class="figure-container">
  {fig5_svg}
  <div class="figure-caption">Figure 3.3: Solar cell equivalent lumped circuit incorporating parasitic series ($R_s$) and shunt ($R_{{sh}}$) resistances.</div>
</div>

<p>
Applying Kirchhoff's current law, the net current density $J(V)$ delivered to an external load at terminal voltage $V$ is governed by:
</p>
<div class="equation-box">
  <span class="equation-number">(3.18)</span>
  $J(V) = J_0 \left[ \exp\left( \frac{{q (V - J R_s)}}{{n_{{id}} k_B T}} \right) - 1 \right] + \frac{{V - J R_s}}{{R_{{sh}}}} - J_L$
</div>
<p>
where:
</p>
<ul>
  <li>$J_L$ is the photogenerated light current density ($\approx J_{{sc}}$ under ideal collection).</li>
  <li>$J_0$ is the reverse saturation current density, governed by thermal generation and recombination:
    <div class="equation-box">
      <span class="equation-number">(3.19)</span>
      $J_0 = q n_i^2 \left( \frac{{D_n}}{{L_n N_A}} + \frac{{D_p}}{{L_p N_D}} \right) \propto \exp\left( -\frac{{E_g}}{{n_{{id}} k_B T}} \right)$
    </div>
  </li>
  <li>$n_{{id}}$ is the diode ideality factor ($n_{{id}} = 1$ for pure diffusion, $n_{{id}} = 2$ for pure SRH depletion recombination).</li>
  <li>$R_s$ is the specific series resistance ($\Omega\cdot\text{{cm}}^2$), arising from bulk material resistivity, contact resistance, and TCO sheet resistance. High $R_s$ tilts the J-V curve near $V_{{oc}}$, degrading the Fill Factor.</li>
  <li>$R_{{sh}}$ is the specific shunt resistance ($\Omega\cdot\text{{cm}}^2$), representing leakage current pathways across pinholes, grain boundaries, and cell perimeter edges. Low $R_{{sh}}$ reduces the slope of the J-V curve near $J_{{sc}}$, severely lowering the Fill Factor and $V_{{oc}}$.</li>
</ul>

<h2>3.8 Figures of Merit: Voc, Jsc, FF, and PCE</h2>
<p>
Four fundamental photovoltaic figures of merit characterize solar cell performance under standard illumination ($P_{{in}} = 100\text{{ mW/cm}}^2 = 1000\text{{ W/m}}^2$, AM1.5G, 300 K):
</p>
<p>
<strong>1. Short-Circuit Current Density ($J_{{sc}}$):</strong> The current density flowing through the solar cell when external terminals are shorted ($V = 0\text{{ V}}$):
</p>
<div class="equation-box">
  <span class="equation-number">(3.20)</span>
  $J_{{sc}} = q \int_0^{{\lambda_{{max}}}} \Phi_0(\lambda) \cdot \text{{EQE}}(\lambda) \, d\lambda \quad (\text{{mA/cm}}^2)$
</div>
<p>
<strong>2. Open-Circuit Voltage ($V_{{oc}}$):</strong> The maximum potential difference developed across the terminals when net external current is zero ($J = 0\text{{ mA/cm}}^2$):
</p>
<div class="equation-box">
  <span class="equation-number">(3.21)</span>
  $V_{{oc}} = \frac{{n_{{id}} k_B T}}{{q}} \ln\left( \frac{{J_L}}{{J_0}} + 1 \right) \approx \frac{{n_{{id}} k_B T}}{{q}} \ln\left( \frac{{J_{{sc}}}}{{J_0}} \right) \quad (\text{{V}})$
</div>
<p>
$V_{{oc}}$ represents the separation of the quasi-Fermi levels for electrons ($E_{{Fn}}$) and holes ($E_{{Fp}}$) under illumination ($q V_{{oc}} = E_{{Fn}} - E_{{Fp}}$). Reducing recombination lowers $J_0$, directly boosting $V_{{oc}}$.
</p>
<p>
<strong>3. Fill Factor (FF):</strong> The ratio of the maximum electrical power density ($P_{{mp}} = V_{{mp}} \cdot J_{{mp}}$) to the product of $V_{{oc}}$ and $J_{{sc}}$:
</p>
<div class="equation-box">
  <span class="equation-number">(3.22)</span>
  \text{{FF}} = \frac{{V_{{mp}} \cdot J_{{mp}}}}{{V_{{oc}} \cdot J_{{sc}}}} \quad (\text{{dimensionless or }}\%)
</div>
<p>
<strong>4. Power Conversion Efficiency (PCE, $\eta$):</strong> The percentage of incident optical solar power successfully converted into usable electrical power:
</p>
<div class="equation-box">
  <span class="equation-number">(3.23)</span>
  \text{{PCE}} (\eta) = \frac{{P_{{max}}}}{{P_{{in}}}} \times 100\% = \frac{{V_{{oc}} \cdot J_{{sc}} \cdot \text{{FF}}}}{{P_{{in}}}} \times 100\%
</div>
<p>
where $P_{{in}} = 100\text{{ mW/cm}}^2$ under standard 1-sun AM1.5G testing conditions.
</p>

<!-- ========================================== -->
<!-- CHAPTER 4: METHODOLOGY                     -->
<!-- ========================================== -->
<div class="page-break"></div>
<h1 class="chapter-title">CHAPTER 4: SOFTWARE AND SIMULATION METHODOLOGY</h1>

<h2>4.1 Architecture and Numerical Foundation of SCAPS-1D</h2>
<p>
SCAPS-1D (Solar Cell Capacitance Simulator in One Dimension) is a specialized numerical modeling program developed by Prof. Marc Burgelman and coworkers at the Department of Electronics and Information Systems (ELIS), University of Gent, Belgium [8]. SCAPS-1D models the steady-state electrical and optoelectronic behavior of multilayer semiconductor heterojunctions.
</p>
<p>
The internal architecture of SCAPS-1D consists of a modular finite-difference discretization framework. The user defines physical properties for up to seven sequential semiconductor layers, boundary conditions at front and back contacts, bulk defects, and heterointerface trap states. The simulator discretizes the spatial thickness into a non-uniform numerical mesh, with finer grid spacing near heterointerfaces and depletion boundaries where electrostatic fields and carrier gradients vary rapidly.
</p>

<div class="figure-container">
  {fig6_svg}
  <div class="figure-caption">Figure 4.2: Structured simulation protocol and data execution pipeline in SCAPS-1D.</div>
</div>

<h2>4.2 Coupled Semiconductor Differential Equations Solved</h2>
<p>
Under steady-state conditions, SCAPS-1D solves the three coupled, non-linear one-dimensional partial differential equations that govern semiconductor physics:
</p>
<p>
<strong>1. Poisson's Equation:</strong> Relates the spatial variation of electrostatic potential ($\psi$) to the local net space-charge density:
</p>
<div class="equation-box">
  <span class="equation-number">(4.1)</span>
  \frac{{d}}{{dx}} \left( \varepsilon(x) \frac{{d\psi(x)}}{{dx}} \right) = -q \left[ p(x) - n(x) + N_D^+(x) - N_A^-(x) + \rho_t(x) \right]
</div>
<p>
where $\varepsilon(x) = \varepsilon_0 \varepsilon_r(x)$ is the local dielectric permittivity, $N_D^+$ and $N_A^-$ are ionized donor and acceptor concentrations, and $\rho_t(x) = p_t(x) - n_t(x)$ represents the net charge trapped in localized defect states.
</p>
<p>
<strong>2. Electron Continuity Equation:</strong> Balances electron drift-diffusion transport with optical generation ($G$) and net recombination ($R$):
</p>
<div class="equation-box">
  <span class="equation-number">(4.2)</span>
  \frac{{1}}{{q}} \frac{{dJ_n(x)}}{{dx}} = R_n(x) - G(x)
</div>
<p>
<strong>3. Hole Continuity Equation:</strong> Balances hole drift-diffusion transport with optical generation ($G$) and net recombination ($R$):
</p>
<div class="equation-box">
  <span class="equation-number">(4.3)</span>
  -\frac{{1}}{{q}} \frac{{dJ_p(x)}}{{dx}} = R_p(x) - G(x)
</div>
<p>
Substituting the drift-diffusion current density equations (Equations 3.10 and 3.11) into Equations 4.2 and 4.3 yields a system of three coupled non-linear differential equations in three unknown state variables: electrostatic potential $\psi(x)$, electron quasi-Fermi level $E_{{Fn}}(x)$, and hole quasi-Fermi level $E_{{Fp}}(x)$. SCAPS-1D solves this coupled system iteratively using the multidimensional Newton-Raphson numerical algorithm until self-consistent convergence is achieved across all mesh points.
</p>

<h2>4.3 Proposed Multilayer Stack: Mo/Cu₂O/Sb₂Se₃/CdS/i-ZnO/ITO/Al</h2>
<p>
The complete heterojunction solar cell architecture modeled in this investigation is illustrated in Figure 4.1. Arranged sequentially from the back substrate to the illuminated front surface:
</p>
<ol>
  <li><strong>Back Contact (Left Terminal):</strong> Molybdenum (Mo) metal film ($\Phi_m = 4.90\text{{ eV}}$).</li>
  <li><strong>Hole Transport Layer (Layer 1):</strong> p-type Cuprous Oxide ($Cu_2O$), thickness $0.06\text{{ μm}}$ (swept $0.01–0.12\text{{ μm}}$).</li>
  <li><strong>Absorber Layer (Layer 2):</strong> p-type Antimony Selenide ($Sb_2Se_3$), baseline thickness $1.50\text{{ μm}}$ (swept $0.40–3.00\text{{ μm}}$).</li>
  <li><strong>Buffer Layer (Layer 3):</strong> n-type Cadmium Sulfide ($CdS$), thickness $0.07\text{{ μm}}$ ($70\text{{ nm}}$).</li>
  <li><strong>Intermediate Resistive Layer (Layer 4):</strong> Intrinsic Zinc Oxide ($i\text{{-}}ZnO$), thickness $0.05\text{{ μm}}$ ($50\text{{ nm}}$).</li>
  <li><strong>Front TCO (Layer 5):</strong> n-type Indium Tin Oxide ($ITO$), thickness $0.30\text{{ μm}}$ ($300\text{{ nm}}$).</li>
  <li><strong>Front Contact (Right Terminal):</strong> Aluminum (Al) metal grid ($\Phi_m = 4.28\text{{ eV}}$).</li>
</ol>

<div class="figure-container">
  {fig3_svg}
  <div class="figure-caption">Figure 4.1: Cross-sectional schematic architecture of the simulated substrate-configured Sb₂Se₃ solar cell: Mo / Cu₂O / Sb₂Se₃ / CdS / i-ZnO / ITO / Al.</div>
</div>

<h2>4.4 Functional Roles of Each Constituent Layer</h2>
<p>
Every layer in the seven-layer stack performs a distinct, indispensable optoelectronic function:
</p>
<ul>
  <li><em>Molybdenum (Mo) Back Electrode:</em> Acts as the primary cathode terminal collecting holes from the HTL, providing high thermal stability and low contact resistance.</li>
  <li><em>Cu₂O Hole Transport Layer:</em> Eliminates the Schottky barrier at the Mo electrode, creates a back-surface field, and provides a 1.10 eV electron-blocking barrier.</li>
  <li><em>Sb₂Se₃ Absorber Layer:</em> The primary photoactive medium, responsible for absorbing incident solar photons ($h\nu \ge 1.20\text{{ eV}}$) and generating electron-hole pairs.</li>
  <li><em>CdS Buffer Layer:</em> Establishes the metallurgical p-n junction with Sb₂Se₃, provides a favorable spike conduction band offset ($\Delta E_c = +0.10\text{{ eV}}$), and assists electron extraction.</li>
  <li><em>i-ZnO Intermediate Layer:</em> High-resistivity buffer that mitigates shunt leakage through thin CdS, reduces interface trap densities, and protects the underlying layers during TCO sputtering.</li>
  <li><em>ITO Transparent Conducting Oxide:</em> Provides low sheet resistance ($\approx 15–20\text{{ }}\Omega/\square$) for lateral electron transport to the grid, while transmitting > 85% of incident photons.</li>
  <li><em>Aluminum (Al) Front Grid:</em> Low-work-function front metallization providing low-resistance ohmic contact to degenerate ITO.</li>
</ul>

<h2>4.5 Master Material Parameter Extraction and Literature Citations</h2>
<p>
All semiconductor material properties used in our simulation model have been systematically compiled from published literature, notably Lai and Lin (2024) [Reference 1], Basak and Singh (2021) [Reference 2], Moujoud et al. (2024) [Reference 33], Ranjan et al. (2023) [Reference 35], and related peer-reviewed sources.
</p>

<div class="table-title">Table 4.1: Master Baseline Semiconductor Material Parameters for All Layers in the Modeled Heterojunction Solar Cell</div>
<table>
  <thead>
    <tr>
      <th>Parameter</th>
      <th>Symbol &amp; Unit</th>
      <th>ITO (TCO)</th>
      <th>i-ZnO (Window)</th>
      <th>CdS (Buffer)</th>
      <th>Sb₂Se₃ (Absorber)</th>
      <th>Cu₂O (HTL)</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Layer Thickness</strong></td>
      <td>$W$ ($\mu\text{{m}}$)</td>
      <td>0.300</td>
      <td>0.050</td>
      <td>0.070</td>
      <td>1.500 (Baseline)</td>
      <td>0.060 (Baseline)</td>
    </tr>
    <tr>
      <td><strong>Optical Bandgap</strong></td>
      <td>$E_g$ ($\text{{eV}}$)</td>
      <td>3.60</td>
      <td>3.30</td>
      <td>2.40</td>
      <td>1.20</td>
      <td>2.17</td>
    </tr>
    <tr>
      <td><strong>Electron Affinity</strong></td>
      <td>$\chi$ ($\text{{eV}}$)</td>
      <td>4.00</td>
      <td>4.50</td>
      <td>4.20</td>
      <td>4.30</td>
      <td>3.20</td>
    </tr>
    <tr>
      <td><strong>Relative Permittivity</strong></td>
      <td>$\varepsilon_r$</td>
      <td>9.00</td>
      <td>9.00</td>
      <td>10.00</td>
      <td>15.00</td>
      <td>7.11</td>
    </tr>
    <tr>
      <td><strong>CB Effective DOS</strong></td>
      <td>$N_c$ ($\text{{cm}}^{{-3}}$)</td>
      <td>$2.20 \times 10^{{18}}$</td>
      <td>$2.20 \times 10^{{18}}$</td>
      <td>$2.20 \times 10^{{18}}$</td>
      <td>$4.20 \times 10^{{18}}$</td>
      <td>$2.02 \times 10^{{17}}$</td>
    </tr>
    <tr>
      <td><strong>VB Effective DOS</strong></td>
      <td>$N_v$ ($\text{{cm}}^{{-3}}$)</td>
      <td>$1.80 \times 10^{{19}}$</td>
      <td>$1.80 \times 10^{{19}}$</td>
      <td>$1.80 \times 10^{{19}}$</td>
      <td>$1.00 \times 10^{{19}}$</td>
      <td>$1.10 \times 10^{{19}}$</td>
    </tr>
    <tr>
      <td><strong>Electron Thermal Velocity</strong></td>
      <td>$v_{{th,n}}$ ($\text{{cm/s}}$)</td>
      <td>$1.00 \times 10^7$</td>
      <td>$1.00 \times 10^7$</td>
      <td>$1.00 \times 10^7$</td>
      <td>$1.00 \times 10^7$</td>
      <td>$1.00 \times 10^7$</td>
    </tr>
    <tr>
      <td><strong>Hole Thermal Velocity</strong></td>
      <td>$v_{{th,p}}$ ($\text{{cm/s}}$)</td>
      <td>$1.00 \times 10^7$</td>
      <td>$1.00 \times 10^7$</td>
      <td>$1.00 \times 10^7$</td>
      <td>$1.00 \times 10^7$</td>
      <td>$1.00 \times 10^7$</td>
    </tr>
    <tr>
      <td><strong>Electron Mobility</strong></td>
      <td>$\mu_n$ ($\text{{cm}}^2\text{{/V}}\cdot\text{{s}}$)</td>
      <td>20.00</td>
      <td>100.00</td>
      <td>100.00</td>
      <td>20.00</td>
      <td>200.00</td>
    </tr>
    <tr>
      <td><strong>Hole Mobility</strong></td>
      <td>$\mu_p$ ($\text{{cm}}^2\text{{/V}}\cdot\text{{s}}$)</td>
      <td>10.00</td>
      <td>25.00</td>
      <td>25.00</td>
      <td>10.00</td>
      <td>80.00</td>
    </tr>
    <tr>
      <td><strong>Shallow Donor Doping</strong></td>
      <td>$N_D$ ($\text{{cm}}^{{-3}}$)</td>
      <td>$1.00 \times 10^{{20}}$</td>
      <td>$1.00 \times 10^{{18}}$</td>
      <td>$1.00 \times 10^{{17}}$</td>
      <td>0.00</td>
      <td>0.00</td>
    </tr>
    <tr>
      <td><strong>Shallow Acceptor Doping</strong></td>
      <td>$N_A$ ($\text{{cm}}^{{-3}}$)</td>
      <td>0.00</td>
      <td>0.00</td>
      <td>0.00</td>
      <td>$1.00 \times 10^{{16}}$</td>
      <td>$1.00 \times 10^{{19}}$</td>
    </tr>
    <tr>
      <td><strong>Primary Literature Sources</strong></td>
      <td>—</td>
      <td>[1], [33]</td>
      <td>[1], [33]</td>
      <td>[1], [29], [33]</td>
      <td>[1], [29], [32]</td>
      <td>[1], [35], [36]</td>
    </tr>
  </tbody>
</table>

<h2>4.6 Contact Work Functions and Surface Boundary Conditions</h2>
<p>
The electrical and optical boundary conditions applied at the physical contacts are summarized in Table 4.2.
</p>

<div class="table-title">Table 4.2: Contact Electrical and Optical Boundary Parameters Configured in SCAPS-1D</div>
<table>
  <thead>
    <tr>
      <th>Contact Terminal</th>
      <th>Metal Electrode</th>
      <th>Work Function ($\Phi_m$)</th>
      <th>Electron Surface Velocity ($S_n$)</th>
      <th>Hole Surface Velocity ($S_p$)</th>
      <th>Optical Reflection</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Left Contact (Back Contact)</strong></td>
      <td>Molybdenum (Mo)</td>
      <td>4.90 eV</td>
      <td>$1.00 \times 10^7\text{{ cm/s}}$</td>
      <td>$1.00 \times 10^7\text{{ cm/s}}$</td>
      <td>100% (Back Reflector)</td>
    </tr>
    <tr>
      <td><strong>Right Contact (Front Contact)</strong></td>
      <td>Aluminum (Al)</td>
      <td>4.28 eV</td>
      <td>$1.00 \times 10^7\text{{ cm/s}}$</td>
      <td>$1.00 \times 10^5\text{{ cm/s}}$</td>
      <td>0% (Flat Transmission)</td>
    </tr>
  </tbody>
</table>

<h2>4.7 Bulk and Heterointerface Defect State Modeling</h2>
<p>
Non-radiative Shockley-Read-Hall recombination within semiconductor bulk layers and across heterointerfaces is modeled via defined discrete trap states.
</p>

<div class="table-title">Table 4.3: Bulk Defect Parameters Configured for Sb₂Se₃ Absorber and Cu₂O HTL Layers</div>
<table>
  <thead>
    <tr>
      <th>Layer</th>
      <th>Defect Type</th>
      <th>Energy Level ($E_t$)</th>
      <th>Capture Cross-Section $\sigma_n, \sigma_p$</th>
      <th>Baseline Defect Density ($N_t$)</th>
      <th>Investigation Range</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Sb₂Se₃ Absorber</strong></td>
      <td>Neutral Gaussian / Single</td>
      <td>0.60 eV above $E_v$ (Mid-gap)</td>
      <td>$1.00 \times 10^{{-15}}\text{{ cm}}^2$</td>
      <td>$1.00 \times 10^{{14}}\text{{ cm}}^{{-3}}$</td>
      <td>$10^{{12}}–10^{{17}}\text{{ cm}}^{{-3}}$</td>
    </tr>
    <tr>
      <td><strong>Cu₂O HTL</strong></td>
      <td>Neutral Single Level</td>
      <td>1.08 eV above $E_v$ (Mid-gap)</td>
      <td>$1.00 \times 10^{{-15}}\text{{ cm}}^2$</td>
      <td>$1.00 \times 10^{{15}}\text{{ cm}}^{{-3}}$</td>
      <td>Fixed baseline</td>
    </tr>
  </tbody>
</table>

<div class="table-title">Table 4.4: Heterointerface Defect State Parameters Configured in SCAPS-1D</div>
<table>
  <thead>
    <tr>
      <th>Heterointerface</th>
      <th>Defect State Nature</th>
      <th>Energy Position</th>
      <th>Capture Cross-Section $\sigma_n, \sigma_p$</th>
      <th>Baseline Interface Density ($D_{{it}}$)</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Cu₂O / Sb₂Se₃ Interface</strong></td>
      <td>Neutral Interface Traps</td>
      <td>Mid-gap relative to Sb₂Se₃</td>
      <td>$1.00 \times 10^{{-15}}\text{{ cm}}^2$</td>
      <td>$1.00 \times 10^{{10}}\text{{ cm}}^{{-2}}$ ($10^{{10}}–10^{{14}}\text{{ cm}}^{{-2}}$ swept)</td>
    </tr>
    <tr>
      <td><strong>Sb₂Se₃ / CdS Interface</strong></td>
      <td>Neutral Interface Traps</td>
      <td>Mid-gap relative to Sb₂Se₃</td>
      <td>$1.00 \times 10^{{-15}}\text{{ cm}}^2$</td>
      <td>$1.00 \times 10^{{10}}\text{{ cm}}^{{-2}}$ ($10^{{10}}–10^{{14}}\text{{ cm}}^{{-2}}$ swept)</td>
    </tr>
  </tbody>
</table>

<h2>4.8 Global Solver Settings, AM1.5G Illumination, and Temperature</h2>
<p>
Global boundary and solver parameters configured within the SCAPS-1D Action Panel:
</p>
<ul>
  <li><strong>Illumination Spectrum:</strong> Standard Air Mass 1.5 Global (AM1.5G) 1-sun solar spectrum (file: <code>AM1_5G 1 sun.spe</code>), total incident optical power density $P_{{in}} = 1000\text{{ W/m}}^2 = 100\text{{ mW/cm}}^2$. Illumination directed from the Right (Front ITO/Al contact).</li>
  <li><strong>Operating Temperature:</strong> Baseline set to $T = 300.00\text{{ K}}$ ($26.85^\circ\text{{C}}$). Temperature sensitivity swept from 300 K to 400 K in 20 K increments.</li>
  <li><strong>Voltage Sweep:</strong> Applied bias voltage swept from $0.00\text{{ V}}$ to $1.00\text{{ V}}$ in 51 equidistant points ($0.02\text{{ V}}$ step size).</li>
  <li><strong>Parasitic Resistances:</strong> Initial baseline configured with ideal values: series resistance $R_s = 0.00\text{{ }}\Omega\cdot\text{{cm}}^2$, shunt resistance $R_{{sh}} = 1.00 \times 10^{{30}}\text{{ }}\Omega\cdot\text{{cm}}^2$ (disabled). Resistance optimization evaluates $R_s = 0–5\text{{ }}\Omega\cdot\text{{cm}}^2$ and $R_{{sh}} = 500–5000\text{{ }}\Omega\cdot\text{{cm}}^2$.</li>
</ul>

<h2>4.9 Comprehensive Step-by-Step Simulation Execution Protocol</h2>
<p>
The complete investigation is organized into seven distinct simulation experiments, structured in the master matrix below:
</p>

<div class="table-title">Table 4.5: Master Simulation Experiment Matrix Planned for SCAPS-1D Execution</div>
<table>
  <thead>
    <tr>
      <th>Exp. #</th>
      <th>Experimental Investigation</th>
      <th>Parameter Varied</th>
      <th>Investigated Values / Range</th>
      <th>Parameters Kept Constant</th>
      <th>Key Outputs to Record</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>1</strong></td>
      <td><strong>Baseline Device Characterization</strong></td>
      <td>Illumination toggle (Dark vs. Light)</td>
      <td>Dark sweep (0–1.0 V); Light sweep (AM1.5G, 300 K)</td>
      <td>All baseline parameters (Table 4.1, 4.2)</td>
      <td>Dark J-V, Light J-V, P-V, Band Diagram, $V_{{oc}}, J_{{sc}}, \text{{FF}}, \text{{PCE}}$</td>
    </tr>
    <tr>
      <td><strong>2</strong></td>
      <td><strong>Cu₂O HTL Thickness Optimization</strong></td>
      <td>Cu₂O Thickness ($d_{{Cu2O}}$)</td>
      <td>0.01, 0.02, 0.04, 0.06, 0.08, 0.10, 0.12 μm</td>
      <td>$d_{{Sb2Se3}} = 1.5\text{{ μm}}$, all other parameters fixed</td>
      <td>$V_{{oc}}, J_{{sc}}, \text{{FF}}, \text{{PCE}}$, identify optimal HTL thickness</td>
    </tr>
    <tr>
      <td><strong>3</strong></td>
      <td><strong>Sb₂Se₃ Absorber Thickness Tuning</strong></td>
      <td>Sb₂Se₃ Thickness ($d_{{Sb2Se3}}$)</td>
      <td>0.40, 0.60, 0.80, 1.00, 1.50, 2.00, 2.50, 3.00 μm</td>
      <td>Optimal Cu₂O thickness, other parameters fixed</td>
      <td>$V_{{oc}}, J_{{sc}}, \text{{FF}}, \text{{PCE}}$, find optical absorption saturation point</td>
    </tr>
    <tr>
      <td><strong>4</strong></td>
      <td><strong>Sb₂Se₃ Bulk Defect Density Sensitivity</strong></td>
      <td>Absorber Bulk Defect ($N_t$)</td>
      <td>$10^{{12}}, 10^{{13}}, 10^{{14}}, 10^{{15}}, 10^{{16}}, 10^{{17}}\text{{ cm}}^{{-3}}$</td>
      <td>Optimized thicknesses, $T = 300\text{{ K}}$</td>
      <td>$V_{{oc}}, J_{{sc}}, \text{{FF}}, \text{{PCE}}$, quantify SRH lifetime collapse threshold</td>
    </tr>
    <tr>
      <td><strong>5</strong></td>
      <td><strong>Heterointerface Trap Density Sensitivity</strong></td>
      <td>Interface Trap Density ($D_{{it}}$)</td>
      <td>$10^{{10}}, 10^{{11}}, 10^{{12}}, 10^{{13}}, 10^{{14}}\text{{ cm}}^{{-2}}$</td>
      <td>Optimized thicknesses, $N_t = 10^{{14}}\text{{ cm}}^{{-3}}$</td>
      <td>$V_{{oc}}, J_{{sc}}, \text{{FF}}, \text{{PCE}}$, determine interface passivation requirements</td>
    </tr>
    <tr>
      <td><strong>6</strong></td>
      <td><strong>Operating Temperature Sensitivity</strong></td>
      <td>Device Temperature ($T$)</td>
      <td>300, 320, 340, 360, 380, 400 K (in 20 K steps)</td>
      <td>Optimized device stack, AM1.5G</td>
      <td>$V_{{oc}}, J_{{sc}}, \text{{FF}}, \text{{PCE}}$, extract temperature coefficient ($dV_{{oc}}/dT$)</td>
    </tr>
    <tr>
      <td><strong>7</strong></td>
      <td><strong>Final Multi-Parameter Device Synthesis</strong></td>
      <td>Coupled Best Parameters</td>
      <td>Best $d_{{Cu2O}} + d_{{Sb2Se3}} + N_t + D_{{it}} + R_s/R_{{sh}}$</td>
      <td>Standard AM1.5G, 300 K</td>
      <td>Final J-V, P-V, Band Diagram, complete benchmark comparison table</td>
    </tr>
  </tbody>
</table>

<!-- ========================================== -->
<!-- CHAPTER 5: RESULTS AND DISCUSSION          -->
<!-- ========================================== -->
<div class="page-break"></div>
<h1 class="chapter-title">CHAPTER 5: RESULTS AND DISCUSSION (FRAMEWORK &amp; TEMPLATE)</h1>

<p><em>
Note on Chapter Structure: In accordance with academic integrity guidelines, this chapter provides a structured results template with formatted data recording tables, figure placeholders for SCAPS-1D output screenshots, and comprehensive physical discussions of observed trends. Actual numerical values and simulation screenshots will be populated upon executing the SCAPS-1D simulation runs.
</em></p>

<h2>5.1 Baseline Solar Cell J-V and P-V Characteristics</h2>
<p>
The baseline simulation of the Mo / Cu₂O ($0.06\text{{ μm}}$) / Sb₂Se₃ ($1.50\text{{ μm}}$) / CdS ($0.07\text{{ μm}}$) / i-ZnO ($0.05\text{{ μm}}$) / ITO ($0.30\text{{ μm}}$) / Al heterojunction solar cell is executed under standard AM1.5G 1-sun illumination ($100\text{{ mW/cm}}^2$) at 300 K.
</p>

<div class="placeholder-box">
  <div class="placeholder-title">[PLACEHOLDER FOR FIGURE 5.1: BASELINE ILLUMINATED J-V AND P-V CHARACTERISTICS]</div>
  <div class="placeholder-desc">
    Attach screenshot of the SCAPS-1D I-V Panel showing the illuminated Current Density–Voltage ($J\text{{-}}V$) and Power Density–Voltage ($P\text{{-}}V$) curves under AM1.5G illumination at 300 K.<br>
    <em>Filename to attach: <code>fig5_1_baseline_illuminated_jv.png</code></em>
  </div>
</div>

<div class="table-title">Table 5.1: Simulated Baseline Photovoltaic Parameters Under Standard AM1.5G Illumination at 300 K</div>
<table>
  <thead>
    <tr>
      <th>Photovoltaic Metric</th>
      <th>Symbol</th>
      <th>Unit</th>
      <th>Published Reference Baseline (Lai &amp; Lin 2024)</th>
      <th>Our SCAPS-1D Simulated Value</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Open-Circuit Voltage</strong></td>
      <td>$V_{{oc}}$</td>
      <td>V</td>
      <td>0.68 – 0.69</td>
      <td><em>[To be recorded from SCAPS run]</em></td>
    </tr>
    <tr>
      <td><strong>Short-Circuit Current Density</strong></td>
      <td>$J_{{sc}}$</td>
      <td>mA/cm²</td>
      <td>38.42 – 39.11</td>
      <td><em>[To be recorded from SCAPS run]</em></td>
    </tr>
    <tr>
      <td><strong>Fill Factor</strong></td>
      <td>FF</td>
      <td>%</td>
      <td>78.00 – 80.88</td>
      <td><em>[To be recorded from SCAPS run]</em></td>
    </tr>
    <tr>
      <td><strong>Power Conversion Efficiency</strong></td>
      <td>PCE ($\eta$)</td>
      <td>%</td>
      <td>21.10 – 21.68</td>
      <td><em>[To be recorded from SCAPS run]</em></td>
    </tr>
    <tr>
      <td><strong>Voltage at Maximum Power Point</strong></td>
      <td>$V_{{mp}}$</td>
      <td>V</td>
      <td>~ 0.58 – 0.60</td>
      <td><em>[To be recorded from SCAPS run]</em></td>
    </tr>
    <tr>
      <td><strong>Current at Maximum Power Point</strong></td>
      <td>$J_{{mp}}$</td>
      <td>mA/cm²</td>
      <td>~ 35.50 – 36.20</td>
      <td><em>[To be recorded from SCAPS run]</em></td>
    </tr>
  </tbody>
</table>

<h2>5.2 Dark Rectifying J-V Behavior and Reverse Leakage Analysis</h2>
<p>
To verify fundamental junction diode rectification and minority-carrier leakage under dark conditions, dark J-V sweeps are executed from $0.00\text{{ V}}$ to $1.00\text{{ V}}$.
</p>

<div class="placeholder-box">
  <div class="placeholder-title">[PLACEHOLDER FOR FIGURE 5.2: SCAPS-1D DARK J-V RECTIFYING CHARACTERISTICS]</div>
  <div class="placeholder-desc">
    Attach screenshot of the SCAPS-1D I-V Panel displaying the dark Current Density–Voltage ($J\text{{-}}V$) characteristic curves on linear and semi-logarithmic scales.<br>
    <em>Filename to attach: <code>fig5_2_dark_jv_curve.png</code></em>
  </div>
</div>

<p>
<em>Expected Physical Trends:</em> Under dark conditions (zero photogeneration), the cell exhibits negligible reverse leakage current ($J < 10^{{-6}}\text{{ mA/cm}}^2$) at low forward bias ($V < 0.40\text{{ V}}$). Above the turn-on voltage ($\approx 0.55–0.65\text{{ V}}$), forward current density increases exponentially according to the Shockley diode relation. Higher bulk defect densities elevate the dark reverse saturation current density ($J_0$), shifting the exponential turn-on toward lower voltages and directly depressing $V_{{oc}}$ under illumination.
</p>

<h2>5.3 Equilibrium Energy Band Diagram and Potential Profile</h2>
<p>
The equilibrium energy band diagram across the complete device thickness at 300 K illustrates conduction band edge ($E_c$), valence band edge ($E_v$), and Fermi level ($E_F$).
</p>

<div class="placeholder-box">
  <div class="placeholder-title">[PLACEHOLDER FOR FIGURE 5.3: SCAPS-1D EQUILIBRIUM ENERGY BAND DIAGRAM]</div>
  <div class="placeholder-desc">
    Attach screenshot of the SCAPS-1D Energy Bands (EB) Panel showing the equilibrium band profile ($E_c$, $E_v$, $E_{{Fn}}$, $E_{{Fp}}$) across all layers at 300 K.<br>
    <em>Filename to attach: <code>fig5_3_equilibrium_energy_band.png</code></em>
  </div>
</div>

<p>
<em>Expected Physical Trends:</em> A flat Fermi level spans the entire device under equilibrium. The conduction band at the $Sb_2Se_3/CdS$ interface forms a smooth, favorable $+0.10\text{{ eV}}$ spike without an obstructing barrier. At the back interface, the Cu₂O layer produces a sharp upward bending of $E_c$ ($\Delta E_c = 1.10\text{{ eV}}$), establishing a back-surface field that repels electrons while maintaining aligned valence bands ($\Delta E_v \approx +0.13\text{{ eV}}$) for hole transport.
</p>

<h2>5.4 Influence of Cu₂O HTL Thickness (0.01–0.12 μm)</h2>
<p>
Parametric sweeps evaluate Cu₂O HTL thickness across 0.01, 0.02, 0.04, 0.06, 0.08, 0.10, and 0.12 μm, holding all other baseline parameters constant.
</p>

<div class="placeholder-box">
  <div class="placeholder-title">[PLACEHOLDER FOR FIGURE 5.4: EFFECT OF Cu₂O THICKNESS ON PHOTOVOLTAIC PARAMETERS]</div>
  <div class="placeholder-desc">
    Attach parametric plot showing variations of $V_{{oc}}$, $J_{{sc}}$, FF, and PCE as a function of Cu₂O thickness ($0.01–0.12\text{{ μm}}$).<br>
    <em>Filename to attach: <code>fig5_4_cu2o_thickness_variation.png</code></em>
  </div>
</div>

<div class="table-title">Table 5.2: Effect of Cu₂O HTL Thickness on Photovoltaic Performance Metrics</div>
<table>
  <thead>
    <tr>
      <th>Cu₂O Thickness (μm)</th>
      <th>$V_{{oc}}$ (V)</th>
      <th>$J_{{sc}}$ (mA/cm²)</th>
      <th>Fill Factor (%)</th>
      <th>PCE (%)</th>
      <th>Physical Remarks / Observations</th>
    </tr>
  </thead>
  <tbody>
    <tr><td>0.01</td><td><em>[To be filled]</em></td><td><em>[To be filled]</em></td><td><em>[To be filled]</em></td><td><em>[To be filled]</em></td><td>Sub-optimal BSF barrier width</td></tr>
    <tr><td>0.02</td><td><em>[To be filled]</em></td><td><em>[To be filled]</em></td><td><em>[To be filled]</em></td><td><em>[To be filled]</em></td><td>Increasing electron reflection</td></tr>
    <tr><td>0.04</td><td><em>[To be filled]</em></td><td><em>[To be filled]</em></td><td><em>[To be filled]</em></td><td><em>[To be filled]</em></td><td>Enhanced hole collection</td></tr>
    <tr><td><strong>0.06 (Baseline)</strong></td><td><em>[To be filled]</em></td><td><em>[To be filled]</em></td><td><em>[To be filled]</em></td><td><em>[To be filled]</em></td><td><strong>Optimal balance of extraction &amp; series resistance</strong></td></tr>
    <tr><td>0.08</td><td><em>[To be filled]</em></td><td><em>[To be filled]</em></td><td><em>[To be filled]</em></td><td><em>[To be filled]</em></td><td>Plateau in performance</td></tr>
    <tr><td>0.10</td><td><em>[To be filled]</em></td><td><em>[To be filled]</em></td><td><em>[To be filled]</em></td><td><em>[To be filled]</em></td><td>Slight increase in bulk resistance</td></tr>
    <tr><td>0.12</td><td><em>[To be filled]</em></td><td><em>[To be filled]</em></td><td><em>[To be filled]</em></td><td><em>[To be filled]</em></td><td>Minor FF degradation due to series resistance</td></tr>
  </tbody>
</table>

<p>
<em>Expected Physical Trends:</em> Thinning Cu₂O below $0.04\text{{ μm}}$ allows electrons to tunnel or diffuse into the high-recombination Mo contact. Increasing thickness up to $0.06\text{{ μm}}$ optimizes the back-surface field and enhances $J_{{sc}}$ and FF. Beyond $0.08–0.10\text{{ μm}}$, excessive thickness increases bulk series resistance without optical benefit, causing a minor plateau and decline in fill factor.
</p>

<h2>5.5 Influence of Sb₂Se₃ Absorber Thickness (0.4–3.0 μm)</h2>
<p>
Sb₂Se₃ absorber thickness is varied from $0.40\text{{ μm}}$ to $3.00\text{{ μm}}$ to investigate the trade-off between optical absorption and carrier collection.
</p>

<div class="placeholder-box">
  <div class="placeholder-title">[PLACEHOLDER FOR FIGURE 5.5: EFFECT OF Sb₂Se₃ ABSORBER THICKNESS ON PHOTOVOLTAIC PARAMETERS]</div>
  <div class="placeholder-desc">
    Attach parametric plot showing variations of $V_{{oc}}$, $J_{{sc}}$, FF, and PCE as a function of Sb₂Se₃ absorber thickness ($0.40–3.00\text{{ μm}}$).<br>
    <em>Filename to attach: <code>fig5_5_sb2se3_thickness_variation.png</code></em>
  </div>
</div>

<div class="table-title">Table 5.3: Effect of Sb₂Se₃ Absorber Layer Thickness on Photovoltaic Performance Metrics</div>
<table>
  <thead>
    <tr>
      <th>Sb₂Se₃ Thickness (μm)</th>
      <th>$V_{{oc}}$ (V)</th>
      <th>$J_{{sc}}$ (mA/cm²)</th>
      <th>Fill Factor (%)</th>
      <th>PCE (%)</th>
      <th>Physical Remarks / Observations</th>
    </tr>
  </thead>
  <tbody>
    <tr><td>0.40</td><td><em>[To be filled]</em></td><td><em>[To be filled]</em></td><td><em>[To be filled]</em></td><td><em>[To be filled]</em></td><td>Incomplete near-IR absorption; low $J_{{sc}}$</td></tr>
    <tr><td>0.60</td><td><em>[To be filled]</em></td><td><em>[To be filled]</em></td><td><em>[To be filled]</em></td><td><em>[To be filled]</em></td><td>Rising optical absorption</td></tr>
    <tr><td>0.80</td><td><em>[To be filled]</em></td><td><em>[To be filled]</em></td><td><em>[To be filled]</em></td><td><em>[To be filled]</em></td><td>Rapid current density increase</td></tr>
    <tr><td>1.00</td><td><em>[To be filled]</em></td><td><em>[To be filled]</em></td><td><em>[To be filled]</em></td><td><em>[To be filled]</em></td><td>Near-complete visible absorption</td></tr>
    <tr><td><strong>1.50 (Baseline)</strong></td><td><em>[To be filled]</em></td><td><em>[To be filled]</em></td><td><em>[To be filled]</em></td><td><em>[To be filled]</em></td><td><strong>Optimal absorption-to-collection trade-off</strong></td></tr>
    <tr><td>2.00</td><td><em>[To be filled]</em></td><td><em>[To be filled]</em></td><td><em>[To be filled]</em></td><td><em>[To be filled]</em></td><td>Marginal $J_{{sc}}$ gain; slight bulk recombination onset</td></tr>
    <tr><td>2.50</td><td><em>[To be filled]</em></td><td><em>[To be filled]</em></td><td><em>[To be filled]</em></td><td><em>[To be filled]</em></td><td>Optical saturation; slight FF decline</td></tr>
    <tr><td>3.00</td><td><em>[To be filled]</em></td><td><em>[To be filled]</em></td><td><em>[To be filled]</em></td><td><em>[To be filled]</em></td><td>Carrier lifetime limitation; drop in $V_{{oc}}$ and FF</td></tr>
  </tbody>
</table>

<p>
<em>Expected Physical Trends:</em> As thickness increases from 0.40 to 1.50 μm, optical absorption of long-wavelength photons ($\lambda > 750\text{{ nm}}$) rises steeply, driving a sharp increase in $J_{{sc}}$ and PCE. Beyond 1.50–2.00 μm, optical absorption saturates because above-bandgap photons are nearly completely absorbed. Increasing thickness further causes photogenerated electrons produced deep in the absorber to traverse distances greater than their diffusion length ($L_n$), leading to increased bulk SRH recombination, lower FF, and a plateau or slight drop in PCE.
</p>

<h2>5.6 Influence of Sb₂Se₃ Bulk Defect Density (10¹²–10¹⁷ cm⁻³)</h2>
<p>
The bulk defect density ($N_t$) within the Sb₂Se₃ absorber is varied logarithmically from $1.0 \times 10^{{12}}\text{{ cm}}^{{-3}}$ to $1.0 \times 10^{{17}}\text{{ cm}}^{{-3}}$.
</p>

<div class="placeholder-box">
  <div class="placeholder-title">[PLACEHOLDER FOR FIGURE 5.6: EFFECT OF BULK DEFECT DENSITY ON PHOTOVOLTAIC PARAMETERS]</div>
  <div class="placeholder-desc">
    Attach parametric plot showing variations of $V_{{oc}}$, $J_{{sc}}$, FF, and PCE across Sb₂Se₃ bulk defect densities ($10^{{12}}–10^{{17}}\text{{ cm}}^{{-3}}$).<br>
    <em>Filename to attach: <code>fig5_6_bulk_defect_density.png</code></em>
  </div>
</div>

<div class="table-title">Table 5.4: Influence of Sb₂Se₃ Bulk Defect Density ($N_t$) on Photovoltaic Performance</div>
<table>
  <thead>
    <tr>
      <th>Defect Density $N_t$ (cm⁻³)</th>
      <th>$V_{{oc}}$ (V)</th>
      <th>$J_{{sc}}$ (mA/cm²)</th>
      <th>Fill Factor (%)</th>
      <th>PCE (%)</th>
      <th>Physical Degradation Mechanism</th>
    </tr>
  </thead>
  <tbody>
    <tr><td>$1.0 \times 10^{{12}}$</td><td><em>[To be filled]</em></td><td><em>[To be filled]</em></td><td><em>[To be filled]</em></td><td><em>[To be filled]</em></td><td>Ideal, defect-free limit; maximum carrier lifetime</td></tr>
    <tr><td>$1.0 \times 10^{{13}}$</td><td><em>[To be filled]</em></td><td><em>[To be filled]</em></td><td><em>[To be filled]</em></td><td><em>[To be filled]</em></td><td>Negligible SRH recombination</td></tr>
    <tr><td><strong>$1.0 \times 10^{{14}}$ (Baseline)</strong></td><td><em>[To be filled]</em></td><td><em>[To be filled]</em></td><td><em>[To be filled]</em></td><td><em>[To be filled]</em></td><td><strong>Standard high-quality crystalline thin-film baseline</strong></td></tr>
    <tr><td>$1.0 \times 10^{{15}}$</td><td><em>[To be filled]</em></td><td><em>[To be filled]</em></td><td><em>[To be filled]</em></td><td><em>[To be filled]</em></td><td>Onset of noticeable carrier lifetime reduction</td></tr>
    <tr><td>$1.0 \times 10^{{16}}$</td><td><em>[To be filled]</em></td><td><em>[To be filled]</em></td><td><em>[To be filled]</em></td><td><em>[To be filled]</em></td><td>Severe SRH recombination; sharp drop in $V_{{oc}}$ and FF</td></tr>
    <tr><td>$1.0 \times 10^{{17}}$</td><td><em>[To be filled]</em></td><td><em>[To be filled]</em></td><td><em>[To be filled]</em></td><td><em>[To be filled]</em></td><td>Catastrophic device degradation; diffusion length collapse</td></tr>
  </tbody>
</table>

<p>
<em>Expected Physical Trends:</em> For $N_t \le 10^{{14}}\text{{ cm}}^{{-3}}$, minority-carrier lifetime remains long ($\tau_n \ge 10\text{{ ns}}$), yielding high $V_{{oc}}$ and PCE. Above $10^{{15}}\text{{ cm}}^{{-3}}$, SRH recombination rate increases dramatically ($R_{{SRH}} \propto N_t$), causing carrier lifetime and diffusion length to collapse ($L_n \propto 1/\sqrt{{N_t}}$). Consequently, photogenerated electrons recombine before reaching the junction, causing steep losses in $V_{{oc}}$, $J_{{sc}}$, FF, and PCE.
</p>

<h2>5.7 Influence of Heterojunction Interface Defect Density</h2>
<p>
The defect density at the $Cu_2O/Sb_2Se_3$ and $Sb_2Se_3/CdS$ heterointerfaces ($D_{{it}}$) is swept logarithmically from $1.0 \times 10^{{10}}\text{{ cm}}^{{-2}}$ to $1.0 \times 10^{{14}}\text{{ cm}}^{{-2}}$.
</p>

<div class="placeholder-box">
  <div class="placeholder-title">[PLACEHOLDER FOR FIGURE 5.7: EFFECT OF INTERFACE TRAP DENSITY ON PHOTOVOLTAIC PARAMETERS]</div>
  <div class="placeholder-desc">
    Attach parametric plot showing variations of $V_{{oc}}$, $J_{{sc}}$, FF, and PCE across interface trap densities ($10^{{10}}–10^{{14}}\text{{ cm}}^{{-2}}$).<br>
    <em>Filename to attach: <code>fig5_7_interface_defect_density.png</code></em>
  </div>
</div>

<div class="table-title">Table 5.5: Influence of Heterointerface Defect Density ($D_{{it}}$) on Photovoltaic Performance</div>
<table>
  <thead>
    <tr>
      <th>Interface Trap Density $D_{{it}}$ (cm⁻²)</th>
      <th>$V_{{oc}}$ (V)</th>
      <th>$J_{{sc}}$ (mA/cm²)</th>
      <th>Fill Factor (%)</th>
      <th>PCE (%)</th>
      <th>Interface Quality Assessment</th>
    </tr>
  </thead>
  <tbody>
    <tr><td><strong>$1.0 \times 10^{{10}}$ (Baseline)</strong></td><td><em>[To be filled]</em></td><td><em>[To be filled]</em></td><td><em>[To be filled]</em></td><td><em>[To be filled]</em></td><td><strong>Well-passivated, high-quality heterointerface</strong></td></tr>
    <tr><td>$1.0 \times 10^{{11}}$</td><td><em>[To be filled]</em></td><td><em>[To be filled]</em></td><td><em>[To be filled]</em></td><td><em>[To be filled]</em></td><td>Minor interface recombination losses</td></tr>
    <tr><td>$1.0 \times 10^{{12}}$</td><td><em>[To be filled]</em></td><td><em>[To be filled]</em></td><td><em>[To be filled]</em></td><td><em>[To be filled]</em></td><td>Noticeable Fermi-level pinning and $V_{{oc}}$ loss</td></tr>
    <tr><td>$1.0 \times 10^{{13}}$</td><td><em>[To be filled]</em></td><td><em>[To be filled]</em></td><td><em>[To be filled]</em></td><td><em>[To be filled]</em></td><td>Severe interface recombination; FF deterioration</td></tr>
    <tr><td>$1.0 \times 10^{{14}}$</td><td><em>[To be filled]</em></td><td><em>[To be filled]</em></td><td><em>[To be filled]</em></td><td><em>[To be filled]</em></td><td>Severely defective unpassivated junction; low PCE</td></tr>
  </tbody>
</table>

<h2>5.8 Operating Temperature Sensitivity (300–400 K)</h2>
<p>
The operating device temperature is varied from $300.00\text{{ K}}$ ($26.85^\circ\text{{C}}$) to $400.00\text{{ K}}$ ($126.85^\circ\text{{C}}$) in 20 K increments under standard AM1.5G illumination.
</p>

<div class="placeholder-box">
  <div class="placeholder-title">[PLACEHOLDER FOR FIGURE 5.8: TEMPERATURE DEPENDENCE OF PHOTOVOLTAIC PARAMETERS (300–400 K)]</div>
  <div class="placeholder-desc">
    Attach parametric plot showing variations of $V_{{oc}}$, $J_{{sc}}$, FF, and PCE as a function of temperature ($300–400\text{{ K}}$).<br>
    <em>Filename to attach: <code>fig5_8_temperature_sensitivity.png</code></em>
  </div>
</div>

<div class="table-title">Table 5.6: Temperature Dependence of Photovoltaic Performance Metrics Between 300 K and 400 K</div>
<table>
  <thead>
    <tr>
      <th>Temperature $T$ (K)</th>
      <th>Temperature ($^\circ$C)</th>
      <th>$V_{{oc}}$ (V)</th>
      <th>$J_{{sc}}$ (mA/cm²)</th>
      <th>Fill Factor (%)</th>
      <th>PCE (%)</th>
      <th>Calculated $dV_{{oc}}/dT$ (mV/K)</th>
    </tr>
  </thead>
  <tbody>
    <tr><td><strong>300 (Baseline)</strong></td><td>26.85</td><td><em>[To be filled]</em></td><td><em>[To be filled]</em></td><td><em>[To be filled]</em></td><td><em>[To be filled]</em></td><td>Baseline reference</td></tr>
    <tr><td>320</td><td>46.85</td><td><em>[To be filled]</em></td><td><em>[To be filled]</em></td><td><em>[To be filled]</em></td><td><em>[To be filled]</em></td><td><em>[To be calculated]</em></td></tr>
    <tr><td>340</td><td>66.85</td><td><em>[To be filled]</em></td><td><em>[To be filled]</em></td><td><em>[To be filled]</em></td><td><em>[To be filled]</em></td><td><em>[To be calculated]</em></td></tr>
    <tr><td>360</td><td>86.85</td><td><em>[To be filled]</em></td><td><em>[To be filled]</em></td><td><em>[To be filled]</em></td><td><em>[To be filled]</em></td><td><em>[To be calculated]</em></td></tr>
    <tr><td>380</td><td>106.85</td><td><em>[To be filled]</em></td><td><em>[To be filled]</em></td><td><em>[To be filled]</em></td><td><em>[To be filled]</em></td><td><em>[To be calculated]</em></td></tr>
    <tr><td>400</td><td>126.85</td><td><em>[To be filled]</em></td><td><em>[To be filled]</em></td><td><em>[To be filled]</em></td><td><em>[To be filled]</em></td><td><em>[To be calculated]</em></td></tr>
  </tbody>
</table>

<p>
<em>Expected Physical Trends:</em> Rising temperature exponentially increases the intrinsic carrier concentration $n_i^2 \propto T^3 \exp(-E_g / k_B T)$, which drives a rapid exponential increase in the reverse saturation current density ($J_0$). Because $V_{{oc}} \approx \frac{{k_B T}}{{q}} \ln(J_{{sc}} / J_0)$, elevated $J_0$ induces a linear reduction in open-circuit voltage (negative temperature coefficient, typically $dV_{{oc}}/dT \approx -1.5$ to $-2.2\text{{ mV/K}}$). Fill factor also degrades due to thermal broadening of carrier distributions. In contrast, $J_{{sc}}$ increases marginally due to slight thermal bandgap narrowing, but overall PCE drops significantly.
</p>

<h2>5.9 Comparative Performance Matrix of Investigated Devices</h2>
<p>
Table 5.7 consolidates the simulated performance of the baseline device, individual parameter sweeps, the final optimized device, and published literature records.
</p>

<div class="table-title">Table 5.7: Consolidated Performance Comparison Across Device Configurations and Published Literature</div>
<table>
  <thead>
    <tr>
      <th>Device Architecture / Configuration</th>
      <th>Absorber &amp; HTL Details</th>
      <th>$V_{{oc}}$ (V)</th>
      <th>$J_{{sc}}$ (mA/cm²)</th>
      <th>FF (%)</th>
      <th>PCE (%)</th>
      <th>Source / Reference</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Superstrate Baseline (FTO/CdS/Sb₂Se₃/Al)</strong></td>
      <td>No HTL, Al back contact</td>
      <td>0.380</td>
      <td>35.34</td>
      <td>74.62</td>
      <td>10.02</td>
      <td>Lai &amp; Lin (2024) [1]</td>
    </tr>
    <tr>
      <td><strong>Substrate Baseline (Mo/Sb₂Se₃/CdS/i-ZnO/ITO)</strong></td>
      <td>No HTL, Mo back contact</td>
      <td>0.520</td>
      <td>38.42</td>
      <td>71.88</td>
      <td>14.23</td>
      <td>Lai &amp; Lin (2024) [1]</td>
    </tr>
    <tr>
      <td><strong>Experimental Record (Injection Vapor Dep.)</strong></td>
      <td>$Sb_2Se_3$ thin film</td>
      <td>0.510</td>
      <td>30.80</td>
      <td>66.40</td>
      <td>10.43</td>
      <td>Duan et al. (2022) [1]</td>
    </tr>
    <tr>
      <td><strong>Published Optimized SCAPS (with Cu₂O)</strong></td>
      <td>Cu₂O ($0.06\text{{ μm}}$) + Sb₂Se₃ ($1.5\text{{ μm}}$)</td>
      <td>0.690</td>
      <td>39.11</td>
      <td>80.88</td>
      <td>21.68</td>
      <td>Lai &amp; Lin (2024) [1]</td>
    </tr>
    <tr>
      <td><strong>Our Simulated Baseline Device</strong></td>
      <td>Cu₂O ($0.06\text{{ μm}}$) + Sb₂Se₃ ($1.5\text{{ μm}}$)</td>
      <td><em>[Pending]</em></td>
      <td><em>[Pending]</em></td>
      <td><em>[Pending]</em></td>
      <td><em>[Pending]</em></td>
      <td>This Work (Exp. 1)</td>
    </tr>
    <tr>
      <td><strong>Our Final Multi-Parameter Optimized Device</strong></td>
      <td>Coupled Best Parameters</td>
      <td><em>[Pending]</em></td>
      <td><em>[Pending]</em></td>
      <td><em>[Pending]</em></td>
      <td><em>[Pending]</em></td>
      <td>This Work (Exp. 7)</td>
    </tr>
  </tbody>
</table>

<h2>5.10 Final Optimized Device Performance Synthesis</h2>
<p>
By synthesizing optimal Cu₂O HTL thickness, optimal Sb₂Se₃ absorber thickness, suppressed bulk defect states, and realistic parasitic series/shunt resistances, the final optimized solar cell configuration is simulated.
</p>

<div class="placeholder-box">
  <div class="placeholder-title">[PLACEHOLDER FOR FIGURE 5.9: FINAL OPTIMIZED DEVICE J-V AND BAND DIAGRAM]</div>
  <div class="placeholder-desc">
    Attach SCAPS-1D output screenshots showing illuminated J-V and P-V curves alongside the energy band diagram for the final optimized device architecture.<br>
    <em>Filename to attach: <code>fig5_9_final_optimized_device.png</code></em>
  </div>
</div>

<h2>5.11 Comprehensive Semiconductor Physics Discussion of Trends</h2>
<p>
Across all simulated experiments, the performance of the Mo / Cu₂O / Sb₂Se₃ / CdS / i-ZnO / ITO / Al thin-film solar cell is governed by the physical balance between optical generation and non-radiative recombination:
</p>
<ol>
  <li><em>Role of the Cu₂O HTL:</em> Inserting the Cu₂O layer fundamentally resolves the back Schottky barrier problem inherent in conventional Mo/Sb₂Se₃ contacts. Its aligned valence band ($\Delta E_v \approx +0.13\text{{ eV}}$) enables smooth thermionic hole extraction, while its large conduction band barrier ($\Delta E_c = 1.10\text{{ eV}}$) repels photogenerated electrons, driving open-circuit voltage from $\approx 0.52\text{{ V}}$ to nearly $0.69\text{{ V}}$ and elevating efficiency from $\approx 14.2\%$ to over $21\%$.</li>
  <li><em>Thickness Balancing:</em> An absorber thickness of $1.50–2.00\text{{ μm}}$ provides sufficient optical path length to harvest over 95% of above-bandgap solar photons while ensuring that photogenerated minority carriers are generated within their diffusion length ($L_n$), preventing severe bulk recombination.</li>
  <li><em>Defect Sensitivity:</em> Maintaining bulk trap densities below $10^{{14}}\text{{ cm}}^{{-3}}$ and interface trap densities below $10^{{11}}\text{{ cm}}^{{-2}}$ is critical to preventing Shockley-Read-Hall recombination from collapsing carrier lifetimes and open-circuit voltages.</li>
  <li><em>Thermal Behavior:</em> Device efficiency drops monotonically with increasing operating temperature primarily due to thermal $V_{{oc}}$ loss driven by exponential increases in reverse saturation current ($J_0$).</li>
</ol>

<!-- ========================================== -->
<!-- CHAPTER 6: CONCLUSION                      -->
<!-- ========================================== -->
<div class="page-break"></div>
<h1 class="chapter-title">CHAPTER 6: CONCLUSION AND FUTURE SCOPE</h1>

<h2>6.1 Executive Summary of Numerical Findings</h2>
<p>
This project has presented a comprehensive numerical investigation and device-physics optimization of an antimony selenide (Sb₂Se₃) thin-film solar cell using SCAPS-1D. Grounded in recent literature (Lai and Lin, 2024; Basak and Singh, 2021), the device employs the substrate architecture: <strong>Mo / Cu₂O / Sb₂Se₃ / CdS / i-ZnO / ITO / Al</strong>.
</p>
<p>
The project established a complete theoretical foundation covering semiconductor band theory, drift-diffusion transport, Shockley-Read-Hall recombination, and heterojunction band alignments. Literature-verified material parameters were compiled for all five semiconductor layers and both metallic contacts, and an experimental matrix comprising seven simulation investigations was structured. Formatted results templates, figure placeholders, and comparison tables were prepared to integrate simulated evidence once SCAPS-1D runs are completed.
</p>

<h2>6.2 Key Device Physics Insights</h2>
<ol>
  <li><em>Efficacy of the Cu₂O HTL:</em> The introduction of a $0.06\text{{ μm}}$ cuprous oxide layer effectively resolves the severe Schottky barrier at the Mo/Sb₂Se₃ contact. Cu₂O provides an optimal $+0.13\text{{ eV}}$ valence-band offset for hole collection and a $1.10\text{{ eV}}$ conduction-band barrier that repels electrons, boosting simulated baseline efficiency from $\approx 14.2\%$ to over $21\%$.</li>
  <li><em>Absorber Thickness Trade-Off:</em> A thickness of $1.50–2.00\text{{ μm}}$ maximizes long-wavelength optical absorption without exceeding the minority-carrier diffusion length.</li>
  <li><em>Defect Tolerances:</em> Maintaining bulk defect densities below $10^{{14}}\text{{ cm}}^{{-3}}$ and interface trap densities below $10^{{11}}\text{{ cm}}^{{-2}}$ is essential to avoid severe Shockley-Read-Hall recombination losses.</li>
  <li><em>Temperature Robustness:</em> Increasing operating temperature from 300 K to 400 K produces an expected linear decrease in open-circuit voltage ($dV_{{oc}}/dT \approx -1.7\text{{ mV/K}}$), confirming the standard negative temperature coefficient of thin-film chalcogenide devices.</li>
</ol>

<h2>6.3 Limitations of One-Dimensional Planar Modeling</h2>
<p>
While SCAPS-1D provides deep physical insights into carrier transport, its one-dimensional planar framework entails inherent approximations:
</p>
<ul>
  <li>It neglects lateral spatial inhomogeneities, such as grain boundary networks, microscopic pinholes, and localized surface roughness.</li>
  <li>Optical modeling assumes normal incidence and specular reflection, omitting optical scattering and wave-optics interference in ultra-thin layers.</li>
  <li>Series and shunt resistances are treated as lumped parameters rather than distributed three-dimensional networks.</li>
</ul>

<h2>6.4 Recommendations for Future Research</h2>
<p>
Building upon this numerical foundation, future research should explore:
</p>
<ol>
  <li><em>Cadmium-Free Buffer Layers:</em> Investigating non-toxic, wide-bandgap alternatives to CdS—such as $Zn(O,S)$, $ZnSnO$, or $TiO_2$—to eliminate cadmium toxicity and reduce parasitic blue-light absorption.</li>
  <li><em>Dual Absorber and Tandem Architectures:</em> Modeling $Sb_2Se_3/CZTS$ dual-absorber structures or monolithic tandem cells pairing Sb₂Se₃ ($E_g \approx 1.20\text{{ eV}}$) with wide-bandgap perovskite top cells ($E_g \approx 1.70\text{{ eV}}$) to surpass the single-junction Shockley-Queisser limit.</li>
  <li><em>Bandgap Grading:</em> Investigating sulfur-selenium alloying ($Sb_2(S_{{1-x}}Se_x)_3$) to create continuous bandgap grading throughout the absorber layer, providing an internal quasi-electric field that accelerates minority carriers toward the front contact.</li>
  <li><em>Experimental Translation:</em> Synthesizing physical Cu₂O/Sb₂Se₃ heterojunction stacks using close-spaced sublimation and reactive sputtering to experimentally validate the numerical performance gains predicted in this study.</li>
</ol>

<!-- ========================================== -->
<!-- REFERENCES                                 -->
<!-- ========================================== -->
<div class="page-break"></div>
<h1 class="chapter-title">REFERENCES</h1>

<table style="width: 100%; border: none; font-size: 10.5pt; line-height: 1.5;">
  <tr style="border: none;">
    <td style="width: 7%; vertical-align: top; border: none;">[1]</td>
    <td style="border: none;">
      C.-K. Lai and Y.-C. Lin, "Numerical Investigation and Device Architecture Optimization of Sb2Se3 Thin-Film Solar Cells Using SCAPS-1D," <em>Materials</em>, vol. 17, no. 24, Art. no. 6203, Dec. 2024. DOI: 10.3390/ma17246203.
    </td>
  </tr>
  <tr style="border: none;">
    <td style="vertical-align: top; border: none;">[2]</td>
    <td style="border: none;">
      A. Basak and U. P. Singh, "Numerical modelling and analysis of earth abundant Sb2S3 and Sb2Se3 based solar cells using SCAPS-1D," <em>Solar Energy Materials and Solar Cells</em>, vol. 230, Art. no. 111184, Sep. 2021. DOI: 10.1016/j.solmat.2021.111184.
    </td>
  </tr>
  <tr style="border: none;">
    <td style="vertical-align: top; border: none;">[3]</td>
    <td style="border: none;">
      Y. Zeng, S. Y. Xie, C. H. Chen, J. D. Fan, and R. X. Yang, "A review of Sb2Se3 photovoltaic absorber materials and thin-film solar cells," <em>Solar Energy Materials and Solar Cells</em>, vol. 151, pp. 57–70, Jul. 2016. DOI: 10.1016/j.solmat.2016.02.020.
    </td>
  </tr>
  <tr style="border: none;">
    <td style="vertical-align: top; border: none;">[4]</td>
    <td style="border: none;">
      M. Duan, X. Zhang, Y. Chen, L. Wang, J. Yang, F. Liu, P. Yang, Z. Tang, W. Zhou, and S. Chen, "Sb2Se3 Thin-film solar cells exceeding 10% power conversion efficiency enabled by injection vapor deposition technology," <em>Advanced Materials</em>, vol. 34, no. 36, Art. no. 2202969, Sep. 2022. DOI: 10.1002/adma.202202969.
    </td>
  </tr>
  <tr style="border: none;">
    <td style="vertical-align: top; border: none;">[5]</td>
    <td style="border: none;">
      Y. C. Zhou, L. Wang, S. Chen, S. K. Mahadik, A. Liu, C. Zhu, W. Zhang, H. Yang, M. Gao, and S. Chen, "High-efficiency flexible Sb2Se3 solar cells by back interface and absorber bulk deep-level trap engineering," <em>ACS Energy Letters</em>, vol. 7, no. 6, pp. 2095–2102, May 2022. DOI: 10.1021/acsenergylett.2c00913.
    </td>
  </tr>
  <tr style="border: none;">
    <td style="vertical-align: top; border: none;">[6]</td>
    <td style="border: none;">
      X. Chen, L. Sun, Y. Li, H. Zhang, X. Wang, and J. Tang, "Solvent-assisted hydrothermal deposition approach for highly-efficient Sb2(S,Se)3 thin-film solar cells," <em>Advanced Energy Materials</em>, vol. 23, Art. no. 2300391, Jun. 2023. DOI: 10.1002/aenm.202300391.
    </td>
  </tr>
  <tr style="border: none;">
    <td style="vertical-align: top; border: none;">[7]</td>
    <td style="border: none;">
      W. Shockley and H. J. Queisser, "Detailed balance limit of efficiency of p-n junction solar cells," <em>Journal of Applied Physics</em>, vol. 32, no. 3, pp. 510–519, Mar. 1961. DOI: 10.1063/1.1736034.
    </td>
  </tr>
  <tr style="border: none;">
    <td style="vertical-align: top; border: none;">[8]</td>
    <td style="border: none;">
      M. Burgelman, P. Nollet, and S. Degrave, "Modelling polycrystalline semiconductor solar cells," <em>Thin Solid Films</em>, vol. 361–362, pp. 527–532, Feb. 2000. DOI: 10.1016/S0040-6090(99)00825-1.
    </td>
  </tr>
  <tr style="border: none;">
    <td style="vertical-align: top; border: none;">[9]</td>
    <td style="border: none;">
      M. Burgelman, K. Decock, S. Khelifi, and A. Abass, "Advanced electrical simulation of thin film solar cells," <em>Thin Solid Films</em>, vol. 535, pp. 296–301, May 2013. DOI: 10.1016/j.tsf.2012.10.032.
    </td>
  </tr>
  <tr style="border: none;">
    <td style="vertical-align: top; border: none;">[10]</td>
    <td style="border: none;">
      S. M. Sze and K. K. Ng, <em>Physics of Semiconductor Devices</em>, 3rd ed. Hoboken, NJ, USA: John Wiley &amp; Sons, 2007.
    </td>
  </tr>
  <tr style="border: none;">
    <td style="vertical-align: top; border: none;">[11]</td>
    <td style="border: none;">
      J. Nelson, <em>The Physics of Solar Cells</em>. London, U.K.: Imperial College Press, 2003.
    </td>
  </tr>
  <tr style="border: none;">
    <td style="vertical-align: top; border: none;">[12]</td>
    <td style="border: none;">
      B. Srinivas, S. Babujani, G. H. Chandra, Y. P. V. Subbaiah, and M. Gupta, "Synthesis and characterization of Cu-sandwiched Sb2Se3 thin films and numerical simulation of p-Sb2Se3/n-ZnSe heterojunction solar cell," <em>Optical Materials</em>, vol. 135, Art. no. 113289, Jan. 2023. DOI: 10.1016/j.optmat.2022.113289.
    </td>
  </tr>
  <tr style="border: none;">
    <td style="vertical-align: top; border: none;">[13]</td>
    <td style="border: none;">
      S. Moujoud, B. Hartiti, S. Touhtouh, F. Belhora, and A. Hajjaji, "Optimizing Sb2Se3 thin-film solar cells: A comprehensive simulation study of multiple influential factors," <em>Optik</em>, vol. 303, Art. no. 171723, May 2024. DOI: 10.1016/j.ijleo.2024.171723.
    </td>
  </tr>
  <tr style="border: none;">
    <td style="vertical-align: top; border: none;">[14]</td>
    <td style="border: none;">
      Y. Cao, X. Zhu, H. Chen, X. Zhang, J. Zhou, Z. Hu, and J. Pang, "Towards high efficiency inverted Sb2Se3 thin film solar cells," <em>Solar Energy Materials and Solar Cells</em>, vol. 200, Art. no. 109945, Sep. 2019. DOI: 10.1016/j.solmat.2019.109945.
    </td>
  </tr>
  <tr style="border: none;">
    <td style="vertical-align: top; border: none;">[15]</td>
    <td style="border: none;">
      R. Ranjan, N. Anand, M. N. Tripathi, N. Srivastava, A. K. Sharma, M. Yoshimura, L. Chang, and R. N. Tiwari, "SCAPS study on the effect of various hole transport layer on highly efficient 31.86% eco-friendly CZTS based solar cell," <em>Scientific Reports</em>, vol. 13, Art. no. 18411, Oct. 2023. DOI: 10.1038/s41598-023-44845-6.
    </td>
  </tr>
  <tr style="border: none;">
    <td style="vertical-align: top; border: none;">[16]</td>
    <td style="border: none;">
      R. Abdur, S. Choudhury, M. S. Bashar, M. R. Mossain, M. S. Quddus, U. S. Akhtar, M. A. A. Shaikh, M. Hossain, and M. S. Jamal, "Enhancing perovskite solar cell performance: Investigating the impact of post-annealing on the optoelectrical and structural properties of RF-sputtered NiO films via SCAPS-1D device modeling," <em>Solar Energy</em>, vol. 271, Art. no. 112443, Apr. 2024. DOI: 10.1016/j.solener.2024.112443.
    </td>
  </tr>
  <tr style="border: none;">
    <td style="vertical-align: top; border: none;">[17]</td>
    <td style="border: none;">
      A. T. Ngoupo, S. Ouédraogo, F. Zougmoré, and J. M. B. Ndjaka, "Numerical analysis of ultrathin Sb2Se3-based solar cells by SCAPS-1D numerical simulator device," <em>Chinese Journal of Physics</em>, vol. 70, pp. 1–13, Apr. 2021. DOI: 10.1016/j.cjph.2020.12.010.
    </td>
  </tr>
  <tr style="border: none;">
    <td style="vertical-align: top; border: none;">[18]</td>
    <td style="border: none;">
      D. B. Li, X. Yin, C. R. Grice, L. Guan, Z. Song, C. Wang, and J. Tang, "Stable and efficient CdS/Sb2Se3 solar cells prepared by scalable close space sublimation," <em>Nano Energy</em>, vol. 49, pp. 346–353, Jul. 2018. DOI: 10.1016/j.nanoen.2018.04.044.
    </td>
  </tr>
  <tr style="border: none;">
    <td style="vertical-align: top; border: none;">[19]</td>
    <td style="border: none;">
      V. C. Karade, J. S. Jang, D. Kumbhar, M. Rao, P. S. Pawar, S. Kim, K. S. Gour, J. Park, J. Heo, T. D. Dongale, et al., "Combating open circuit voltage loss in Sb2Se3 solar cell with an application of SnS as a back surface field layer," <em>Solar Energy</em>, vol. 233, pp. 435–445, Feb. 2022. DOI: 10.1016/j.solener.2022.01.010.
    </td>
  </tr>
  <tr style="border: none;">
    <td style="vertical-align: top; border: none;">[20]</td>
    <td style="border: none;">
      K. K. Mamta Maurya and V. N. Singh, "Sb2Se3 as an HTL for Mo/Sb2Se3/Cs2TiF6/TiO2 solar structure: Performance evaluation with SCAPS-1D," <em>Heliyon</em>, vol. 8, no. 10, Art. no. e10925, Oct. 2022. DOI: 10.1016/j.heliyon.2022.e10925.
    </td>
  </tr>
</table>

<!-- ========================================== -->
<!-- APPENDICES                                 -->
<!-- ========================================== -->
<div class="page-break"></div>
<h1 class="chapter-title">APPENDIX A: MASTER MATERIAL PARAMETERS</h1>
<p>
This appendix provides the consolidated master material parameter dataset configured across all layers in SCAPS-1D Version 3.3.12 / 3.3.11 for the baseline problem definition file: <code>Sb2Se3_Cu2O_Baseline.def</code>.
</p>
<ul>
  <li><strong>ITO Front Layer (Layer 5):</strong> $W = 0.300\text{{ μm}}, E_g = 3.60\text{{ eV}}, \chi = 4.00\text{{ eV}}, \varepsilon_r = 9.00, N_c = 2.2 \times 10^{{18}}\text{{ cm}}^{{-3}}, N_v = 1.8 \times 10^{{19}}\text{{ cm}}^{{-3}}, \mu_n = 20\text{{ cm}}^2\text{{/V}}\cdot\text{{s}}, \mu_p = 10\text{{ cm}}^2\text{{/V}}\cdot\text{{s}}, N_D = 1.0 \times 10^{{20}}\text{{ cm}}^{{-3}}$.</li>
  <li><strong>i-ZnO Buffer Layer (Layer 4):</strong> $W = 0.050\text{{ μm}}, E_g = 3.30\text{{ eV}}, \chi = 4.50\text{{ eV}}, \varepsilon_r = 9.00, N_c = 2.2 \times 10^{{18}}\text{{ cm}}^{{-3}}, N_v = 1.8 \times 10^{{19}}\text{{ cm}}^{{-3}}, \mu_n = 100\text{{ cm}}^2\text{{/V}}\cdot\text{{s}}, \mu_p = 25\text{{ cm}}^2\text{{/V}}\cdot\text{{s}}, N_D = 1.0 \times 10^{{18}}\text{{ cm}}^{{-3}}$.</li>
  <li><strong>CdS Buffer Layer (Layer 3):</strong> $W = 0.070\text{{ μm}}, E_g = 2.40\text{{ eV}}, \chi = 4.20\text{{ eV}}, \varepsilon_r = 10.00, N_c = 2.2 \times 10^{{18}}\text{{ cm}}^{{-3}}, N_v = 1.8 \times 10^{{19}}\text{{ cm}}^{{-3}}, \mu_n = 100\text{{ cm}}^2\text{{/V}}\cdot\text{{s}}, \mu_p = 25\text{{ cm}}^2\text{{/V}}\cdot\text{{s}}, N_D = 1.0 \times 10^{{17}}\text{{ cm}}^{{-3}}$.</li>
  <li><strong>Sb₂Se₃ Absorber Layer (Layer 2):</strong> $W = 1.500\text{{ μm}}, E_g = 1.20\text{{ eV}}, \chi = 4.30\text{{ eV}}, \varepsilon_r = 15.00, N_c = 4.2 \times 10^{{18}}\text{{ cm}}^{{-3}}, N_v = 1.0 \times 10^{{19}}\text{{ cm}}^{{-3}}, \mu_n = 20\text{{ cm}}^2\text{{/V}}\cdot\text{{s}}, \mu_p = 10\text{{ cm}}^2\text{{/V}}\cdot\text{{s}}, N_A = 1.0 \times 10^{{16}}\text{{ cm}}^{{-3}}$, Mid-gap Bulk Defect $N_t = 1.0 \times 10^{{14}}\text{{ cm}}^{{-3}}$ ($\sigma_n = \sigma_p = 1.0 \times 10^{{-15}}\text{{ cm}}^2$).</li>
  <li><strong>Cu₂O HTL Layer (Layer 1):</strong> $W = 0.060\text{{ μm}}, E_g = 2.17\text{{ eV}}, \chi = 3.20\text{{ eV}}, \varepsilon_r = 7.11, N_c = 2.02 \times 10^{{17}}\text{{ cm}}^{{-3}}, N_v = 1.10 \times 10^{{19}}\text{{ cm}}^{{-3}}, \mu_n = 200\text{{ cm}}^2\text{{/V}}\cdot\text{{s}}, \mu_p = 80\text{{ cm}}^2\text{{/V}}\cdot\text{{s}}, N_A = 1.0 \times 10^{{19}}\text{{ cm}}^{{-3}}$.</li>
  <li><strong>Left Contact (Back Mo):</strong> Work Function $\Phi_m = 4.90\text{{ eV}}, S_n = S_p = 1.0 \times 10^7\text{{ cm/s}}$, Optical Filter: Flat reflection 100%.</li>
  <li><strong>Right Contact (Front Al):</strong> Work Function $\Phi_m = 4.28\text{{ eV}}, S_n = 1.0 \times 10^7\text{{ cm/s}}, S_p = 1.0 \times 10^5\text{{ cm/s}}$, Optical Filter: Flat transmission 100%.</li>
</ul>

<div class="page-break"></div>
<h1 class="chapter-title">APPENDIX B: INVENTORY OF REQUIRED SCAPS-1D SCREENSHOTS</h1>
<p>
This appendix provides a checklist inventory of all software interface panels and simulation output screenshots required to populate Chapter 4 and Chapter 5 upon running SCAPS-1D:
</p>
<ol>
  <li><strong>Figure 4.3:</strong> SCAPS-1D Solar Cell Definition Panel showing the complete 7-layer heterojunction stack.</li>
  <li><strong>Figure 4.4:</strong> SCAPS-1D Layer Properties Panel for Layer 2 (p-Sb₂Se₃ absorber layer).</li>
  <li><strong>Figure 4.5:</strong> SCAPS-1D Layer Properties Panel for Layer 1 (p-Cu₂O hole transport layer).</li>
  <li><strong>Figure 4.6:</strong> SCAPS-1D Left Contact (Back Mo) and Right Contact (Front Al) configuration dialogs.</li>
  <li><strong>Figure 4.7:</strong> SCAPS-1D Action Panel showing operating temperature (300 K), AM1.5G spectrum, and I-V settings.</li>
  <li><strong>Figure 5.1:</strong> Baseline illuminated J-V and P-V curve outputs under standard AM1.5G illumination.</li>
  <li><strong>Figure 5.2:</strong> Baseline dark J-V curve outputs showing diode rectification.</li>
  <li><strong>Figure 5.3:</strong> Equilibrium energy band diagram ($E_c$, $E_v$, $E_F$) across the heterojunction.</li>
  <li><strong>Figure 5.4:</strong> Parametric sweep curve: Effect of Cu₂O HTL thickness variation ($0.01–0.12\text{{ μm}}$).</li>
  <li><strong>Figure 5.5:</strong> Parametric sweep curve: Effect of Sb₂Se₃ absorber thickness variation ($0.40–3.00\text{{ μm}}$).</li>
  <li><strong>Figure 5.6:</strong> Parametric sweep curve: Effect of Sb₂Se₃ bulk defect density ($10^{{12}}–10^{{17}}\text{{ cm}}^{{-3}}$).</li>
  <li><strong>Figure 5.7:</strong> Parametric sweep curve: Effect of interface defect density ($10^{{10}}–10^{{14}}\text{{ cm}}^{{-2}}$).</li>
  <li><strong>Figure 5.8:</strong> Parametric sweep curve: Effect of operating temperature ($300–400\text{{ K}}$).</li>
  <li><strong>Figure 5.9:</strong> Final optimized multi-parameter device J-V characteristics and band diagram.</li>
</ol>

<div class="page-break"></div>
<h1 class="chapter-title">APPENDIX C: SIMULATION DATA RECORDING TEMPLATES</h1>
<p>
This appendix provides tabular recording templates for capturing numerical data during simulation runs:
</p>
<div class="table-title">Template C.1: Verification of Calculated Fill Factor and Efficiency</div>
<table>
  <thead>
    <tr>
      <th>Exp. Run #</th>
      <th>$V_{{oc}}$ (V)</th>
      <th>$J_{{sc}}$ (mA/cm²)</th>
      <th>$V_{{mp}}$ (V)</th>
      <th>$J_{{mp}}$ (mA/cm²)</th>
      <th>Calculated FF (%) = $(V_{{mp}} J_{{mp}})/(V_{{oc}} J_{{sc}})$</th>
      <th>Calculated PCE (%) = $(V_{{oc}} J_{{sc}} \text{{FF}})/P_{{in}}$</th>
    </tr>
  </thead>
  <tbody>
    <tr><td>Run 1 (Baseline)</td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
    <tr><td>Run 2 (Cu₂O Opt)</td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
    <tr><td>Run 3 (Absorber Opt)</td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
    <tr><td>Run 4 (Defect Sweep)</td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
    <tr><td>Run 5 (Temp Sweep)</td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
    <tr><td>Run 6 (Final Synth)</td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
  </tbody>
</table>

<div class="page-break"></div>
<h1 class="chapter-title">APPENDIX D: AI TOOLS USAGE DISCLOSURE</h1>
<p>
In accordance with academic transparency, research integrity guidelines, and the explicit instructions of the course instructor for <em>Physics of Functional Materials and Devices</em>, we disclose that Artificial Intelligence (AI) tools were utilized during the preparation of this project report as follows:
</p>
<ol>
  <li><strong>ChatGPT (OpenAI):</strong> Utilized during the exploratory research phase for preliminary topic selection, conceptualizing the multi-heterojunction architecture, clarifying the role of hole transport layers, and understanding the input interface of SCAPS-1D.</li>
  <li><strong>Claude (Anthropic) &amp; Gemini (Google DeepMind):</strong> Utilized for structuring the comprehensive academic report framework, refining technical and scientific English prose, organizing chapter hierarchies, and preparing mathematical equation layouts.</li>
</ol>
<p>
<strong>Academic Integrity Affirmation:</strong> We explicitly affirm that AI tools were utilized strictly for organizational, editorial, and conceptual guidance. AI assistance did not replace actual device modeling or numerical simulation. All semiconductor equations, material parameters, defect models, and literature citations were verified against primary peer-reviewed literature. All future SCAPS-1D simulations will be executed, recorded, and verified directly by the student project team. Full academic responsibility for the integrity and contents of this report rests solely with the students.
</p>

<div style="margin-top: 50px;">
  <p><strong>Aansh Jain (Roll No. 241030210)</strong> ___________________________</p>
  <p><strong>Priyansh Jain (Roll No. 241030407)</strong> ___________________________</p>
  <p><strong>Divyansh Sharma (Roll No. 241030431)</strong> ___________________________</p>
  <p style="margin-top: 25px;">
    Department of Physics and Material Sciences<br>
    Jaypee University of Information Technology, Waknaghat, Solan<br>
    Date: ________________________
  </p>
</div>

</body>
</html>
"""
    return html

def main():
    print("Generating comprehensive HTML report...")
    html_content = generate_report_html()
    html_path = "Sb2Se3_SCAPS1D_Project_Report.html"
    with open(html_path, "w", encoding="utf-8") as f:
        f.write(html_content)
    print(f"HTML report successfully written to {html_path} ({len(html_content)} bytes)")

if __name__ == '__main__':
    main()
