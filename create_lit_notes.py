# -*- coding: utf-8 -*-
"""
Generate Literature_Review_Notes.docx
"""

import subprocess

html = """<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<title>Literature Review Notes - Sb2Se3 Solar Cells</title>
<style>
body { font-family: 'Times New Roman', serif; font-size: 12pt; line-height: 1.6; padding: 20px; }
h1 { font-size: 16pt; font-weight: bold; border-bottom: 2px solid #000; padding-bottom: 5px; }
h2 { font-size: 14pt; font-weight: bold; margin-top: 20px; }
p { margin-bottom: 10px; text-align: justify; }
table { width: 100%; border-collapse: collapse; margin: 15px 0; }
th, td { border: 1px solid #333; padding: 6px 10px; font-size: 11pt; }
th { background-color: #f0f0f0; }
</style>
</head>
<body>
<h1>LITERATURE REVIEW NOTES — Sb₂Se₃ SOLAR CELLS &amp; SCAPS-1D MODELING</h1>
<p><strong>Project:</strong> Numerical Investigation and Performance Optimization of Sb₂Se₃-Based Thin-Film Solar Cells Using SCAPS-1D</p>
<p><strong>Group:</strong> Aansh Jain (241030210), Priyansh Jain (241030407), Divyansh Sharma (241030431)</p>
<p><strong>Department of Physics and Material Sciences, JUIT Solan</strong></p>

<h2>1. Primary Research Reference: Lai &amp; Lin (Materials 2024, 17, 6203)</h2>
<p><strong>Title:</strong> Numerical Investigation and Device Architecture Optimization of Sb₂Se₃ Thin-Film Solar Cells Using SCAPS-1D</p>
<p><strong>Key Findings &amp; Numerical Benchmarks:</strong></p>
<ul>
  <li>Compared Substrate (Mo/Sb₂Se₃/CdS/i-ZnO/ITO/Al) vs. Superstrate (FTO/CdS/Sb₂Se₃/Al) architectures. Substrate configuration achieved higher baseline efficiency (14.23% vs. 10.02%) due to lower contact barrier with Mo compared to Al.</li>
  <li>Evaluated eight distinct Hole Transport Layers (HTLs): NiOx, CZTS, Cu₂O, CuO, CuI, CuSCN, CZ-TA, and Spiro-OMeTAD.</li>
  <li>Discovered that Cu₂O provides the optimal valence band offset (VBO ≈ +0.10 to +0.13 eV) and high hole mobility, producing a massive efficiency boost from 14.23% to 21.68% under optimized conditions.</li>
  <li>Optimal Cu₂O thickness determined to be 0.06 μm. Beyond 0.08 μm, series resistance increases without optical benefit.</li>
  <li>Parasitic resistance analysis confirmed series resistance must remain below 5 Ω·cm² and shunt resistance above 2000 Ω·cm² for high fill factor.</li>
</ul>

<h2>2. Secondary Research Reference: Basak &amp; Singh (Sol. Energy Mater. Sol. Cells 2021, 230, 111184)</h2>
<p><strong>Title:</strong> Numerical modelling and analysis of earth abundant Sb₂S₃ and Sb₂Se₃ based solar cells using SCAPS-1D</p>
<p><strong>Key Findings &amp; Numerical Benchmarks:</strong></p>
<ul>
  <li>Systematic baseline modeling of binary earth-abundant chalcogenides using SCAPS-1D.</li>
  <li>Absorber thickness optimization established that 0.8–1.5 μm Sb₂Se₃ is required to balance light harvesting with minority carrier diffusion length.</li>
  <li>Demonstrated that elevating bulk trap density above 10¹⁴ cm⁻³ triggers severe SRH recombination, collapsing carrier lifetime and Voc.</li>
  <li>Analyzed temperature sensitivity from 300 K to 400 K, confirming a negative temperature coefficient driven by exponential rise in dark reverse saturation current (J0).</li>
</ul>

<h2>3. Additional Research Reference: Moujoud et al. (Optik 2024, 303, 171723)</h2>
<p><strong>Title:</strong> Optimizing Sb₂Se₃ thin-film solar cells: A comprehensive simulation study of multiple influential factors</p>
<p><strong>Key Findings &amp; Numerical Benchmarks:</strong></p>
<ul>
  <li>Provided verified baseline properties for i-ZnO and ITO transparent conducting oxide layers.</li>
  <li>Evaluated interface recombination dynamics at buffer/absorber junctions.</li>
  <li>Validated direct optical absorption model sqrt(hv - Eg) for Sb₂Se₃ with absorption coefficients exceeding 10⁵ cm⁻¹.</li>
</ul>
</body>
</html>
"""

html_path = "Sb2Se3_SCAPS_Project/01_Research/Literature_Review_Notes.html"
docx_path = "Sb2Se3_SCAPS_Project/01_Research/Literature_Review_Notes.docx"

with open(html_path, "w", encoding="utf-8") as f:
    f.write(html)

subprocess.run(["textutil", "-convert", "docx", "-output", docx_path, html_path], check=True)
print(f"Created {docx_path}")
