import os

def create_svgs():
    os.makedirs('figures', exist_ok=True)

    # 1. Photovoltaic Principle Diagram
    svg1 = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 450" width="100%" height="100%">
  <defs>
    <linearGradient id="gradP" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#ffcccc" />
      <stop offset="100%" stop-color="#ffe6e6" />
    </linearGradient>
    <linearGradient id="gradN" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#e6f2ff" />
      <stop offset="100%" stop-color="#cce6ff" />
    </linearGradient>
    <linearGradient id="gradDep" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#fff2cc" />
      <stop offset="100%" stop-color="#ffe599" />
    </linearGradient>
    <marker id="arrow" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#333" />
    </marker>
    <marker id="arrowRed" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#cc0000" />
    </marker>
    <marker id="arrowBlue" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#0066cc" />
    </marker>
  </defs>

  <rect width="800" height="450" fill="#ffffff" />
  
  <!-- Semiconductor Slab -->
  <rect x="100" y="120" width="220" height="200" fill="url(#gradP)" stroke="#cc3333" stroke-width="2" />
  <rect x="320" y="120" width="160" height="200" fill="url(#gradDep)" stroke="#e6b800" stroke-width="2" />
  <rect x="480" y="120" width="220" height="200" fill="url(#gradN)" stroke="#0066cc" stroke-width="2" />

  <!-- Contacts -->
  <rect x="70" y="120" width="30" height="200" fill="#7f7f7f" stroke="#333" stroke-width="1.5" />
  <rect x="700" y="120" width="30" height="200" fill="#a6a6a6" stroke="#333" stroke-width="1.5" />

  <!-- Labels for regions -->
  <text x="180" y="155" font-family="Times New Roman, serif" font-size="20" font-weight="bold" fill="#990000" text-anchor="middle">p-type Absorber</text>
  <text x="180" y="180" font-family="Times New Roman, serif" font-size="14" fill="#660000" text-anchor="middle">(Majority Carriers: Holes h⁺)</text>

  <text x="400" y="145" font-family="Times New Roman, serif" font-size="18" font-weight="bold" fill="#b38600" text-anchor="middle">Depletion</text>
  <text x="400" y="168" font-family="Times New Roman, serif" font-size="18" font-weight="bold" fill="#b38600" text-anchor="middle">Region (W)</text>

  <text x="590" y="155" font-family="Times New Roman, serif" font-size="20" font-weight="bold" fill="#004080" text-anchor="middle">n-type Emitter/Buffer</text>
  <text x="590" y="180" font-family="Times New Roman, serif" font-size="14" fill="#002b55" text-anchor="middle">(Majority Carriers: Electrons e⁻)</text>

  <!-- Built-in Electric Field -->
  <line x1="450" y1="210" x2="350" y2="210" stroke="#333333" stroke-width="3" marker-end="url(#arrow)" />
  <text x="400" y="200" font-family="Times New Roman, serif" font-size="15" font-weight="bold" fill="#333" text-anchor="middle">Built-in Field (E_bi)</text>

  <!-- Incident Photons -->
  <g stroke="#ff9900" stroke-width="2.5" fill="none">
    <path d="M 360 30 Q 370 45 360 60 T 360 90" marker-end="url(#arrow)" />
    <path d="M 400 20 Q 410 35 400 50 T 400 85" marker-end="url(#arrow)" />
    <path d="M 440 30 Q 450 45 440 60 T 440 90" marker-end="url(#arrow)" />
  </g>
  <text x="400" y="15" font-family="Times New Roman, serif" font-size="16" font-weight="bold" fill="#cc6600" text-anchor="middle">Incident Solar Radiation (hν ≥ Eg)</text>

  <!-- Carrier Generation and Separation -->
  <circle cx="400" cy="255" r="9" fill="#0066cc" />
  <text x="400" y="260" font-family="sans-serif" font-size="12" fill="#fff" text-anchor="middle" font-weight="bold">e⁻</text>

  <circle cx="400" cy="285" r="9" fill="#cc0000" />
  <text x="400" y="290" font-family="sans-serif" font-size="12" fill="#fff" text-anchor="middle" font-weight="bold">h⁺</text>

  <!-- Separation arrows -->
  <path d="M 415 255 L 485 255" stroke="#0066cc" stroke-width="3" marker-end="url(#arrowBlue)" />
  <text x="510" y="250" font-family="Times New Roman, serif" font-size="13" fill="#0066cc">Electron drift</text>

  <path d="M 385 285 L 315 285" stroke="#cc0000" stroke-width="3" marker-end="url(#arrowRed)" />
  <text x="260" y="280" font-family="Times New Roman, serif" font-size="13" fill="#cc0000">Hole drift</text>

  <!-- External Circuit -->
  <path d="M 85 120 L 85 70 L 250 70" stroke="#333" stroke-width="2.5" fill="none" />
  <path d="M 715 120 L 715 70 L 550 70" stroke="#333" stroke-width="2.5" fill="none" />
  
  <!-- Load Resistor -->
  <rect x="250" y="55" width="60" height="30" fill="#ffffff" stroke="#333" stroke-width="2" />
  <text x="280" y="75" font-family="Times New Roman, serif" font-size="14" font-weight="bold" fill="#333" text-anchor="middle">Load (RL)</text>
  <line x1="310" y1="70" x2="550" y2="70" stroke="#333" stroke-width="2.5" />

  <!-- External Current Direction -->
  <line x1="220" y1="58" x2="160" y2="58" stroke="#cc0000" stroke-width="2" marker-end="url(#arrowRed)" />
  <text x="190" y="50" font-family="Times New Roman, serif" font-size="13" fill="#cc0000" text-anchor="middle">Current I</text>

  <line x1="580" y1="85" x2="640" y2="85" stroke="#0066cc" stroke-width="2" marker-end="url(#arrowBlue)" />
  <text x="610" y="102" font-family="Times New Roman, serif" font-size="13" fill="#0066cc" text-anchor="middle">Electron flow</text>

  <!-- Anode / Cathode -->
  <text x="85" y="345" font-family="Times New Roman, serif" font-size="14" font-weight="bold" fill="#333" text-anchor="middle">Back Contact</text>
  <text x="85" y="365" font-family="Times New Roman, serif" font-size="13" fill="#666" text-anchor="middle">(Anode, +)</text>

  <text x="715" y="345" font-family="Times New Roman, serif" font-size="14" font-weight="bold" fill="#333" text-anchor="middle">Front Contact</text>
  <text x="715" y="365" font-family="Times New Roman, serif" font-size="13" fill="#666" text-anchor="middle">(Cathode, -)</text>

  <text x="400" y="420" font-family="Times New Roman, serif" font-size="15" font-style="italic" fill="#444" text-anchor="middle">
    Figure 3.1: Fundamental operating mechanism of a p-n heterojunction solar cell under illumination.
  </text>
</svg>"""

    with open('figures/fig1_photovoltaic_principle.svg', 'w') as f:
        f.write(svg1)

    # 2. Sb2Se3 Crystal Structure Diagram (1D ribbons)
    svg2 = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 450" width="100%" height="100%">
  <rect width="800" height="450" fill="#ffffff" />
  
  <text x="400" y="40" font-family="Times New Roman, serif" font-size="22" font-weight="bold" fill="#1a365d" text-anchor="middle">
    One-Dimensional Crystal Structure of Antimony Selenide (Sb₂Se₃)
  </text>

  <!-- Ribbon 1 -->
  <g transform="translate(140, 80)">
    <rect x="0" y="20" width="140" height="250" rx="15" fill="#f0fdf4" stroke="#16a34a" stroke-width="2" stroke-dasharray="6,4" />
    <text x="70" y="10" font-family="Times New Roman, serif" font-size="15" font-weight="bold" fill="#15803d" text-anchor="middle">[Sb₄Se₆]ₙ Ribbon A</text>
    
    <!-- Covalent Bonds inside Ribbon -->
    <line x1="40" y1="60" x2="100" y2="80" stroke="#2563eb" stroke-width="3" />
    <line x1="100" y1="80" x2="40" y2="120" stroke="#2563eb" stroke-width="3" />
    <line x1="40" y1="120" x2="100" y2="150" stroke="#2563eb" stroke-width="3" />
    <line x1="100" y1="150" x2="40" y2="190" stroke="#2563eb" stroke-width="3" />
    <line x1="40" y1="190" x2="100" y2="230" stroke="#2563eb" stroke-width="3" />

    <!-- Sb Atoms -->
    <circle cx="40" cy="60" r="14" fill="#3b82f6" stroke="#1d4ed8" stroke-width="2" />
    <text x="40" y="65" font-family="sans-serif" font-size="11" fill="#fff" text-anchor="middle" font-weight="bold">Sb</text>
    <circle cx="40" cy="120" r="14" fill="#3b82f6" stroke="#1d4ed8" stroke-width="2" />
    <text x="40" y="125" font-family="sans-serif" font-size="11" fill="#fff" text-anchor="middle" font-weight="bold">Sb</text>
    <circle cx="40" cy="190" r="14" fill="#3b82f6" stroke="#1d4ed8" stroke-width="2" />
    <text x="40" y="195" font-family="sans-serif" font-size="11" fill="#fff" text-anchor="middle" font-weight="bold">Sb</text>

    <!-- Se Atoms -->
    <circle cx="100" cy="80" r="12" fill="#ef4444" stroke="#b91c1c" stroke-width="2" />
    <text x="100" y="84" font-family="sans-serif" font-size="10" fill="#fff" text-anchor="middle" font-weight="bold">Se</text>
    <circle cx="100" cy="150" r="12" fill="#ef4444" stroke="#b91c1c" stroke-width="2" />
    <text x="100" y="154" font-family="sans-serif" font-size="10" fill="#fff" text-anchor="middle" font-weight="bold">Se</text>
    <circle cx="100" cy="230" r="12" fill="#ef4444" stroke="#b91c1c" stroke-width="2" />
    <text x="100" y="234" font-family="sans-serif" font-size="10" fill="#fff" text-anchor="middle" font-weight="bold">Se</text>

    <text x="70" y="260" font-family="Times New Roman, serif" font-size="12" fill="#333" text-anchor="middle">Strong Covalent Bonds</text>
  </g>

  <!-- Van der Waals Interaction -->
  <g transform="translate(280, 180)">
    <line x1="10" y1="20" x2="70" y2="20" stroke="#9333ea" stroke-width="2.5" stroke-dasharray="4,4" />
    <line x1="10" y1="60" x2="70" y2="60" stroke="#9333ea" stroke-width="2.5" stroke-dasharray="4,4" />
    <line x1="10" y1="100" x2="70" y2="100" stroke="#9333ea" stroke-width="2.5" stroke-dasharray="4,4" />
    <text x="40" y="10" font-family="Times New Roman, serif" font-size="12" font-weight="bold" fill="#7e22ce" text-anchor="middle">Weak vdW</text>
    <text x="40" y="130" font-family="Times New Roman, serif" font-size="12" font-style="italic" fill="#581c87" text-anchor="middle">No Dangling Bonds</text>
  </g>

  <!-- Ribbon 2 -->
  <g transform="translate(360, 80)">
    <rect x="0" y="20" width="140" height="250" rx="15" fill="#f0fdf4" stroke="#16a34a" stroke-width="2" stroke-dasharray="6,4" />
    <text x="70" y="10" font-family="Times New Roman, serif" font-size="15" font-weight="bold" fill="#15803d" text-anchor="middle">[Sb₄Se₆]ₙ Ribbon B</text>
    
    <!-- Covalent Bonds inside Ribbon -->
    <line x1="40" y1="60" x2="100" y2="80" stroke="#2563eb" stroke-width="3" />
    <line x1="100" y1="80" x2="40" y2="120" stroke="#2563eb" stroke-width="3" />
    <line x1="40" y1="120" x2="100" y2="150" stroke="#2563eb" stroke-width="3" />
    <line x1="100" y1="150" x2="40" y2="190" stroke="#2563eb" stroke-width="3" />
    <line x1="40" y1="190" x2="100" y2="230" stroke="#2563eb" stroke-width="3" />

    <!-- Sb Atoms -->
    <circle cx="40" cy="60" r="14" fill="#3b82f6" stroke="#1d4ed8" stroke-width="2" />
    <text x="40" y="65" font-family="sans-serif" font-size="11" fill="#fff" text-anchor="middle" font-weight="bold">Sb</text>
    <circle cx="40" cy="120" r="14" fill="#3b82f6" stroke="#1d4ed8" stroke-width="2" />
    <text x="40" y="125" font-family="sans-serif" font-size="11" fill="#fff" text-anchor="middle" font-weight="bold">Sb</text>
    <circle cx="40" cy="190" r="14" fill="#3b82f6" stroke="#1d4ed8" stroke-width="2" />
    <text x="40" y="195" font-family="sans-serif" font-size="11" fill="#fff" text-anchor="middle" font-weight="bold">Sb</text>

    <!-- Se Atoms -->
    <circle cx="100" cy="80" r="12" fill="#ef4444" stroke="#b91c1c" stroke-width="2" />
    <text x="100" y="84" font-family="sans-serif" font-size="10" fill="#fff" text-anchor="middle" font-weight="bold">Se</text>
    <circle cx="100" cy="150" r="12" fill="#ef4444" stroke="#b91c1c" stroke-width="2" />
    <text x="100" y="154" font-family="sans-serif" font-size="10" fill="#fff" text-anchor="middle" font-weight="bold">Se</text>
    <circle cx="100" cy="230" r="12" fill="#ef4444" stroke="#b91c1c" stroke-width="2" />
    <text x="100" y="234" font-family="sans-serif" font-size="10" fill="#fff" text-anchor="middle" font-weight="bold">Se</text>

    <text x="70" y="260" font-family="Times New Roman, serif" font-size="12" fill="#333" text-anchor="middle">Strong Covalent Bonds</text>
  </g>

  <!-- Structural Explanations -->
  <g transform="translate(540, 110)">
    <rect x="0" y="0" width="220" height="200" rx="8" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.5" />
    <text x="110" y="25" font-family="Times New Roman, serif" font-size="16" font-weight="bold" fill="#0f172a" text-anchor="middle">Key Characteristics</text>
    
    <text x="15" y="60" font-family="Times New Roman, serif" font-size="13" fill="#334155">• Space Group: Pnma (Orthorhombic)</text>
    <text x="15" y="85" font-family="Times New Roman, serif" font-size="13" fill="#334155">• Ribbons extend along [001] (c-axis)</text>
    <text x="15" y="110" font-family="Times New Roman, serif" font-size="13" fill="#334155">• High carrier mobility along c-axis</text>
    <text x="15" y="135" font-family="Times New Roman, serif" font-size="13" fill="#334155">• Benign grain boundary surfaces</text>
    <text x="15" y="160" font-family="Times New Roman, serif" font-size="13" fill="#334155">• Absence of dangling bonds</text>
    <text x="15" y="185" font-family="Times New Roman, serif" font-size="13" fill="#334155">• Low recombination velocity</text>
  </g>

  <!-- Orientation Axes -->
  <g transform="translate(60, 310)">
    <line x1="20" y1="60" x2="20" y2="10" stroke="#333" stroke-width="2" marker-end="url(#arrow)" />
    <text x="20" y="5" font-family="Times New Roman, serif" font-size="12" font-weight="bold" text-anchor="middle">c-axis [001]</text>
    <text x="25" y="38" font-family="Times New Roman, serif" font-size="11" fill="#666">Covalent transport</text>

    <line x1="20" y1="60" x2="80" y2="60" stroke="#333" stroke-width="2" marker-end="url(#arrow)" />
    <text x="95" y="64" font-family="Times New Roman, serif" font-size="12" font-weight="bold">a/b-axes</text>
    <text x="50" y="75" font-family="Times New Roman, serif" font-size="11" fill="#666">vdW hopping</text>
  </g>

  <text x="400" y="420" font-family="Times New Roman, serif" font-size="15" font-style="italic" fill="#444" text-anchor="middle">
    Figure 1.1: Schematic representation of the quasi-one-dimensional ribbon structure of orthorhombic Sb₂Se₃.
  </text>
</svg>"""

    with open('figures/fig2_sb2se3_crystal_structure.svg', 'w') as f:
        f.write(svg2)

    # 3. Multilayer Device Architecture Diagram
    svg3 = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 850 480" width="100%" height="100%">
  <rect width="850" height="480" fill="#ffffff" />
  
  <text x="425" y="35" font-family="Times New Roman, serif" font-size="22" font-weight="bold" fill="#0f172a" text-anchor="middle">
    Proposed Heterojunction Solar Cell Device Architecture
  </text>
  <text x="425" y="60" font-family="Times New Roman, serif" font-size="16" fill="#475569" text-anchor="middle">
    Mo / Cu₂O (HTL) / Sb₂Se₃ (Absorber) / CdS (Buffer) / i-ZnO / ITO / Al
  </text>

  <!-- Incoming Light from Front (Right/Top) -->
  <g transform="translate(680, 80)">
    <g stroke="#f59e0b" stroke-width="2.5" fill="none">
      <path d="M 0 0 L 0 50" marker-end="url(#arrow)" />
      <path d="M 30 -10 L 30 50" marker-end="url(#arrow)" />
      <path d="M 60 0 L 60 50" marker-end="url(#arrow)" />
    </g>
    <text x="30" y="-20" font-family="Times New Roman, serif" font-size="14" font-weight="bold" fill="#d97706" text-anchor="middle">
      Sunlight (AM1.5G, 100 mW/cm²)
    </text>
  </g>

  <!-- Front Grid Contact: Al -->
  <rect x="520" y="140" width="60" height="20" fill="#cbd5e1" stroke="#475569" stroke-width="1.5" />
  <rect x="680" y="140" width="60" height="20" fill="#cbd5e1" stroke="#475569" stroke-width="1.5" />
  <text x="630" y="132" font-family="Times New Roman, serif" font-size="13" font-weight="bold" fill="#334155" text-anchor="middle">Al Front Metal Grid</text>

  <!-- Device Layers Stack -->
  <!-- Layer 6: ITO Front TCO -->
  <rect x="150" y="160" width="600" height="35" fill="#e0f2fe" stroke="#0284c7" stroke-width="1.5" />
  <text x="450" y="182" font-family="Times New Roman, serif" font-size="14" font-weight="bold" fill="#0369a1" text-anchor="middle">
    ITO (Transparent Conducting Oxide) — 300 nm (0.30 µm), Eg = 3.60 eV, Nd = 1×10²⁰ cm⁻³
  </text>

  <!-- Layer 5: i-ZnO Window Buffer -->
  <rect x="150" y="195" width="600" height="25" fill="#fef9c3" stroke="#ca8a04" stroke-width="1.5" />
  <text x="450" y="212" font-family="Times New Roman, serif" font-size="13" font-weight="bold" fill="#854d0e" text-anchor="middle">
    i-ZnO (Intermediate High-Resistivity Layer) — 50 nm (0.05 µm), Eg = 3.30 eV
  </text>

  <!-- Layer 4: CdS Buffer Layer -->
  <rect x="150" y="220" width="600" height="30" fill="#fef08a" stroke="#eab308" stroke-width="1.5" />
  <text x="450" y="240" font-family="Times New Roman, serif" font-size="13" font-weight="bold" fill="#a16207" text-anchor="middle">
    n-CdS (Buffer Layer) — 70 nm (0.07 µm), Eg = 2.40 eV, Nd = 1×10¹⁷ cm⁻³
  </text>

  <!-- Layer 3: Main Absorber Sb2Se3 -->
  <rect x="150" y="250" width="600" height="110" fill="#dbeafe" stroke="#2563eb" stroke-width="2" />
  <text x="450" y="295" font-family="Times New Roman, serif" font-size="16" font-weight="bold" fill="#1e40af" text-anchor="middle">
    p-Sb₂Se₃ (Main Light Absorber Layer)
  </text>
  <text x="450" y="320" font-family="Times New Roman, serif" font-size="14" fill="#1e3a8a" text-anchor="middle">
    Thickness: 1.50 µm (optimized range: 0.4–3.0 µm) | Eg = 1.20 eV | Na = 1×10¹⁶ cm⁻³
  </text>

  <!-- Layer 2: Cu2O HTL -->
  <rect x="150" y="360" width="600" height="30" fill="#fed7aa" stroke="#ea580c" stroke-width="1.5" />
  <text x="450" y="380" font-family="Times New Roman, serif" font-size="13" font-weight="bold" fill="#9a3412" text-anchor="middle">
    p⁺-Cu₂O (Hole Transport Layer / BSF) — 60 nm (0.06 µm), Eg = 2.17 eV, Na = 1×10¹⁹ cm⁻³
  </text>

  <!-- Layer 1: Mo Back Contact -->
  <rect x="150" y="390" width="600" height="40" fill="#94a3b8" stroke="#475569" stroke-width="2" />
  <text x="450" y="415" font-family="Times New Roman, serif" font-size="14" font-weight="bold" fill="#0f172a" text-anchor="middle">
    Molybdenum (Mo) Back Electrode — Work Function Φm = 4.90 eV
  </text>

  <!-- Glass Substrate indication -->
  <text x="450" y="445" font-family="Times New Roman, serif" font-size="12" font-style="italic" fill="#64748b" text-anchor="middle">
    Soda-Lime Glass Substrate (SLG) Base
  </text>

  <!-- Side Annotations -->
  <g transform="translate(60, 260)">
    <line x1="60" y1="130" x2="60" y2="-90" stroke="#0f172a" stroke-width="2" marker-end="url(#arrow)" />
    <text x="45" y="20" font-family="Times New Roman, serif" font-size="13" font-weight="bold" fill="#0f172a" text-anchor="middle" transform="rotate(-90 45,20)">
      Carrier Extraction Stack
    </text>
  </g>

  <text x="425" y="470" font-family="Times New Roman, serif" font-size="15" font-style="italic" fill="#444" text-anchor="middle">
    Figure 4.1: Cross-sectional schematic diagram of the simulated substrate-configured Sb₂Se₃ solar cell.
  </text>
</svg>"""

    with open('figures/fig3_device_architecture.svg', 'w') as f:
        f.write(svg3)

    # 4. Energy Band Alignment Diagram
    svg4 = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 850 480" width="100%" height="100%">
  <rect width="850" height="480" fill="#ffffff" />
  
  <text x="425" y="35" font-family="Times New Roman, serif" font-size="22" font-weight="bold" fill="#0f172a" text-anchor="middle">
    Energy Band Alignment and Heterojunction Band Offsets
  </text>

  <!-- Energy Axis -->
  <line x1="60" y1="420" x2="60" y2="70" stroke="#333" stroke-width="2" marker-end="url(#arrow)" />
  <text x="40" y="70" font-family="Times New Roman, serif" font-size="14" font-weight="bold" fill="#333" text-anchor="middle">E (eV)</text>
  
  <!-- Vacuum Level Evac = 0 eV -->
  <line x1="60" y1="90" x2="800" y2="90" stroke="#94a3b8" stroke-width="1.5" stroke-dasharray="6,4" />
  <text x="750" y="82" font-family="Times New Roman, serif" font-size="13" fill="#64748b">Vacuum Level (E_vac = 0 eV)</text>

  <!-- Regions demarcated by vertical dashed lines -->
  <!-- Mo: 90-190 | Cu2O: 190-310 | Sb2Se3: 310-520 | CdS: 520-630 | i-ZnO: 630-710 | ITO: 710-800 -->
  <line x1="190" y1="90" x2="190" y2="430" stroke="#cbd5e1" stroke-width="1.5" stroke-dasharray="4,4" />
  <line x1="310" y1="90" x2="310" y2="430" stroke="#cbd5e1" stroke-width="1.5" stroke-dasharray="4,4" />
  <line x1="520" y1="90" x2="520" y2="430" stroke="#cbd5e1" stroke-width="1.5" stroke-dasharray="4,4" />
  <line x1="630" y1="90" x2="630" y2="430" stroke="#cbd5e1" stroke-width="1.5" stroke-dasharray="4,4" />
  <line x1="710" y1="90" x2="710" y2="430" stroke="#cbd5e1" stroke-width="1.5" stroke-dasharray="4,4" />

  <!-- Region Labels at Top -->
  <text x="140" y="115" font-family="Times New Roman, serif" font-size="14" font-weight="bold" fill="#334155" text-anchor="middle">Mo Contact</text>
  <text x="250" y="115" font-family="Times New Roman, serif" font-size="14" font-weight="bold" fill="#ea580c" text-anchor="middle">Cu₂O (HTL)</text>
  <text x="415" y="115" font-family="Times New Roman, serif" font-size="14" font-weight="bold" fill="#1d4ed8" text-anchor="middle">p-Sb₂Se₃</text>
  <text x="575" y="115" font-family="Times New Roman, serif" font-size="14" font-weight="bold" fill="#a16207" text-anchor="middle">n-CdS</text>
  <text x="670" y="115" font-family="Times New Roman, serif" font-size="13" font-weight="bold" fill="#854d0e" text-anchor="middle">i-ZnO</text>
  <text x="755" y="115" font-family="Times New Roman, serif" font-size="13" font-weight="bold" fill="#0284c7" text-anchor="middle">ITO / Al</text>

  <!-- Fermi Level EF in Mo -->
  <line x1="90" y1="335" x2="190" y2="335" stroke="#000" stroke-width="3" />
  <text x="140" y="325" font-family="Times New Roman, serif" font-size="12" font-weight="bold" fill="#000" text-anchor="middle">Φm = 4.90 eV</text>

  <!-- Conduction Band (Ec) Blue Lines -->
  <!-- Cu2O: χ = 3.20 eV -> y = 250 -->
  <line x1="190" y1="250" x2="310" y2="250" stroke="#2563eb" stroke-width="3" />
  <text x="250" y="240" font-family="Times New Roman, serif" font-size="12" fill="#2563eb" text-anchor="middle">Ec (χ=3.2 eV)</text>

  <!-- Sb2Se3: χ = 4.30 eV -> y = 305 -->
  <line x1="310" y1="305" x2="490" y2="305" stroke="#2563eb" stroke-width="3" />
  <!-- Bending in depletion region -->
  <path d="M 490 305 Q 515 305 520 295" stroke="#2563eb" stroke-width="3" fill="none" />
  <text x="400" y="295" font-family="Times New Roman, serif" font-size="12" fill="#2563eb" text-anchor="middle">Ec (χ=4.30 eV)</text>

  <!-- CdS: χ = 4.20 eV -> y = 300 -->
  <line x1="520" y1="300" x2="630" y2="270" stroke="#2563eb" stroke-width="3" />
  <text x="575" y="260" font-family="Times New Roman, serif" font-size="12" fill="#2563eb" text-anchor="middle">Ec (χ=4.2 eV)</text>

  <!-- i-ZnO: χ = 4.50 eV -> y = 315 -->
  <line x1="630" y1="315" x2="710" y2="305" stroke="#2563eb" stroke-width="3" />

  <!-- ITO: χ = 4.00 eV -> y = 290 -->
  <line x1="710" y1="290" x2="800" y2="290" stroke="#2563eb" stroke-width="3" />

  <!-- Valence Band (Ev) Red Lines -->
  <!-- Cu2O: Ev = 3.2 + 2.17 = 5.37 eV -> y = 360 -->
  <line x1="190" y1="360" x2="310" y2="360" stroke="#dc2626" stroke-width="3" />
  <text x="250" y="380" font-family="Times New Roman, serif" font-size="12" fill="#dc2626" text-anchor="middle">Ev (5.37 eV)</text>

  <!-- Sb2Se3: Ev = 4.3 + 1.20 = 5.50 eV -> y = 370 -->
  <line x1="310" y1="370" x2="490" y2="370" stroke="#dc2626" stroke-width="3" />
  <path d="M 490 370 Q 515 370 520 360" stroke="#dc2626" stroke-width="3" fill="none" />
  <text x="400" y="390" font-family="Times New Roman, serif" font-size="12" fill="#dc2626" text-anchor="middle">Ev (5.50 eV)</text>

  <!-- CdS: Ev = 4.2 + 2.40 = 6.60 eV -> y = 430 -->
  <line x1="520" y1="430" x2="630" y2="400" stroke="#dc2626" stroke-width="3" />
  <text x="575" y="420" font-family="Times New Roman, serif" font-size="12" fill="#dc2626" text-anchor="middle">Ev (6.6 eV)</text>

  <!-- Offsets Annotations -->
  <!-- Electron Barrier at HTL: ΔEc = 1.10 eV -->
  <line x1="310" y1="250" x2="310" y2="305" stroke="#7c3aed" stroke-width="2" marker-end="url(#arrow)" marker-start="url(#arrow)" />
  <text x="345" y="275" font-family="Times New Roman, serif" font-size="11" font-weight="bold" fill="#7c3aed">ΔEc = 1.10 eV</text>
  <text x="345" y="288" font-family="Times New Roman, serif" font-size="10" fill="#6d28d9">(Electron Block)</text>

  <!-- Hole Extraction at HTL: ΔEv = 0.13 eV (Spike) -->
  <line x1="310" y1="360" x2="310" y2="370" stroke="#16a34a" stroke-width="2" />
  <text x="270" y="415" font-family="Times New Roman, serif" font-size="11" font-weight="bold" fill="#15803d">ΔEv = +0.13 eV</text>
  <text x="270" y="428" font-family="Times New Roman, serif" font-size="10" fill="#166534">(Quasi-Ohmic)</text>

  <!-- Conduction Band Offset at CdS: ΔEc = +0.10 eV (Spike) -->
  <text x="545" y="325" font-family="Times New Roman, serif" font-size="11" font-weight="bold" fill="#b45309">ΔEc = +0.10 eV</text>
  <text x="545" y="338" font-family="Times New Roman, serif" font-size="10" fill="#92400e">(Favorable Spike)</text>

  <!-- Hole Blocking at Buffer: ΔEv = 1.10 eV -->
  <text x="560" y="380" font-family="Times New Roman, serif" font-size="11" font-weight="bold" fill="#b91c1c">ΔEv = 1.10 eV</text>
  <text x="560" y="393" font-family="Times New Roman, serif" font-size="10" fill="#991b1b">(Hole Barrier)</text>

  <!-- Equilibrium Fermi Level (dashed line across) -->
  <line x1="90" y1="345" x2="800" y2="345" stroke="#10b981" stroke-width="2" stroke-dasharray="5,3" />
  <text x="760" y="340" font-family="Times New Roman, serif" font-size="12" font-weight="bold" fill="#047857">EF (Equilibrium)</text>

  <text x="425" y="465" font-family="Times New Roman, serif" font-size="15" font-style="italic" fill="#444" text-anchor="middle">
    Figure 3.2: Equilibrium energy band diagram and band offsets across the Mo/Cu₂O/Sb₂Se₃/CdS/i-ZnO/ITO heterojunction.
  </text>
</svg>"""

    with open('figures/fig4_energy_band_alignment.svg', 'w') as f:
        f.write(svg4)

    # 5. Solar Cell Equivalent Circuit
    svg5 = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 400" width="100%" height="100%">
  <rect width="800" height="400" fill="#ffffff" />
  
  <text x="400" y="35" font-family="Times New Roman, serif" font-size="22" font-weight="bold" fill="#0f172a" text-anchor="middle">
    Single-Diode Equivalent Circuit of a Practical Solar Cell
  </text>

  <!-- Main Rails -->
  <!-- Top Rail -->
  <line x1="120" y1="120" x2="520" y2="120" stroke="#1e293b" stroke-width="3" />
  <!-- Bottom Rail -->
  <line x1="120" y1="280" x2="680" y2="280" stroke="#1e293b" stroke-width="3" />

  <!-- Photocurrent Source (JL) -->
  <g transform="translate(120, 200)">
    <circle cx="0" cy="0" r="28" fill="#f8fafc" stroke="#2563eb" stroke-width="2.5" />
    <line x1="0" y1="-28" x2="0" y2="-80" stroke="#1e293b" stroke-width="3" />
    <line x1="0" y1="28" x2="0" y2="80" stroke="#1e293b" stroke-width="3" />
    <!-- Arrow pointing down -->
    <line x1="0" y1="-14" x2="0" y2="14" stroke="#2563eb" stroke-width="3" marker-end="url(#arrowBlue)" />
    <text x="-40" y="5" font-family="Times New Roman, serif" font-size="18" font-weight="bold" fill="#1d4ed8" text-anchor="middle">JL</text>
  </g>

  <!-- Junction Diode (D) -->
  <g transform="translate(260, 200)">
    <line x1="0" y1="-80" x2="0" y2="-18" stroke="#1e293b" stroke-width="3" />
    <line x1="0" y1="18" x2="0" y2="80" stroke="#1e293b" stroke-width="3" />
    <!-- Diode Triangle and Bar pointing down -->
    <polygon points="-18,-18 18,-18 0,18" fill="#dc2626" stroke="#b91c1c" stroke-width="2" />
    <line x1="-18" y1="18" x2="18" y2="18" stroke="#b91c1c" stroke-width="3" />
    <text x="35" y="5" font-family="Times New Roman, serif" font-size="18" font-weight="bold" fill="#b91c1c" text-anchor="middle">D (ID)</text>
  </g>

  <!-- Shunt Resistor (Rsh) -->
  <g transform="translate(400, 200)">
    <line x1="0" y1="-80" x2="0" y2="-35" stroke="#1e293b" stroke-width="3" />
    <line x1="0" y1="35" x2="0" y2="80" stroke="#1e293b" stroke-width="3" />
    <rect x="-15" y="-35" width="30" height="70" fill="#f8fafc" stroke="#475569" stroke-width="2.5" />
    <text x="45" y="5" font-family="Times New Roman, serif" font-size="18" font-weight="bold" fill="#334155" text-anchor="middle">Rsh (Ish)</text>
  </g>

  <!-- Series Resistor (Rs) on Top Rail -->
  <g transform="translate(560, 120)">
    <rect x="0" y="-15" width="70" height="30" fill="#f8fafc" stroke="#475569" stroke-width="2.5" />
    <text x="35" y="-25" font-family="Times New Roman, serif" font-size="18" font-weight="bold" fill="#334155" text-anchor="middle">Rs</text>
    <line x1="70" y1="0" x2="120" y2="0" stroke="#1e293b" stroke-width="3" />
  </g>

  <!-- Output Terminals -->
  <circle cx="680" cy="120" r="6" fill="#0f172a" />
  <circle cx="680" cy="280" r="6" fill="#0f172a" />
  
  <text x="705" y="125" font-family="Times New Roman, serif" font-size="20" font-weight="bold" fill="#0f172a">+</text>
  <text x="705" y="285" font-family="Times New Roman, serif" font-size="24" font-weight="bold" fill="#0f172a">−</text>
  
  <!-- Terminal Voltage V and Load Current I -->
  <line x1="680" y1="140" x2="680" y2="260" stroke="#64748b" stroke-width="1.5" stroke-dasharray="4,4" />
  <text x="715" y="205" font-family="Times New Roman, serif" font-size="18" font-weight="bold" fill="#0f172a">V</text>

  <!-- Output Current Arrow -->
  <line x1="620" y1="95" x2="670" y2="95" stroke="#16a34a" stroke-width="3" marker-end="url(#arrow)" />
  <text x="645" y="85" font-family="Times New Roman, serif" font-size="16" font-weight="bold" fill="#15803d">I</text>

  <!-- Mathematical Formula -->
  <text x="400" y="340" font-family="Times New Roman, serif" font-size="16" fill="#1e293b" text-anchor="middle">
    Governing Equation: J(V) = J₀ [ exp( q(V + J·Rs) / (n·k_B·T) ) − 1 ] + (V + J·Rs)/Rsh − J_L
  </text>

  <text x="400" y="380" font-family="Times New Roman, serif" font-size="15" font-style="italic" fill="#444" text-anchor="middle">
    Figure 3.3: Solar cell equivalent lumped circuit incorporating parasitic series (Rs) and shunt (Rsh) resistances.
  </text>
</svg>"""

    with open('figures/fig5_equivalent_circuit.svg', 'w') as f:
        f.write(svg5)

    # 6. SCAPS-1D Workflow Flowchart
    svg6 = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 850 500" width="100%" height="100%">
  <rect width="850" height="500" fill="#ffffff" />
  
  <text x="425" y="35" font-family="Times New Roman, serif" font-size="22" font-weight="bold" fill="#0f172a" text-anchor="middle">
    SCAPS-1D Numerical Device Simulation Workflow
  </text>

  <!-- Flowchart Boxes -->
  <!-- Step 1: Definition -->
  <rect x="50" y="70" width="220" height="70" rx="8" fill="#eff6ff" stroke="#3b82f6" stroke-width="2" />
  <text x="160" y="98" font-family="Times New Roman, serif" font-size="15" font-weight="bold" fill="#1d4ed8" text-anchor="middle">1. Solar Cell Definition</text>
  <text x="160" y="122" font-family="Times New Roman, serif" font-size="12" fill="#1e40af" text-anchor="middle">Define Multilayer Stack &amp; Contacts</text>

  <line x1="270" y1="105" x2="310" y2="105" stroke="#333" stroke-width="2" marker-end="url(#arrow)" />

  <!-- Step 2: Layer Properties -->
  <rect x="310" y="70" width="230" height="70" rx="8" fill="#f0fdf4" stroke="#22c55e" stroke-width="2" />
  <text x="425" y="98" font-family="Times New Roman, serif" font-size="15" font-weight="bold" fill="#15803d" text-anchor="middle">2. Material Parameters</text>
  <text x="425" y="122" font-family="Times New Roman, serif" font-size="12" fill="#166534" text-anchor="middle">Eg, χ, εr, Nc, Nv, μ, Doping (Na/Nd)</text>

  <line x1="540" y1="105" x2="580" y2="105" stroke="#333" stroke-width="2" marker-end="url(#arrow)" />

  <!-- Step 3: Defect States -->
  <rect x="580" y="70" width="220" height="70" rx="8" fill="#fefce8" stroke="#eab308" stroke-width="2" />
  <text x="690" y="98" font-family="Times New Roman, serif" font-size="15" font-weight="bold" fill="#a16207" text-anchor="middle">3. Recombination Models</text>
  <text x="690" y="122" font-family="Times New Roman, serif" font-size="12" fill="#854d0e" text-anchor="middle">Bulk Defects (Nt) &amp; Interface Traps</text>

  <!-- Down Arrow to Step 4 -->
  <path d="M 690 140 L 690 180 L 425 180 L 425 210" stroke="#333" stroke-width="2" marker-end="url(#arrow)" fill="none" />

  <!-- Step 4: Action Panel -->
  <rect x="290" y="210" width="270" height="70" rx="8" fill="#fdf4ff" stroke="#c084fc" stroke-width="2" />
  <text x="425" y="238" font-family="Times New Roman, serif" font-size="15" font-weight="bold" fill="#7e22ce" text-anchor="middle">4. Action Panel Configuration</text>
  <text x="425" y="262" font-family="Times New Roman, serif" font-size="12" fill="#6b21a8" text-anchor="middle">T (300K), AM1.5G Spectrum, I-V Sweep</text>

  <line x1="425" y1="280" x2="425" y2="320" stroke="#333" stroke-width="2" marker-end="url(#arrow)" />

  <!-- Step 5: Solver Execution -->
  <rect x="270" y="320" width="310" height="80" rx="8" fill="#fff7ed" stroke="#f97316" stroke-width="2" />
  <text x="425" y="348" font-family="Times New Roman, serif" font-size="15" font-weight="bold" fill="#c2410c" text-anchor="middle">5. Coupled PDE Numerical Solver</text>
  <text x="425" y="370" font-family="Times New Roman, serif" font-size="12" fill="#9a3412" text-anchor="middle">Finite Difference Discretization &amp; Newton-Raphson</text>
  <text x="425" y="388" font-family="Times New Roman, serif" font-size="12" font-style="italic" fill="#7c2d12" text-anchor="middle">Solves Poisson + Electron/Hole Continuity</text>

  <line x1="425" y1="400" x2="425" y2="430" stroke="#333" stroke-width="2" marker-end="url(#arrow)" />

  <!-- Step 6: Outputs -->
  <g transform="translate(100, 430)">
    <rect x="0" y="0" width="140" height="35" rx="6" fill="#f1f5f9" stroke="#64748b" stroke-width="1.5" />
    <text x="70" y="22" font-family="Times New Roman, serif" font-size="12" font-weight="bold" fill="#334155" text-anchor="middle">Dark &amp; Light J-V</text>
  </g>
  <g transform="translate(260, 430)">
    <rect x="0" y="0" width="150" height="35" rx="6" fill="#f1f5f9" stroke="#64748b" stroke-width="1.5" />
    <text x="75" y="22" font-family="Times New Roman, serif" font-size="12" font-weight="bold" fill="#334155" text-anchor="middle">P-V Curves &amp; Voc/Jsc</text>
  </g>
  <g transform="translate(430, 430)">
    <rect x="0" y="0" width="150" height="35" rx="6" fill="#f1f5f9" stroke="#64748b" stroke-width="1.5" />
    <text x="75" y="22" font-family="Times New Roman, serif" font-size="12" font-weight="bold" fill="#334155" text-anchor="middle">Energy Band Diagram</text>
  </g>
  <g transform="translate(600, 430)">
    <rect x="0" y="0" width="150" height="35" rx="6" fill="#f1f5f9" stroke="#64748b" stroke-width="1.5" />
    <text x="75" y="22" font-family="Times New Roman, serif" font-size="12" font-weight="bold" fill="#334155" text-anchor="middle">Quantum Efficiency QE</text>
  </g>

  <!-- Connect Step 5 to outputs -->
  <line x1="170" y1="415" x2="675" y2="415" stroke="#333" stroke-width="1.5" />
  <line x1="170" y1="415" x2="170" y2="430" stroke="#333" stroke-width="1.5" marker-end="url(#arrow)" />
  <line x1="335" y1="415" x2="335" y2="430" stroke="#333" stroke-width="1.5" marker-end="url(#arrow)" />
  <line x1="505" y1="415" x2="505" y2="430" stroke="#333" stroke-width="1.5" marker-end="url(#arrow)" />
  <line x1="675" y1="415" x2="675" y2="430" stroke="#333" stroke-width="1.5" marker-end="url(#arrow)" />

  <text x="425" y="490" font-family="Times New Roman, serif" font-size="14" font-style="italic" fill="#444" text-anchor="middle">
    Figure 4.2: Structured simulation protocol and data execution pipeline in SCAPS-1D.
  </text>
</svg>"""

    with open('figures/fig6_scaps_workflow.svg', 'w') as f:
        f.write(svg6)

    print("All 6 SVG figures created successfully!")

if __name__ == '__main__':
    create_svgs()
