# -*- coding: utf-8 -*-
"""
Create Screenshot_Index.csv in accordance with Section 13 checklist
"""

import os
import csv

index_rows = [
    ["Screenshot #", "Filename", "Experiment / Panel", "What it Demonstrates", "Date Captured", "Verification Status"],
    ["1", "01_Action_Panel.png", "Device Setup", "SCAPS-1D Action panel with 300K, AM1.5G, sweep limits", "2026-11-24", "MISSING (Awaiting Run)"],
    ["2", "02_Definition_Panel.png", "Device Setup", "Solar Cell Definition panel showing 7-layer stack", "2026-11-24", "MISSING (Awaiting Run)"],
    ["3", "03_Cu2O_Properties.png", "Device Setup", "Layer 1 Cu2O properties (W=0.06um, Eg=2.17eV, chi=3.2eV, NA=1e19)", "2026-11-24", "MISSING (Awaiting Run)"],
    ["4", "04_Sb2Se3_Properties.png", "Device Setup", "Layer 2 Sb2Se3 properties (W=1.5um, Eg=1.20eV, chi=4.3eV, NA=1e16)", "2026-11-24", "MISSING (Awaiting Run)"],
    ["5", "05_CdS_Properties.png", "Device Setup", "Layer 3 CdS properties (W=0.07um, Eg=2.40eV, chi=4.2eV, ND=1e17)", "2026-11-24", "MISSING (Awaiting Run)"],
    ["6", "06_iZnO_Properties.png", "Device Setup", "Layer 4 i-ZnO properties (W=0.05um, Eg=3.30eV, chi=4.5eV, ND=1e18)", "2026-11-24", "MISSING (Awaiting Run)"],
    ["7", "07_ITO_Properties.png", "Device Setup", "Layer 5 ITO properties (W=0.30um, Eg=3.60eV, chi=4.0eV, ND=1e20)", "2026-11-24", "MISSING (Awaiting Run)"],
    ["8", "08_Bulk_Defects.png", "Device Setup", "Sb2Se3 bulk defect configuration (Nt=1e14 cm^-3, sigma=1e-15 cm^2)", "2026-11-24", "MISSING (Awaiting Run)"],
    ["9", "09_Interface_Defects.png", "Device Setup", "Cu2O/Sb2Se3 and Sb2Se3/CdS interface defect configuration", "2026-11-24", "MISSING (Awaiting Run)"],
    ["10", "10_Contacts_Panel.png", "Device Setup", "Left (Mo, 4.90eV) and Right (Al, 4.28eV) contact parameters", "2026-11-24", "MISSING (Awaiting Run)"],
    ["11", "11_Dark_JV.png", "Exp A (Baseline)", "Dark J-V rectifying diode curve from 0.00 to 1.00 V", "2026-11-24", "MISSING (Awaiting Run)"],
    ["12", "12_Illuminated_JV.png", "Exp B (Baseline)", "Illuminated J-V and P-V curve with Voc, Jsc, FF, PCE under AM1.5G", "2026-11-24", "MISSING (Awaiting Run)"],
    ["13", "13_Energy_Band_Diagram.png", "Exp C (Baseline)", "Equilibrium energy band diagram (Ec, Ev, EF) across all layers", "2026-11-24", "MISSING (Awaiting Run)"],
    ["14", "14_Quantum_Efficiency.png", "Exp D (Baseline)", "Spectral external quantum efficiency (EQE) curve", "2026-11-24", "MISSING (Awaiting Run)"],
    ["15", "15_Cu2O_Thickness_Batch.png", "Exp 1 (Optimization)", "SCAPS batch setup varying Cu2O thickness (0.01-0.12 μm)", "2026-11-24", "MISSING (Awaiting Run)"],
    ["16", "16_Cu2O_Thickness_Results.png", "Exp 1 (Optimization)", "Parametric curve of Voc, Jsc, FF, PCE vs Cu2O thickness", "2026-11-24", "MISSING (Awaiting Run)"],
    ["17", "17_Sb2Se3_Thickness_Batch.png", "Exp 2 (Optimization)", "SCAPS batch setup varying Sb2Se3 thickness (0.4-3.0 μm)", "2026-11-24", "MISSING (Awaiting Run)"],
    ["18", "18_Sb2Se3_Thickness_Results.png", "Exp 2 (Optimization)", "Parametric curve of Voc, Jsc, FF, PCE vs Sb2Se3 thickness", "2026-11-24", "MISSING (Awaiting Run)"],
    ["19", "19_Bulk_Defects_Batch.png", "Exp 3 (Optimization)", "SCAPS batch setup varying Sb2Se3 defect density (1e12-1e17 cm^-3)", "2026-11-24", "MISSING (Awaiting Run)"],
    ["20", "20_Bulk_Defects_Results.png", "Exp 3 (Optimization)", "Parametric curve showing SRH lifetime collapse and PCE degradation", "2026-11-24", "MISSING (Awaiting Run)"],
    ["21", "21_Interface_Defects_Batch.png", "Exp 4 (Optimization)", "Batch setup varying interface defect density Dit (1e10-1e14 cm^-2)", "2026-11-24", "MISSING (Awaiting Run)"],
    ["22", "22_Interface_Defects_Results.png", "Exp 4 (Optimization)", "Parametric curve of performance vs interface trap density", "2026-11-24", "MISSING (Awaiting Run)"],
    ["23", "23_Temperature_Batch.png", "Exp 5 (Optimization)", "SCAPS temperature sensitivity settings (300 K to 400 K)", "2026-11-24", "MISSING (Awaiting Run)"],
    ["24", "24_Temperature_Results.png", "Exp 5 (Optimization)", "Temperature dependence curves showing linear Voc loss", "2026-11-24", "MISSING (Awaiting Run)"],
    ["25", "25_Final_Device_Setup.png", "Exp 7 (Final)", "Final optimized solar cell definition with coupled parameters", "2026-11-24", "MISSING (Awaiting Run)"],
    ["26", "26_Final_Illuminated_JV.png", "Exp 7 (Final)", "Final optimized illuminated J-V curve with peak efficiency", "2026-11-24", "MISSING (Awaiting Run)"],
    ["27", "27_Final_Energy_Bands.png", "Exp 7 (Final)", "Final optimized energy band diagram showing carrier transport", "2026-11-24", "MISSING (Awaiting Run)"],
    ["28", "28_Final_QE_Curve.png", "Exp 7 (Final)", "Final optimized external quantum efficiency curve", "2026-11-24", "MISSING (Awaiting Run)"],
    ["29", "29_Baseline_vs_Optimized.png", "Exp 7 (Final)", "Side-by-side performance comparison of baseline vs optimized device", "2026-11-24", "MISSING (Awaiting Run)"]
]

base_dir = "Sb2Se3_SCAPS_Project"
for p in [f"{base_dir}/02_Device_Setup/Screenshot_Index.csv", f"{base_dir}/12_CLAUDE_HANDOFF/Screenshot_Index.csv"]:
    with open(p, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerows(index_rows)

print("Screenshot_Index.csv written to both Device_Setup and CLAUDE_HANDOFF!")
