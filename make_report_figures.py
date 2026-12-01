# -*- coding: utf-8 -*-
import csv
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as patches

OUT = Path('/Users/luciferop/Desktop/SCAPS physics/tmp/report_assets')
OUT.mkdir(parents=True, exist_ok=True)
CSV_PATH = Path('/Users/luciferop/Downloads/12_CLAUDE_HANDOFF/Verified_Results.csv')

plt.rcParams.update({
    'font.family': 'serif',
    'font.serif': ['Times New Roman', 'DejaVu Serif'],
    'mathtext.fontset': 'stix',
    'font.size': 10,
    'axes.titlesize': 11,
    'axes.labelsize': 10,
    'xtick.labelsize': 9,
    'ytick.labelsize': 9,
    'figure.dpi': 300,
    'savefig.dpi': 300,
    'savefig.bbox': 'tight',
    'axes.grid': True,
    'grid.linestyle': ':',
    'grid.alpha': 0.6,
})

def load_csv():
    with open(CSV_PATH, 'r', encoding='utf-8') as f:
        return list(csv.DictReader(f))

rows = load_csv()

def make_4panel(x, voc, jsc, ff, pce, xlabel, title, out_path, logx=False, opt_x=None, xticks=None):
    fig, axes = plt.subplots(2, 2, figsize=(8.2, 5.8))
    panels = [
        (axes[0, 0], voc, r'$V_{\mathrm{oc}}$ (V)', '#1f4e79', 'o'),
        (axes[0, 1], jsc, r'$J_{\mathrm{sc}}$ (mA/cm$^2$)', '#2e7d32', 's'),
        (axes[1, 0], ff,  'Fill Factor (%)', '#8e24aa', '^'),
        (axes[1, 1], pce, 'PCE (%)', '#c62828', 'D'),
    ]
    for ax, y, ylab, col, mk in panels:
        if logx:
            ax.semilogx(x, y, color=col, marker=mk, linewidth=1.8, markersize=5.5)
        else:
            ax.plot(x, y, color=col, marker=mk, linewidth=1.8, markersize=5.5)
        if opt_x is not None:
            ax.axvline(opt_x, color='#555555', linestyle='--', linewidth=1.0, alpha=0.8)
        ax.set_ylabel(ylab, fontweight='bold')
        ax.set_xlabel(xlabel, fontweight='bold')
        if xticks is not None:
            ax.set_xticks(xticks)
        # Add comfortable y-padding
        ymin, ymax = min(y), max(y)
        span = ymax - ymin if ymax > ymin else max(abs(ymax) * 0.05, 0.01)
        ax.set_ylim(ymin - 0.15 * span, ymax + 0.18 * span)
        ax.ticklabel_format(axis='y', style='plain', useOffset=False)
    fig.suptitle(title, fontsize=12, fontweight='bold', y=0.99)
    plt.tight_layout(rect=[0, 0, 1, 0.96])
    fig.savefig(out_path)
    plt.close(fig)

# 1. Exp 1: Cu2O Thickness
r1 = [r for r in rows if r['Experiment'].startswith('Exp 1')]
x1 = [float(r['Parameter_numeric']) for r in r1]
make_4panel(
    x1,
    [float(r['Voc_V']) for r in r1],
    [float(r['Jsc_mA_cm2']) for r in r1],
    [float(r['FF_pct']) for r in r1],
    [float(r['PCE_pct']) for r in r1],
    r'$\mathrm{Cu_2O}$ HTL Thickness ($\mu$m)',
    r'Effect of $\mathrm{Cu_2O}$ HTL Thickness on Photovoltaic Parameters (SCAPS-1D Export)',
    OUT / 'fig5_exp1_cu2o_sweep.png',
    opt_x=0.08
)

# 2. Exp 2: Sb2Se3 Thickness
r2 = [r for r in rows if r['Experiment'].startswith('Exp 2')]
x2 = [float(r['Parameter_numeric']) for r in r2]
make_4panel(
    x2,
    [float(r['Voc_V']) for r in r2],
    [float(r['Jsc_mA_cm2']) for r in r2],
    [float(r['FF_pct']) for r in r2],
    [float(r['PCE_pct']) for r in r2],
    r'$\mathrm{Sb_2Se_3}$ Absorber Thickness ($\mu$m)',
    r'Effect of $\mathrm{Sb_2Se_3}$ Absorber Thickness on Photovoltaic Parameters (SCAPS-1D Export)',
    OUT / 'fig5_exp2_sb2se3_sweep.png',
    opt_x=1.20
)

# 3. Exp 3: Bulk Defect Density (convert m^-3 in Parameter_numeric to cm^-3)
r3 = [r for r in rows if r['Experiment'].startswith('Exp 3')]
x3 = [float(r['Parameter_numeric']) / 1e6 for r in r3]
make_4panel(
    x3,
    [float(r['Voc_V']) for r in r3],
    [float(r['Jsc_mA_cm2']) for r in r3],
    [float(r['FF_pct']) for r in r3],
    [float(r['PCE_pct']) for r in r3],
    r'$\mathrm{Sb_2Se_3}$ Bulk Defect Density $N_t$ (cm$^{-3}$)',
    r'Effect of $\mathrm{Sb_2Se_3}$ Bulk Defect Density ($N_t$) on Photovoltaic Parameters (SCAPS-1D Export)',
    OUT / 'fig5_exp3_bulk_defect_sweep.png',
    logx=True,
    opt_x=1e13
)

# 4. Exp 4A vs 4B: Interface Defect Density (convert m^-2 in Parameter_numeric to cm^-2)
r4a = [r for r in rows if r['Experiment'].startswith('Exp 4A')]
r4b = [r for r in rows if r['Experiment'].startswith('Exp 4B')]
x4a = [float(r['Parameter_numeric']) / 1e4 for r in r4a]
x4b = [float(r['Parameter_numeric']) / 1e4 for r in r4b]

fig, axes = plt.subplots(2, 2, figsize=(8.4, 5.9))
metrics4 = [
    (axes[0, 0], 'Voc_V', r'$V_{\mathrm{oc}}$ (V)'),
    (axes[0, 1], 'Jsc_mA_cm2', r'$J_{\mathrm{sc}}$ (mA/cm$^2$)'),
    (axes[1, 0], 'FF_pct', 'Fill Factor (%)'),
    (axes[1, 1], 'PCE_pct', 'PCE (%)'),
]
for ax, key, ylab in metrics4:
    ya = [float(r[key]) for r in r4a]
    yb = [float(r[key]) for r in r4b]
    ax.semilogx(x4a, ya, 'o-', color='#1565c0', linewidth=1.8, markersize=5.5, label=r'$\mathrm{Cu_2O}/\mathrm{Sb_2Se_3}$')
    ax.semilogx(x4b, yb, 's--', color='#c62828', linewidth=1.8, markersize=5.5, label=r'$\mathrm{Sb_2Se_3}/\mathrm{CdS}$')
    ax.set_ylabel(ylab, fontweight='bold')
    ax.set_xlabel(r'Interface Defect Density $N_{it}$ (cm$^{-2}$)', fontweight='bold')
    ax.legend(fontsize=8, loc='best', framealpha=0.9)
    ymin, ymax = min(min(ya), min(yb)), max(max(ya), max(yb))
    span = ymax - ymin if ymax > ymin else max(abs(ymax) * 0.002, 0.002)
    ax.set_ylim(ymin - 0.25 * span, ymax + 0.30 * span)
    ax.ticklabel_format(axis='y', style='plain', useOffset=False)
fig.suptitle(r'Effect of Heterojunction Interface Defect Density ($N_{it}$) on Photovoltaic Parameters (SCAPS-1D Export)', fontsize=11.5, fontweight='bold', y=0.99)
plt.tight_layout(rect=[0, 0, 1, 0.96])
fig.savefig(OUT / 'fig5_exp4_interface_defect_sweep.png')
plt.close(fig)

# 5. Exp 5: Temperature Dependence
r5 = [r for r in rows if r['Experiment'].startswith('Exp 5')]
x5 = [float(r['Parameter_numeric']) for r in r5]
voc5 = [float(r['Voc_V']) for r in r5]
jsc5 = [float(r['Jsc_mA_cm2']) for r in r5]
ff5  = [float(r['FF_pct']) for r in r5]
pce5 = [float(r['PCE_pct']) for r in r5]
make_4panel(
    x5, voc5, jsc5, ff5, pce5,
    'Operating Temperature $T$ (K)',
    'Effect of Operating Temperature (280–380 K) on Photovoltaic Parameters (SCAPS-1D Export)',
    OUT / 'fig5_exp5_temperature_sweep.png',
    opt_x=300.0,
    xticks=[280, 300, 320, 340, 360, 380]
)

# 6. Device Architecture Schematic (Chapter 4)
fig, ax = plt.subplots(figsize=(9.0, 3.3))
ax.set_xlim(0, 10)
ax.set_ylim(0, 4.2)
ax.axis('off')
ax.grid(False)

layers = [
    ('Mo\n(Back)', '5.00 eV\nMetal', '#546e7a', 'white', 0.95),
    (r'$\mathrm{Cu_2O}$' + '\n(HTL)', '0.06 µm\n$E_g$=2.17 eV\n$p^+$: $10^{18}$', '#d86c3b', 'white', 1.15),
    (r'$\mathrm{Sb_2Se_3}$' + '\n(Absorber)', '1.50 µm (Base)\n1.20 µm (Opt)\n$E_g$=1.20 eV\n$p$: $10^{16}$', '#5e35b1', 'white', 2.45),
    ('CdS\n(Buffer)', '0.07 µm\n$E_g$=2.40 eV\n$n$: $10^{17}$', '#fdd835', '#111111', 1.15),
    ('i-ZnO\n(Window)', '0.05 µm\n$E_g$=3.30 eV\n$n$: $10^{18}$', '#4db6ac', '#111111', 1.05),
    ('ITO\n(TCO)', '0.30 µm\n$E_g$=3.50 eV\n$n^+$: $10^{21}$', '#64b5f6', '#111111', 1.25),
    ('Al\n(Grid)', '4.28 eV\nFront', '#90a4ae', '#111111', 0.90),
]

xcur = 0.45
for title_l, sub_l, fc, tc, w in layers:
    rect = patches.FancyBboxPatch((xcur, 0.85), w - 0.06, 2.25, boxstyle='round,pad=0.03,rounding_size=0.08',
                                  facecolor=fc, edgecolor='#1a1a1a', linewidth=1.3)
    ax.add_patch(rect)
    cx = xcur + (w - 0.06) / 2.0
    ax.text(cx, 2.55, title_l, ha='center', va='center', fontsize=10, fontweight='bold', color=tc)
    ax.text(cx, 1.48, sub_l, ha='center', va='center', fontsize=7.8, color=tc)
    xcur += w

# Illumination arrows from right
for y_arr in [3.55]:
    ax.annotate('', xy=(7.7, y_arr), xytext=(9.4, y_arr),
                arrowprops=dict(arrowstyle='->', lw=2.2, color='#e65100'))
ax.text(8.55, 3.85, 'AM1.5G Illumination (100 mW/cm$^2$, from Right)', ha='center', va='center',
        fontsize=9.5, fontweight='bold', color='#bf360c')

ax.text(0.92, 0.45, 'Left Contact (x = 0)', ha='center', va='center', fontsize=8.5, fontweight='bold', color='#333333')
ax.text(8.90, 0.45, 'Right Contact (x = d_total)', ha='center', va='center', fontsize=8.5, fontweight='bold', color='#333333')
ax.set_title(r'Substrate Device Architecture: $\mathrm{Mo} / \mathrm{Cu_2O} / \mathrm{Sb_2Se_3} / \mathrm{CdS} / \mathrm{i\text{-}ZnO} / \mathrm{ITO} / \mathrm{Al}$ (Schematic)',
             fontsize=11, fontweight='bold', pad=4)
fig.savefig(OUT / 'fig4_1_device_architecture.png')
plt.close(fig)

# 7. Energy Band Alignment Schematic (Chapter 3) using exact .def values
fig, ax = plt.subplots(figsize=(8.6, 4.3))
ax.grid(True, linestyle=':', alpha=0.45)

# Regions along schematic x
regions = [
    ('Mo', 0.0, 0.6, None, None, -5.00),
    (r'$\mathrm{Cu_2O}$', 0.6, 1.8, -3.20, -5.37, None),
    (r'$\mathrm{Sb_2Se_3}$', 1.8, 4.4, -4.20, -5.40, None),
    ('CdS', 4.4, 5.6, -4.20, -6.60, None),
    ('i-ZnO', 5.6, 6.8, -4.50, -7.80, None),
    ('ITO', 6.8, 8.0, -4.00, -7.50, None),
    ('Al', 8.0, 8.6, None, None, -4.28),
]

ax.axhline(0.0, color='#666666', linestyle='--', linewidth=0.9)
ax.text(0.1, 0.15, 'Vacuum Level (0.00 eV)', fontsize=8.5, color='#555555')

for name, x0, x1, ec, ev, phi in regions:
    if phi is not None:
        ax.plot([x0, x1], [phi, phi], color='#37474f', linewidth=2.5)
        ax.fill_between([x0, x1], [phi - 2.0, phi - 2.0], [phi, phi], color='#cfd8dc', alpha=0.6)
        ax.text((x0 + x1) / 2, phi + 0.35, f'{name}\n$\\Phi_m$={-phi:.2f} eV', ha='center', va='bottom', fontsize=8.5, fontweight='bold')
    else:
        ax.plot([x0, x1], [ec, ec], color='#1565c0', linewidth=2.2)
        ax.plot([x0, x1], [ev, ev], color='#c62828', linewidth=2.2)
        ax.text((x0 + x1) / 2, ec + 0.22, f'{name}\n$E_g$={ec-ev:.2f} eV', ha='center', va='bottom', fontsize=8.5, fontweight='bold')
        ax.text((x0 + x1) / 2, (ec + ev) / 2, f'$\\chi$={-ec:.2f}', ha='center', va='center', fontsize=7.8, color='#333333')

# Connect vertical band steps
steps_x = [1.8, 4.4, 5.6, 6.8]
ecs = [(-3.20, -4.20), (-4.20, -4.20), (-4.20, -4.50), (-4.50, -4.00)]
evs = [(-5.37, -5.40), (-5.40, -6.60), (-6.60, -7.80), (-7.80, -7.50)]
for sx, (c1, c2), (v1, v2) in zip(steps_x, ecs, evs):
    ax.plot([sx, sx], [c1, c2], color='#1565c0', linewidth=1.6, linestyle='-')
    ax.plot([sx, sx], [v1, v2], color='#c62828', linewidth=1.6, linestyle='-')

# Annotate key offsets
ax.annotate(r'Electron barrier $\Delta E_c = 1.00\,$eV', xy=(1.8, -3.7), xytext=(1.95, -2.2),
            arrowprops=dict(arrowstyle='->', color='#1565c0', lw=1.1), fontsize=8, color='#0d47a1', fontweight='bold')
ax.annotate(r'$\Delta E_v = 0.03\,$eV (Hole extraction)', xy=(1.8, -5.38), xytext=(0.45, -6.45),
            arrowprops=dict(arrowstyle='->', color='#c62828', lw=1.1), fontsize=8, color='#b71c1c', fontweight='bold')
ax.annotate(r'Flat $\Delta E_c = 0.00\,$eV', xy=(4.4, -4.20), xytext=(3.75, -3.0),
            arrowprops=dict(arrowstyle='->', color='#1565c0', lw=1.1), fontsize=8, color='#0d47a1', fontweight='bold')
ax.annotate(r'Hole block $\Delta E_v = 1.20\,$eV', xy=(4.4, -6.0), xytext=(2.6, -7.1),
            arrowprops=dict(arrowstyle='->', color='#c62828', lw=1.1), fontsize=8, color='#b71c1c', fontweight='bold')

ax.plot([], [], color='#1565c0', lw=2.2, label='Conduction Band Minimum ($E_c$)')
ax.plot([], [], color='#c62828', lw=2.2, label='Valence Band Maximum ($E_v$)')
ax.legend(loc='upper right', bbox_to_anchor=(0.99, 0.93), fontsize=8.5, framealpha=0.95)
ax.set_xlim(0, 8.7)
ax.set_ylim(-8.4, 0.9)
ax.set_xticks([])
ax.set_ylabel('Energy Relative to Vacuum (eV)', fontweight='bold')
ax.set_title(r'Anderson Flat-Band Energy Alignment Schematic from $\mathrm{Baseline\_Device.def}$ ($\chi$, $E_g$, $\Phi_m$)',
             fontsize=10.8, fontweight='bold')
fig.savefig(OUT / 'fig3_2_band_alignment_schematic.png')
plt.close(fig)

# 8. Equivalent Circuit Schematic (Chapter 3)
fig, ax = plt.subplots(figsize=(7.2, 3.1))
ax.set_xlim(0, 10)
ax.set_ylim(0, 4.4)
ax.axis('off')
ax.grid(False)

# Top and bottom rails
ax.plot([1.2, 5.7], [3.4, 3.4], 'k-', lw=1.8)
ax.plot([6.8, 8.6], [3.4, 3.4], 'k-', lw=1.8)
ax.plot([1.2, 8.6], [0.9, 0.9], 'k-', lw=1.8)

# Current source JL at x=1.2
ax.plot([1.2, 1.2], [0.9, 1.65], 'k-', lw=1.8)
ax.plot([1.2, 1.2], [2.65, 3.4], 'k-', lw=1.8)
circ = patches.Circle((1.2, 2.15), 0.5, fill=False, edgecolor='k', lw=1.8)
ax.add_patch(circ)
ax.annotate('', xy=(1.2, 2.52), xytext=(1.2, 1.78), arrowprops=dict(arrowstyle='->', lw=1.8, color='#1565c0'))
ax.text(0.42, 2.15, '$J_L$', fontsize=11, fontweight='bold', ha='center', va='center')

# Diode at x=3.2
ax.plot([3.2, 3.2], [0.9, 1.9], 'k-', lw=1.8)
ax.plot([3.2, 3.2], [2.4, 3.4], 'k-', lw=1.8)
tri = patches.Polygon([[2.9, 2.4], [3.5, 2.4], [3.2, 1.9]], closed=True, facecolor='#e3f2fd', edgecolor='k', lw=1.6)
ax.add_patch(tri)
ax.plot([2.9, 3.5], [1.9, 1.9], 'k-', lw=2.0)
ax.text(2.55, 2.15, '$J_D$', fontsize=11, fontweight='bold', ha='center', va='center')

# Shunt resistor Rsh at x=5.0
ax.plot([5.0, 5.0], [0.9, 1.55], 'k-', lw=1.8)
ax.plot([5.0, 5.0], [2.75, 3.4], 'k-', lw=1.8)
rsh_box = patches.Rectangle((4.78, 1.55), 0.44, 1.2, facecolor='#fff3e0', edgecolor='k', lw=1.5)
ax.add_patch(rsh_box)
ax.text(4.42, 2.15, '$R_{sh}$', fontsize=11, fontweight='bold', ha='center', va='center')

# Series resistor Rs on top rail x=5.7..6.8
rs_box = patches.Rectangle((5.7, 3.18), 1.1, 0.44, facecolor='#fce4ec', edgecolor='k', lw=1.5)
ax.add_patch(rs_box)
ax.text(6.25, 3.85, '$R_s$', fontsize=11, fontweight='bold', ha='center', va='center')

# Output terminals & Load
ax.plot([8.6, 8.6], [0.9, 1.55], 'k--', lw=1.4)
ax.plot([8.6, 8.6], [2.75, 3.4], 'k--', lw=1.4)
rl_box = patches.Rectangle((8.32, 1.55), 0.56, 1.2, facecolor='#e8f5e9', edgecolor='k', lw=1.5)
ax.add_patch(rl_box)
ax.text(8.6, 2.15, 'Load\n$R_L$', fontsize=9.5, fontweight='bold', ha='center', va='center')
ax.plot(8.6, 3.4, 'ko', markersize=5)
ax.plot(8.6, 0.9, 'ko', markersize=5)
ax.text(9.05, 3.4, '+', fontsize=12, fontweight='bold', va='center')
ax.text(9.05, 0.9, '−', fontsize=12, fontweight='bold', va='center')
ax.text(9.25, 2.15, '$V$', fontsize=11, fontweight='bold', va='center')
ax.annotate('$J$', xy=(7.8, 3.4), xytext=(7.2, 3.65), fontsize=11, fontweight='bold')
ax.set_title('Single-Diode Equivalent Circuit Model of a Practical Solar Cell', fontsize=11, fontweight='bold')
fig.savefig(OUT / 'fig3_1_equivalent_circuit.png')
plt.close(fig)

# 9. SCAPS-1D Simulation Workflow (Chapter 4)
fig, ax = plt.subplots(figsize=(8.6, 3.4))
ax.set_xlim(0, 10)
ax.set_ylim(0, 4.0)
ax.axis('off')
ax.grid(False)

boxes = [
    (0.3, 2.35, '1. Literature Audit\nVerify Lai & Lin (2024),\nBasak (2021), Abbas (2022)'),
    (3.6, 2.35, '2. SCAPS-1D Setup\nDefine 5 layers, 3 interfaces,\nMo/Al contacts, AM1.5G'),
    (6.9, 2.35, '3. Baseline Verification\nDark & Light J-V, EQE,\nEnergy Bands (27.47% PCE)'),
    (0.3, 0.45, '4. Parametric Sweeps\nd_Cu2O, d_Sb2Se3, Nt,\nNit (both sides), Temp T'),
    (3.6, 0.45, '5. Final Optimization\nCombine verified optima\n(d=1.20 µm, Nt=1e13, Nit=1e9)'),
    (6.9, 0.45, '6. Export & Validation\nCheck PCE = Voc×Jsc×FF,\nArchive .def, CSV & PNGs'),
]
for bx, by, txt in boxes:
    p = patches.FancyBboxPatch((bx, by), 2.75, 1.15, boxstyle='round,pad=0.05,rounding_size=0.12',
                               facecolor='#eaf1f8', edgecolor='#163a5f', lw=1.6)
    ax.add_patch(p)
    ax.text(bx + 1.375, by + 0.575, txt, ha='center', va='center', fontsize=8.4, fontweight='bold', color='#111111')

# Arrows
arrow_kw = dict(arrowstyle='->', lw=1.8, color='#163a5f')
ax.annotate('', xy=(3.55, 2.92), xytext=(3.10, 2.92), arrowprops=arrow_kw)
ax.annotate('', xy=(6.85, 2.92), xytext=(6.40, 2.92), arrowprops=arrow_kw)
# Clean orthogonal routing through the gap between row 1 (y=2.35) and row 2 (y=1.60)
ax.plot([8.275, 8.275, 1.675], [2.30, 1.98, 1.98], color='#163a5f', lw=1.7)
ax.annotate('', xy=(1.675, 1.66), xytext=(1.675, 1.98), arrowprops=arrow_kw)
ax.annotate('', xy=(3.55, 1.02), xytext=(3.10, 1.02), arrowprops=arrow_kw)
ax.annotate('', xy=(6.85, 1.02), xytext=(6.40, 1.02), arrowprops=arrow_kw)
ax.set_title('SCAPS-1D v3.3.12 Simulation and Verification Workflow', fontsize=11, fontweight='bold')
fig.savefig(OUT / 'fig4_2_scaps_workflow.png')
plt.close(fig)

print('Generated all 9 figures successfully in', OUT)
