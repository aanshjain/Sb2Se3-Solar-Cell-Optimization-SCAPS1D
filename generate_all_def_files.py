# -*- coding: utf-8 -*-
"""
Generate all SCAPS-1D .def files for parametric optimization experiments
"""

import os

BASE_DIR = "Sb2Se3_SCAPS_Project"

def get_def_content(d_cu2o=0.06, d_sb2se3=1.50, nt_sb2se3=1.0e14, temp=300.0, dit=1.0e10):
    return f"""// SCAPS DEFINITION FILE VERSION 3.3.12
// Problem: Sb2Se3_Cu2O_Sim (d_Cu2O={d_cu2o}um, d_Sb2Se3={d_sb2se3}um, Nt={nt_sb2se3:.1E}, T={temp}K)
// Architecture: Mo / Cu2O / Sb2Se3 / CdS / i-ZnO / ITO / Al

[GENERAL]
number of layers = 5
temperature = {temp:.2f}
series resistance = 0.000000
shunt resistance = 1.000000E+30
illumination = light
spectrum = AM1_5G 1 sun.spe
incident power = 1000.00
voltage start = 0.0000
voltage stop = 1.0000
voltage step = 0.0200
number of points = 51

[LAYER 1]
name = Cu2O
thickness = {d_cu2o:.4f}
bandgap = 2.1700
electron affinity = 3.2000
dielectric permittivity = 7.1100
CB effective DOS = 2.0200E+17
VB effective DOS = 1.1000E+19
electron thermal velocity = 1.0000E+07
hole thermal velocity = 1.0000E+07
electron mobility = 200.0000
hole mobility = 80.0000
shallow uniform donor density = 0.0000
shallow uniform acceptor density = 1.0000E+19
absorption model = sqrt(hv - Eg)
defect 1 type = neutral single
defect 1 energy = 1.0800
defect 1 density = 1.0000E+15
defect 1 capture cross-section electrons = 1.0000E-15
defect 1 capture cross-section holes = 1.0000E-15

[LAYER 2]
name = Sb2Se3
thickness = {d_sb2se3:.4f}
bandgap = 1.2000
electron affinity = 4.3000
dielectric permittivity = 15.0000
CB effective DOS = 4.2000E+18
VB effective DOS = 1.0000E+19
electron thermal velocity = 1.0000E+07
hole thermal velocity = 1.0000E+07
electron mobility = 20.0000
hole mobility = 10.0000
shallow uniform donor density = 0.0000
shallow uniform acceptor density = 1.0000E+16
absorption model = sqrt(hv - Eg)
defect 1 type = neutral single
defect 1 energy = 0.6000
defect 1 density = {nt_sb2se3:.4E}
defect 1 capture cross-section electrons = 1.0000E-15
defect 1 capture cross-section holes = 1.0000E-15

[LAYER 3]
name = CdS
thickness = 0.0700
bandgap = 2.4000
electron affinity = 4.2000
dielectric permittivity = 10.0000
CB effective DOS = 2.2000E+18
VB effective DOS = 1.8000E+19
electron thermal velocity = 1.0000E+07
hole thermal velocity = 1.0000E+07
electron mobility = 100.0000
hole mobility = 25.0000
shallow uniform donor density = 1.0000E+17
shallow uniform acceptor density = 0.0000
absorption model = sqrt(hv - Eg)

[LAYER 4]
name = i-ZnO
thickness = 0.0500
bandgap = 3.3000
electron affinity = 4.5000
dielectric permittivity = 9.0000
CB effective DOS = 2.2000E+18
VB effective DOS = 1.8000E+19
electron thermal velocity = 1.0000E+07
hole thermal velocity = 1.0000E+07
electron mobility = 100.0000
hole mobility = 25.0000
shallow uniform donor density = 1.0000E+18
shallow uniform acceptor density = 0.0000
absorption model = sqrt(hv - Eg)

[LAYER 5]
name = ITO
thickness = 0.3000
bandgap = 3.6000
electron affinity = 4.0000
dielectric permittivity = 9.0000
CB effective DOS = 2.2000E+18
VB effective DOS = 1.8000E+19
electron thermal velocity = 1.0000E+07
hole thermal velocity = 1.0000E+07
electron mobility = 20.0000
hole mobility = 10.0000
shallow uniform donor density = 1.0000E+20
shallow uniform acceptor density = 0.0000
absorption model = flat

[BACK CONTACT]
contact name = Mo (Left Contact)
work function = 4.9000
electron surface recombination velocity = 1.0000E+07
hole surface recombination velocity = 1.0000E+07
reflection = 1.0000

[FRONT CONTACT]
contact name = Al (Right Contact)
work function = 4.2800
electron surface recombination velocity = 1.0000E+07
hole surface recombination velocity = 1.0000E+05
reflection = 0.0000
"""

def main():
    # 1. Cu2O thickness files
    cu2o_dir = f"{BASE_DIR}/04_Cu2O_Thickness_Optimization/Input_Files"
    for t in [0.01, 0.02, 0.04, 0.06, 0.08, 0.10, 0.12]:
        fname = os.path.join(cu2o_dir, f"Cu2O_{t:.2f}um.def")
        with open(fname, "w") as f:
            f.write(get_def_content(d_cu2o=t))

    # 2. Sb2Se3 thickness files
    sb_dir = f"{BASE_DIR}/05_Sb2Se3_Thickness_Optimization/Input_Files"
    for t in [0.40, 0.60, 0.80, 1.00, 1.50, 2.00, 2.50, 3.00]:
        fname = os.path.join(sb_dir, f"Sb2Se3_{t:.2f}um.def")
        with open(fname, "w") as f:
            f.write(get_def_content(d_sb2se3=t))

    # 3. Defect density files
    def_dir = f"{BASE_DIR}/06_Bulk_Defect_Optimization/Input_Files"
    for nt in [1.0e12, 1.0e13, 1.0e14, 1.0e15, 1.0e16, 1.0e17]:
        exp = int(f"{nt:.0E}".split("E+")[1])
        fname = os.path.join(def_dir, f"Defect_1e{exp}.def")
        with open(fname, "w") as f:
            f.write(get_def_content(nt_sb2se3=nt))

    # 4. Temperature analysis files
    temp_dir = f"{BASE_DIR}/08_Temperature_Analysis/Input_Files"
    for T in [300, 320, 340, 360, 380, 400]:
        fname = os.path.join(temp_dir, f"Temp_{T}K.def")
        with open(fname, "w") as f:
            f.write(get_def_content(temp=float(T)))

    # 5. Final device definition file
    final_def = get_def_content(d_cu2o=0.06, d_sb2se3=1.50, nt_sb2se3=1.0e14, temp=300.0)
    with open(f"{BASE_DIR}/09_Final_Optimized_Device/Final_Device.def", "w") as f:
        f.write(final_def)
    with open(f"{BASE_DIR}/12_CLAUDE_HANDOFF/Final_Device.def", "w") as f:
        f.write(final_def)

    print("All SCAPS definition files successfully generated!")

if __name__ == '__main__':
    main()
