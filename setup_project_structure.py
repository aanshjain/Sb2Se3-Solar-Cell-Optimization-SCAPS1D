# -*- coding: utf-8 -*-
"""
Setup Sb2Se3_SCAPS_Project Directory Structure and Initial Files
"""

import os
import csv
import json

BASE_DIR = "Sb2Se3_SCAPS_Project"

folders = [
    "00_Project_Information",
    "01_Research/Research_Papers",
    "02_Device_Setup/Layer_Properties",
    "02_Device_Setup/Contact_Parameters",
    "02_Device_Setup/Interface_Parameters",
    "02_Device_Setup/Screenshots",
    "03_Baseline_Results/Dark_JV",
    "03_Baseline_Results/Illuminated_JV",
    "03_Baseline_Results/Energy_Bands",
    "03_Baseline_Results/Quantum_Efficiency",
    "03_Baseline_Results/Numerical_Data",
    "03_Baseline_Results/Screenshots",
    "04_Cu2O_Thickness_Optimization/Input_Files",
    "04_Cu2O_Thickness_Optimization/Results",
    "04_Cu2O_Thickness_Optimization/Screenshots",
    "05_Sb2Se3_Thickness_Optimization/Input_Files",
    "05_Sb2Se3_Thickness_Optimization/Results",
    "05_Sb2Se3_Thickness_Optimization/Screenshots",
    "06_Bulk_Defect_Optimization/Input_Files",
    "06_Bulk_Defect_Optimization/Results",
    "06_Bulk_Defect_Optimization/Screenshots",
    "07_Interface_Defect_Optimization/Input_Files",
    "07_Interface_Defect_Optimization/Results",
    "07_Interface_Defect_Optimization/Screenshots",
    "08_Temperature_Analysis/Input_Files",
    "08_Temperature_Analysis/Results",
    "08_Temperature_Analysis/Screenshots",
    "09_Final_Optimized_Device/Final_Results",
    "09_Final_Optimized_Device/Screenshots",
    "10_Comparison_And_Analysis/Graphs",
    "11_Logs",
    "12_CLAUDE_HANDOFF/Screenshots"
]

for folder in folders:
    os.makedirs(os.path.join(BASE_DIR, folder), exist_ok=True)

print("All folders created successfully!")
