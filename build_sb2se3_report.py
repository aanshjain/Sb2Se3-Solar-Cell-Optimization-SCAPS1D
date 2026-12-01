from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.section import WD_SECTION
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.enum.style import WD_STYLE_TYPE
from docx.enum.text import WD_BREAK
from PIL import Image, ImageDraw, ImageFont
from pathlib import Path
import math
from copy import deepcopy

OUT = Path('output')
OUT.mkdir(exist_ok=True)
ASSET = Path('tmp/report_assets')
ASSET.mkdir(parents=True, exist_ok=True)
LOGO = Path('/Users/luciferop/Downloads/Juit LOGO.png')

NAVY='163A5F'; PALE='EAF1F8'; GRID='B7C9D6'; GRAY='666666'

def font(size, bold=False):
    for p in ['/System/Library/Fonts/Supplemental/Times New Roman Bold.ttf' if bold else '/System/Library/Fonts/Supplemental/Times New Roman.ttf', '/Library/Fonts/Arial.ttf']:
        if Path(p).exists(): return ImageFont.truetype(p, size)
    return ImageFont.load_default()

def diagram_architecture(path):
    im=Image.new('RGB',(1800,600),'white'); d=ImageDraw.Draw(im)
    layers=[('Mo','5.0 eV\nback contact','#6B7280'),('Cu₂O','0.06 µm\nHTL','#C66B32'),('Sb₂Se₃','1.50 µm\nabsorber','#7E3F98'),('CdS','0.07 µm\nbuffer','#F2C94C'),('i-ZnO','0.05 µm','#76B7B2'),('ITO','0.30 µm\nTCO','#5DADE2'),('Al','4.28 eV\nfront contact','#9CA3AF')]
    x=40; widths=[180,220,400,210,170,210,180]
    for (name,sub,c),w in zip(layers,widths):
        d.rounded_rectangle((x,160,x+w,430),radius=14,fill=c,outline='black',width=2)
        f=font(35,True); f2=font(25)
        d.text((x+w/2,245),name,fill='white' if name in ['Mo','Sb₂Se₃'] else 'black',font=f,anchor='mm')
        d.multiline_text((x+w/2,320),sub,fill='white' if name in ['Mo','Sb₂Se₃'] else 'black',font=f2,anchor='mm',align='center')
        x += w+8
    d.text((900,55),'Illumination →',fill='black',font=font(36,True),anchor='mm')
    d.line((1780,105,1320,105), fill='black', width=5); d.polygon([(1320,105),(1360,85),(1360,125)],fill='black')
    d.text((900,520),'Substrate architecture used as the SCAPS-1D baseline',fill='black',font=font(30),anchor='mm')
    im.save(path)

def diagram_workflow(path):
    im=Image.new('RGB',(1600,820),'white'); d=ImageDraw.Draw(im)
    steps=['Verify literature\nparameters','Define contacts and\nlayer stack','Set defects and\nAM1.5G conditions','Run baseline:\ndark / light J-V','Sweep one parameter\nat a time','Validate and report\nmeasured outputs']
    xy=[(120,110),(600,110),(1080,110),(120,490),(600,490),(1080,490)]
    for i,(t,(x,y)) in enumerate(zip(steps,xy)):
        d.rounded_rectangle((x,y,x+330,y+160),radius=18,fill='#EAF1F8',outline='#'+NAVY,width=4)
        d.multiline_text((x+165,y+80),f'{i+1}. {t}',font=font(28,True),fill='black',anchor='mm',align='center',spacing=6)
    for a,b in [((450,190),(600,190)),((930,190),(1080,190)),((1245,270),(285,490)),((450,570),(600,570)),((930,570),(1080,570))]:
        d.line((*a,*b),fill='#'+NAVY,width=5)
    d.text((800,760),'Keep a complete record of inputs, SCAPS definition files, numerical exports and screenshots.',font=font(26),fill='black',anchor='mm')
    im.save(path)

diagram_architecture(ASSET/'architecture.png'); diagram_workflow(ASSET/'workflow.png')

doc=Document(); sec=doc.sections[0]
sec.page_width=Inches(8.27); sec.page_height=Inches(11.69)
sec.top_margin=Inches(.75); sec.bottom_margin=Inches(.7); sec.left_margin=Inches(.85); sec.right_margin=Inches(.75)

styles=doc.styles
normal=styles['Normal']; normal.font.name='Times New Roman'; normal._element.rPr.rFonts.set(qn('w:eastAsia'),'Times New Roman'); normal.font.size=Pt(12); normal.paragraph_format.line_spacing=1.35; normal.paragraph_format.space_after=Pt(6)
for s,size in [('Title',20),('Heading 1',15),('Heading 2',13),('Heading 3',12)]:
    st=styles[s]; st.font.name='Times New Roman'; st._element.rPr.rFonts.set(qn('w:eastAsia'),'Times New Roman'); st.font.size=Pt(size); st.font.bold=True; st.font.color.rgb=RGBColor(0,0,0); st.paragraph_format.space_before=Pt(12); st.paragraph_format.space_after=Pt(6)
styles['Title'].paragraph_format.space_after=Pt(12)

def shade(cell, color):
    tcPr=cell._tc.get_or_add_tcPr(); shd=OxmlElement('w:shd'); shd.set(qn('w:fill'),color); tcPr.append(shd)
def border(cell):
    tcPr=cell._tc.get_or_add_tcPr(); b=OxmlElement('w:tcBorders')
    for edge in ('top','left','bottom','right','insideH','insideV'):
        e=OxmlElement('w:'+edge); e.set(qn('w:val'),'single'); e.set(qn('w:sz'),'6'); e.set(qn('w:color'),GRID); b.append(e)
    tcPr.append(b)
def set_cell(cell,text,bold=False,center=False,header=False):
    cell.text=''; p=cell.paragraphs[0]; p.alignment=WD_ALIGN_PARAGRAPH.CENTER if center else WD_ALIGN_PARAGRAPH.LEFT
    r=p.add_run(str(text)); r.bold=bold; r.font.name='Times New Roman'; r.font.size=Pt(9.5 if header else 10)
    cell.vertical_alignment=WD_CELL_VERTICAL_ALIGNMENT.CENTER; border(cell)
    if header: shade(cell,NAVY); r.font.color.rgb=RGBColor(255,255,255)
def table(headers, rows, widths=None):
    t=doc.add_table(rows=1, cols=len(headers)); t.alignment=WD_TABLE_ALIGNMENT.CENTER; t.style='Table Grid'
    for c,h in zip(t.rows[0].cells,headers): set_cell(c,h,True,True,True)
    for ri,row in enumerate(rows):
        cells=t.add_row().cells
        for j,(c,v) in enumerate(zip(cells,row)): set_cell(c,v,center=(j>0 and len(str(v))<28))
        if ri%2==1:
            for c in cells: shade(c,'F6F9FC')
    if widths:
        for row in t.rows:
            for cell,w in zip(row.cells,widths): cell.width=Inches(w)
    doc.add_paragraph().paragraph_format.space_after=Pt(2)
    return t
def p(text='', boldlead=None, italic=False, center=False):
    pa=doc.add_paragraph(); pa.alignment=WD_ALIGN_PARAGRAPH.CENTER if center else WD_ALIGN_PARAGRAPH.JUSTIFY
    if boldlead and text.startswith(boldlead):
        r=pa.add_run(boldlead); r.bold=True; pa.add_run(text[len(boldlead):])
    else: pa.add_run(text)
    for r in pa.runs: r.font.name='Times New Roman'; r.font.size=Pt(12); r.italic=italic
    return pa
def h(text,level=1): return doc.add_heading(text,level)
def caption(text, figure=False):
    x=doc.add_paragraph(); x.alignment=WD_ALIGN_PARAGRAPH.CENTER; r=x.add_run(text); r.bold=True; r.italic=True; r.font.name='Times New Roman'; r.font.size=Pt(10); x.paragraph_format.space_after=Pt(8)
def page(): doc.add_page_break()
def field(paragraph, code):
    r=paragraph.add_run(); fldChar1=OxmlElement('w:fldChar'); fldChar1.set(qn('w:fldCharType'),'begin'); instr=OxmlElement('w:instrText'); instr.set(qn('xml:space'),'preserve'); instr.text=code; fldChar2=OxmlElement('w:fldChar'); fldChar2.set(qn('w:fldCharType'),'end'); r._r.append(fldChar1); r._r.append(instr); r._r.append(fldChar2)
def screenshot_slot(number, title, instruction):
    box=doc.add_table(rows=1, cols=1); box.alignment=WD_TABLE_ALIGNMENT.CENTER
    c=box.cell(0,0); shade(c,'F6F9FC'); border(c)
    pa=c.paragraphs[0]; pa.alignment=WD_ALIGN_PARAGRAPH.CENTER; pa.paragraph_format.space_before=Pt(26); pa.paragraph_format.space_after=Pt(26)
    r=pa.add_run('INSERT TEAM GENERATED SCAPS SCREENSHOT HERE\n'); r.bold=True; r.font.name='Times New Roman'; r.font.size=Pt(12); r.font.color.rgb=RGBColor(22,58,95)
    r=pa.add_run(instruction); r.italic=True; r.font.name='Times New Roman'; r.font.size=Pt(10)
    caption(f'Figure {number} {title}')
def all_paragraphs(parent):
    for para in parent.paragraphs: yield para
    for tb in parent.tables:
        for row in tb.rows:
            for cell in row.cells: yield from all_paragraphs(cell)
def fix_unicode_subscripts(document):
    mapping={'₀':'0','₁':'1','₂':'2','₃':'3','₄':'4','₅':'5','₆':'6','₇':'7','₈':'8','₉':'9'}
    containers=[document]
    for section in document.sections: containers.extend([section.header,section.footer])
    for container in containers:
        for para in list(all_paragraphs(container)):
            for run in list(para.runs):
                if not any(ch in mapping for ch in run.text): continue
                chunks=[]; current=''; sub=None
                for ch in run.text:
                    new_sub=ch in mapping; ch=mapping.get(ch,ch)
                    if sub is None or new_sub==sub: current+=ch
                    else: chunks.append((current,sub)); current=ch
                    sub=new_sub
                if current: chunks.append((current,sub))
                run.text=chunks[0][0]; run.font.subscript=chunks[0][1]
                anchor=run._r
                for textval,is_sub in chunks[1:]:
                    nr=OxmlElement('w:r')
                    if run._r.rPr is not None:
                        rp=deepcopy(run._r.rPr)
                        va=rp.find(qn('w:vertAlign'))
                        if is_sub:
                            if va is None: va=OxmlElement('w:vertAlign'); rp.append(va)
                            va.set(qn('w:val'),'subscript')
                        elif va is not None: rp.remove(va)
                        nr.append(rp)
                    t=OxmlElement('w:t'); t.text=textval
                    if textval.startswith(' ') or textval.endswith(' '): t.set(qn('xml:space'),'preserve')
                    nr.append(t)
                    anchor.addnext(nr); anchor=nr

# Header/footer
header=sec.header.paragraphs[0]; header.alignment=WD_ALIGN_PARAGRAPH.CENTER; header.add_run('JUIT | Physics of Functional Materials and Devices').font.name='Times New Roman'; header.runs[0].font.size=Pt(9)
foot=sec.footer.paragraphs[0]; foot.alignment=WD_ALIGN_PARAGRAPH.CENTER; foot.add_run('Page ').font.name='Times New Roman'; field(foot,'PAGE')

# Cover
doc.add_paragraph('\n')
pa=doc.add_paragraph(); pa.alignment=WD_ALIGN_PARAGRAPH.CENTER; pa.add_run().add_picture(str(LOGO),width=Inches(1.55))
p('JAYPEE UNIVERSITY OF INFORMATION TECHNOLOGY',center=True).runs[0].bold=True
p('Waknaghat, Solan, Himachal Pradesh',center=True)
p('Department of Physics and Material Sciences',center=True)
doc.add_paragraph('\n')
q=doc.add_paragraph(); q.alignment=WD_ALIGN_PARAGRAPH.CENTER; q.style='Title'; q.add_run('Numerical Investigation and Performance Optimization of Sb₂Se₃ Based Thin Film Solar Cells Using SCAPS 1D')
p('A Project Report submitted in partial fulfilment of the academic requirements for the course',center=True)
p('Physics of Functional Materials and Devices',center=True).runs[0].bold=True
doc.add_paragraph('\n')
p('Submitted by',center=True).runs[0].bold=True
table(['Student Name','University Roll Number'],[['Aansh Jain','241030210'],['Priyansh Jain','241030407'],['Divyansh Sharma','241030431']],[3.6,2.2])
p('Under the Supervision of',center=True).runs[0].bold=True
p('Dr. Sanjiv Kumar Tiwari',center=True)
p('Academic Year: ____________________',center=True)
page()

h('Certificate',1)
p('This is to certify that the project report entitled “Numerical Investigation and Performance Optimization of Sb₂Se₃ Based Thin Film Solar Cells Using SCAPS 1D” has been prepared by Aansh Jain (241030210), Priyansh Jain (241030407), and Divyansh Sharma (241030431) of the Department of Physics and Material Sciences, Jaypee University of Information Technology, Waknaghat, Solan, in partial fulfilment of the requirements for the course Physics of Functional Materials and Devices. This report is submitted for academic evaluation. The final simulation results, if incorporated, must be verified against the students’ original SCAPS 1D files and outputs.')
p('\nSignature of Supervisor: ______________________________')
p('Dr. Sanjiv Kumar Tiwari\nDate: ____________________')
h('Student Declaration',1)
p('We declare that this report is our academic work. Literature-derived parameter values and published results are identified as such. Any SCAPS 1D simulation values included in the final submitted version will be taken only from our own saved simulation files and numerical exports. AI tools were used only for drafting support, organization, and preliminary technical guidance; the students retain responsibility for verifying every parameter, result, citation, and conclusion.')
p('\nAansh Jain: ____________________    Priyansh Jain: ____________________    Divyansh Sharma: ____________________')
h('Acknowledgement',1)
p('We sincerely thank Dr. Sanjiv Kumar Tiwari for guidance in the course Physics of Functional Materials and Devices. We also acknowledge the Department of Physics and Material Sciences, JUIT, for the academic environment supporting this study. We are grateful to the authors and developers of SCAPS 1D and to the researchers whose peer-reviewed work informed the preliminary device model.')
page()

h('Abstract',1)
p('This report presents a simulation-ready study plan for an antimony selenide (Sb₂Se₃) thin-film solar cell using SCAPS 1D. The proposed substrate architecture is Mo/Cu₂O/Sb₂Se₃/CdS/i-ZnO/ITO/Al, where Cu₂O is used as a hole-transport layer, Sb₂Se₃ is the p-type absorber, CdS is the buffer, and i-ZnO/ITO provide the transparent front-side transport and collection path. The model is grounded in published SCAPS work and uses a documented set of layer, defect, interface, contact, illumination, and resistance parameters. The study is designed to quantify the effects of Cu₂O thickness, absorber thickness, bulk and interface defect densities, and operating temperature on open-circuit voltage, short-circuit current density, fill factor, and power conversion efficiency. At the time of preparing this report, no team-generated SCAPS output files or screenshots were supplied. Therefore, Chapter 5 deliberately contains only a rigorous results-integration template and does not claim numerical device performance. The document is ready for presentation as a project proposal and simulation protocol; final result pages should be populated only after genuine calculations are completed and archived.')
h('Keywords',2); p('Sb₂Se₃; SCAPS 1D; thin-film photovoltaics; Cu₂O; defects; heterojunction; solar cells.')
h('Report Status',2); p('This is a complete, presentation-ready report draft with literature-verified baseline parameters. It is not a claim that the project team has already completed the proposed parameter sweeps.')
page()

h('Table of Contents',1)
toc=[('Certificate and Student Declaration','2'),('Abstract','3'),('Chapter 1 Introduction','5'),('Chapter 2 Literature Review','8'),('Chapter 3 Theoretical Background','11'),('Chapter 4 Software and Simulation Methodology','15'),('Chapter 5 Results and Discussion Template','22'),('Chapter 6 Conclusion and Future Scope','27'),('References','29'),('Appendix A Complete SCAPS Parameter Sheet','31'),('Appendix B Results Record Sheet','35'),('Appendix C AI Tools Usage Declaration','36')]
table(['Section','Page'],toc,[5.1,.7])
h('List of Figures',1)
table(['Figure','Title'],[['4.1','Proposed Mo/Cu₂O/Sb₂Se₃/CdS/i-ZnO/ITO/Al substrate architecture'],['4.2','SCAPS 1D simulation and evidence workflow'],['5.1','Reserved: team-generated illuminated J-V and P-V characteristics'],['5.2','Reserved: team-generated energy-band diagram'],['5.3','Reserved: parameter-sweep plots']],[.8,5.0])
h('List of Tables',1)
table(['Table','Title'],[['2.1','Selected literature relevant to Sb₂Se₃ SCAPS modeling'],['4.1','Published baseline layer parameters'],['4.2','Published interface-defect parameters'],['4.3','Published contact boundary parameters'],['4.4','Planned experiment matrix'],['5.1','Results record template'],['A.1','Complete SCAPS parameter entry sheet']],[.8,5.0])
h('Abbreviations and Symbols',1)
table(['Term','Meaning'],[['AM1.5G','Air Mass 1.5 Global standard solar spectrum'],['CBM / VBM','Conduction-band minimum / valence-band maximum'],['Eg','Bandgap energy'],['FF','Fill factor'],['HTL','Hole-transport layer'],['Jsc','Short-circuit current density'],['NA / ND','Acceptor / donor density'],['PCE','Power conversion efficiency'],['SCAPS 1D','Solar Cell Capacitance Simulator in one dimension'],['Voc','Open-circuit voltage']],[1.5,4.3])

h('Chapter 1 Introduction',1)
h('1.1 Renewable Energy and Photovoltaics',2)
p('Photovoltaic devices convert incident solar radiation directly into electricity. Their practical value lies in modular operation, silent generation, and the ability to deploy generation close to demand. Thin-film photovoltaics reduce the amount of semiconductor required by using materials with strong optical absorption. The central technical requirement is not merely absorption: generated electrons and holes must be separated, transported, and collected before recombination.')
h('1.2 Sb₂Se₃ as a Thin Film Absorber',2)
p('Sb₂Se₃ is an earth-abundant chalcogenide absorber with a reported optical bandgap near 1.17–1.2 eV and high absorption coefficient. Its one-dimensional ribbon-like crystal structure and benign constituent elements make it a compelling material for low-cost photovoltaics. Device performance remains sensitive to bulk defects, interface recombination, contact selectivity, and band alignment [1], [2].')
h('1.3 Problem Statement',2)
p('A conventional Sb₂Se₃ device can lose voltage and fill factor through non-selective contacts and recombination near the absorber interfaces. Numerical simulation is useful because it allows individual electronic variables to be changed while the rest of the device is held fixed. However, a model is only meaningful when every input is traceable and simulation-derived outputs are clearly separated from literature values.')
h('1.4 Aim and Objectives',2)
table(['No.','Objective'],[['1','Develop a reproducible SCAPS 1D baseline for Mo/Cu₂O/Sb₂Se₃/CdS/i-ZnO/ITO/Al.'],['2','Explain the role of band alignment, bulk defects, interface defects, and operating temperature.'],['3','Quantify the effect of Cu₂O and Sb₂Se₃ thickness using genuine SCAPS outputs.'],['4','Record Voc, Jsc, FF, PCE, J-V curves, and energy-band diagrams for each run.'],['5','Identify an optimized configuration only from the team’s measured simulation results.']],[.6,5.2])
h('1.5 Scope and Boundary',2)
p('The scope is one-dimensional numerical device simulation under AM1.5G illumination. It does not include physical fabrication, material synthesis, or experimental certification. Published efficiency figures are used only as benchmarks; they are not reported as results of this project.')
page()

h('Chapter 2 Literature Review',1)
h('2.1 Progress in Sb₂Se₃ Photovoltaics',2)
p('Sb₂Se₃ has attracted interest because its bandgap and absorption are suitable for single-junction thin-film photovoltaics. Performance losses are commonly associated with interface recombination, unfavorable back-contact band bending, and defects. The literature consequently emphasizes selective carrier contacts and interface engineering [1], [2].')
h('2.2 SCAPS 1D Modeling',2)
p('SCAPS 1D solves coupled electrostatic and carrier-transport equations and has become widely used for thin-film heterojunction analysis. It allows explicit treatment of layer thickness, doping, deep defects, interface states, contacts, resistances, and optical conditions. It is a model, not a substitute for experimental validation; outputs depend directly on the chosen inputs [3].')
h('2.3 Relevance of Cu₂O',2)
p('The 2024 numerical study by Lai and Lin compared substrate and superstrate configurations and multiple HTLs. It reported that Cu₂O had a favorable valence-band offset and that a 0.06 µm Cu₂O layer gave the best result within its study. Their optimized device is useful as a literature benchmark, but it must not be copied as a team result [1].')
h('2.4 Selected Literature',2)
table(['Ref.','Contribution','Use in this report'],[['[1]','SCAPS architecture and parameter tables for ITO, i-ZnO, CdS, Sb₂Se₃, Cu₂O, interfaces, and contacts.','Primary baseline source.'],['[2]','Sb₂Se₃ parameter optimization through SCAPS, including thickness and defect sensitivity.','Trend and method comparison.'],['[3]','Foundational SCAPS modeling reference.','Software and numerical-model context.'],['[4]','Numerical modeling of Sb₂S₃ and Sb₂Se₃ devices.','Supporting comparison.'],['[5]','Fundamental detailed-balance efficiency limit.','Theoretical context.']],[.55,2.9,2.35])
h('2.5 Research Gap and Rationale',2)
p('Published high-efficiency SCAPS results are often obtained under assumptions that may not map directly to a laboratory device. This project addresses reproducibility: it couples a traceable baseline with a one-variable-at-a-time experiment plan, saved evidence, and explicit reporting of uncertainty. This approach makes any final conclusion auditable.')
page()

h('Chapter 3 Theoretical Background',1)
h('3.1 Photovoltaic Effect',2)
p('A photon with energy at least equal to the semiconductor bandgap may generate an electron-hole pair. In a heterojunction device, built-in electric fields and selective contacts direct electrons toward the n-type front region and holes toward the p-type back region. Recombination before collection reduces photocurrent and voltage.')
h('3.2 Governing Equations',2)
p('The electrostatic potential is governed by Poisson’s equation: ∇²ψ = −q/ε (p − n + ND − NA + ρt). Electron and hole continuity relate the spatial change in current density to generation and recombination: (1/q) dJn/dx = G − R and −(1/q) dJp/dx = G − R. SCAPS solves these equations self-consistently across the layer stack [1], [3].')
h('3.3 Recombination and Defects',2)
p('Shockley-Read-Hall recombination occurs through defect levels in the bandgap. A larger defect density or capture cross-section increases the probability that electrons and holes recombine non-radiatively. Bulk defects reduce minority-carrier lifetime; interface defects are particularly consequential because carriers cross these boundaries during collection.')
h('3.4 Band Alignment',2)
p('Electron affinity and bandgap determine the approximate positions of a material’s conduction and valence bands. The conduction-band offset affects electron transfer across a junction, while the valence-band offset affects hole transfer. A suitable Cu₂O/Sb₂Se₃ interface should support hole extraction while creating an electron barrier toward the rear contact.')
h('3.5 Performance Metrics',2)
table(['Metric','Definition','Interpretation'],[['Voc','Voltage at J = 0','Sensitive to recombination and built-in potential.'],['Jsc','Current density at V = 0','Sensitive to absorption and carrier collection.'],['FF','Pmax / (Voc × Jsc)','Describes J-V curve squareness and resistive losses.'],['PCE','(Voc × Jsc × FF) / Pin','Fraction of incident optical power converted to electrical power.']],[1.0,2.1,2.7])
p('For Jsc in mA cm⁻², Voc in V, FF as a fraction, and Pin = 100 mW cm⁻², PCE (%) = Voc × Jsc × FF. The calculation must be checked against the SCAPS-reported PCE for every reported run.')
h('3.6 Equivalent Circuit',2)
p('The single-diode description comprises a light-generated current source, diode, series resistance Rs, and shunt resistance Rsh. Increasing Rs generally reduces FF, whereas a low Rsh can cause leakage and reduce Voc and FF. The reference paper subsequently examines these resistive effects after an initial idealized baseline [1].')
page()

h('Chapter 4 Software and Simulation Methodology',1)
h('4.1 SCAPS 1D and Baseline Architecture',2)
p('SCAPS 1D is used to model the device in one spatial dimension. The substrate ordering is Mo/Cu₂O/Sb₂Se₃/CdS/i-ZnO/ITO/Al, illuminated from the transparent ITO/i-ZnO/CdS side. In SCAPS, Mo and Al should be configured as contacts rather than semiconductor layers unless a specific model requires otherwise. This convention follows the reference architecture [1].')
doc.add_picture(str(ASSET/'architecture.png'),width=Inches(6.6)); caption('Figure 4.1 Proposed device architecture. This is an illustrative schematic, not a SCAPS screenshot.')
h('4.2 Literature Derived Layer Inputs',2)
p('Table 4.1 reproduces the published baseline values for the four front-side/absorber layers and the selected Cu₂O HTL values. “Published baseline” means values to enter as a starting point, not proof of the team’s output. The Cu₂O thickness is set to 0.06 µm for the planned baseline because that was the optimized value reported in [1]; its other properties are from Table 3 of that paper.')
table(['Parameter','ITO','i-ZnO','CdS','Sb₂Se₃','Cu₂O'],[['Thickness (µm)','0.30','0.05','0.07','1.50','0.06'],['Eg (eV)','3.60','3.30','2.40','1.17','2.17'],['Electron affinity χ (eV)','4.10','4.45','4.20','4.30','3.20'],['Relative permittivity','10','9','10','19','7.11'],['NC (cm⁻³)','2.2×10¹⁸','2.2×10¹⁸','2.2×10¹⁸','2.2×10¹⁸','2.02×10¹⁷'],['NV (cm⁻³)','1.8×10¹⁹','1.8×10¹⁹','1.8×10¹⁹','1.8×10¹⁹','1.1×10¹⁹'],['Electron mobility (cm²/Vs)','75','100','100','15','200'],['Hole mobility (cm²/Vs)','50','25','25','42','80'],['ND (cm⁻³)','1×10¹⁹','1×10¹⁸','1×10¹⁷','0','0'],['NA (cm⁻³)','0','1×10¹⁸','1×10²','1×10¹⁶','1×10¹⁹'],['Bulk Nt (cm⁻³)','—','1×10¹⁰','1×10¹⁵','1×10¹²','not stated in Table 3']],[1.45,.7,.7,.8,.9,1.05])
caption('Table 4.1 Published baseline material parameters compiled from Tables 1 and 3 of Lai and Lin [1].')
h('4.3 Bulk and Interface Defects',2)
table(['Location','Defect type','σe (cm²)','σh (cm²)','Nt','Reference'],[['i-ZnO/CdS','Neutral','4×10⁻¹⁸','4×10⁻¹⁸','1×10¹⁰ cm⁻²','[1], Table 2'],['CdS/Sb₂Se₃','Neutral','1×10⁻¹⁹','1×10⁻¹⁹','2.8×10¹⁰ cm⁻²','[1], Table 2'],['Sb₂Se₃/Cu₂O','Neutral','1×10⁻¹⁹','1×10⁻¹⁹','1×10¹² cm⁻²','[1], Table 2'],['Sb₂Se₃ bulk','Neutral; Et=0.6 eV above EV','not separately tabulated','not separately tabulated','1×10¹² cm⁻³','[1], Table 1']],[1.25,1.35,1,1,1.25,1.0])
h('4.4 Contact and Operating Conditions',2)
table(['Setting','Published value / planned setting','Note'],[['Mo back contact work function','5.0 eV','Published contact value [1].'],['Mo Se / Sh','1×10⁵ / 1×10⁷ cm s⁻¹','Electron / hole surface recombination velocity.'],['Al front contact work function','4.28 eV','Published contact value [1].'],['Al Se / Sh','1×10⁷ / 1×10⁵ cm s⁻¹','Electron / hole surface recombination velocity.'],['Temperature','300 K','Standard reference condition.'],['Illumination','AM1.5G, 100 mW cm⁻²','Illuminate through the ITO side.'],['Rs / Rsh baseline','0 Ω cm² / disabled initially','Document any later changes.']],[1.55,2.7,2.0])
h('4.5 Planned Experiment Matrix',2)
table(['Exp.','Variable','Suggested points','Hold constant','Evidence to save'],[['E1','Baseline','Published baseline','All baseline inputs','Device definition, light/dark J-V, P-V, bands.'],['E2','Cu₂O thickness','0.02, 0.04, 0.06, 0.08, 0.10 µm','All others','Numerical table and J-V.'],['E3','Sb₂Se₃ thickness','0.5, 0.8, 1.0, 1.5, 2.0 µm','All others','Numerical table and PCE plot.'],['E4','Sb₂Se₃ bulk Nt','10¹² to 10¹⁶ cm⁻³','All others','Numerical table and PCE plot.'],['E5','Interface Nt','10⁹ to 10¹³ cm⁻² for one interface at a time','All others','Interface-specific table.'],['E6','Temperature','280, 300, 320, 340, 360 K','All others','Numerical table and PCE plot.'],['E7','Optimized combination','Best evidence-supported combination','Record every changed input','Final definition file, J-V, bands, summary.']],[.45,1.2,1.65,1.3,1.3])
doc.add_picture(str(ASSET/'workflow.png'),width=Inches(6.5)); caption('Figure 4.2 Recommended simulation and evidence workflow. This is an illustrative workflow diagram.')
h('4.6 Required SCAPS Evidence Screenshots',2)
p('The following slots must contain screenshots from this project’s own Sb₂Se₃ device file. Before pasting, crop only unused desktop margins; do not crop the SCAPS title bar, parameter values, graph axes, legend, or numerical output. Each caption must state the run file and the value varied. Do not use the supplied CZTS reference screenshots because they display a different architecture and material system.')
table(['Figure slot','What to capture','Where to place it','Caption must include'],[['4.3','SCAPS Action Panel: AM1.5G spectrum, 300 K, I-V sweep, illumination direction','After Section 4.6','SCAPS version, spectrum, temperature, light side.'],['4.4–4.8','Layer-property windows: Cu₂O, Sb₂Se₃, CdS, i-ZnO, ITO','After Section 4.6 or Appendix B','Layer name and saved definition filename.'],['4.9–4.10','Mo back and Al front contact windows','After the layer screenshots','Work function and recombination velocities.'],['4.11–4.13','Interface-defect windows: Cu₂O/Sb₂Se₃, Sb₂Se₃/CdS, CdS/i-ZnO','Appendix B','Interface and Nt.'],['5.1–5.4','Dark J-V, light J-V/P-V, energy bands, each sweep graph','Chapter 5 beside the matching discussion','Run condition and parameter value.']],[.75,2.2,1.45,1.75])
page()

h('Chapter 5 Results and Discussion Template',1)
p('No genuine SCAPS outputs were provided with this request. Accordingly, this chapter is intentionally unpopulated. Replace each blank only with values exported from the corresponding SCAPS run; retain the original files and screenshots in an appendix. Do not substitute values reported in any paper for team-generated results.')
h('5.1 Baseline Device Performance',2)
table(['Metric','Value from team SCAPS run','Unit','Verification'],[['Voc','____________','V','J = 0 crossing'],['Jsc','____________','mA cm⁻²','V = 0 crossing'],['Vmp','____________','V','Maximum-power point'],['Jmp','____________','mA cm⁻²','Maximum-power point'],['FF','____________','%','Vmp×Jmp/(Voc×Jsc)'],['PCE','____________','%','Check against Pin = 100 mW cm⁻²']],[1.2,1.7,1.0,2.0])
caption('Table 5.1 Baseline results record. Populate only after a team-generated SCAPS calculation.')
h('5.2 Dark and Illuminated J-V Characteristics',2)
p('Insert the genuine dark and illuminated J-V plots here. Discuss diode rectification, current sign convention, Voc, Jsc, the maximum-power point, and any rollover or shunting behavior. State the run filename, date, SCAPS version, illumination direction, and the exact parameter file used.')
screenshot_slot('5.1','Team-generated dark and illuminated J-V and P-V characteristics.','Use a baseline screenshot from your saved Sb₂Se₃ definition file; retain axes and the SCAPS numerical output panel.')
h('5.3 Energy-Band Diagram',2)
p('Insert the equilibrium or operating-point band diagram from SCAPS. Identify the Cu₂O/Sb₂Se₃ and Sb₂Se₃/CdS interfaces, and discuss whether the observed offsets support selective transport. Do not draw a simulated-looking band diagram if the SCAPS export is unavailable.')
screenshot_slot('5.2','Team-generated energy-band diagram.','Use the same baseline run as Figure 5.1 and ensure all layer boundaries are visible.')
h('5.4 Parameter-Sweep Record',2)
table(['Experiment','Parameter','Input value','Voc','Jsc','FF','PCE','Run file / screenshot'],[['E2','Cu₂O thickness','________','____','____','____','____','________________'],['E3','Sb₂Se₃ thickness','________','____','____','____','____','________________'],['E4','Bulk Nt','________','____','____','____','____','________________'],['E5','Interface Nt','________','____','____','____','____','________________'],['E6','Temperature','________','____','____','____','____','________________']],[.65,1.15,1.0,.55,.65,.55,.55,1.3])
h('5.5 Discussion Rules',2)
p('Interpret each trend physically. A thickness sweep should connect Jsc changes to optical absorption and collection length. A bulk-defect sweep should connect Voc and FF loss to Shockley-Read-Hall recombination. An interface-defect sweep should distinguish the affected interface and link degradation to interfacial recombination. A temperature sweep should discuss saturation-current and voltage effects. Report uncertainty or non-monotonic behavior rather than forcing the data to match expectations.')
h('5.6 Final Optimized Configuration',2)
p('The optimized configuration shall be the best configuration actually simulated under the stated constraints. Include a full input table, the original SCAPS definition filename, and a comparison to the baseline. A literature value such as the 21.68% optimized PCE reported by Lai and Lin [1] may be cited only in a separate “published comparison” column.')
screenshot_slot('5.3','Team-generated parameter-sweep plot or SCAPS result view.','Add only after the final optimization run; the selected point must be traceable to the numerical-results table.')
page()

h('Chapter 6 Conclusion and Future Scope',1)
h('6.1 Present Conclusion',2)
p('This report establishes a complete and traceable SCAPS 1D framework for investigating a Mo/Cu₂O/Sb₂Se₃/CdS/i-ZnO/ITO/Al thin-film solar cell. It provides literature-derived input values, contact and defect settings, a controlled experiment matrix, and a results-recording structure. The baseline is ready to be entered and tested in SCAPS 1D. No claim is made here about the photovoltaic performance of the project team’s device because team-generated simulation evidence has not yet been supplied.')
h('6.2 Future Scope',2)
table(['Area','Next step'],[['Model validation','Calibrate the baseline against a named experimental device before extensive optimization.'],['Interface engineering','Compare passivation or alternative buffer/HTL scenarios with documented inputs.'],['Resistance modeling','Introduce measured or literature-supported Rs and Rsh after the ideal baseline is validated.'],['Optics','Use measured absorption data where available and test front/back reflection assumptions.'],['Experimental correlation','Compare completed SCAPS predictions with fabricated-device characterization when possible.']],[1.6,4.1])
page()

h('References',1)
refs=[
'[1] C.-K. Lai and Y.-C. Lin, “Numerical Investigation and Device Architecture Optimization of Sb₂Se₃ Thin-Film Solar Cells Using SCAPS-1D,” Materials, vol. 17, no. 24, Art. no. 6203, 2024, doi: 10.3390/ma17246203.',
'[2] S. Abbas et al., “Numerical Simulation of the Performance of Sb₂Se₃ Solar Cell via Optimizing the Optoelectronic Properties Based SCAPS-1D,” Materials, vol. 15, no. 18, Art. no. 6272, 2022, doi: 10.3390/ma15186272.',
'[3] M. Burgelman, P. Nollet, and S. Degrave, “Modelling polycrystalline semiconductor solar cells,” Thin Solid Films, vols. 361–362, pp. 527–532, 2000, doi: 10.1016/S0040-6090(99)00825-1.',
'[4] A. Basak and U. P. Singh, “Numerical modelling and analysis of earth abundant Sb₂S₃ and Sb₂Se₃ based solar cells using SCAPS-1D,” Solar Energy Materials and Solar Cells, vol. 230, Art. no. 111184, 2021, doi: 10.1016/j.solmat.2021.111184.',
'[5] W. Shockley and H. J. Queisser, “Detailed Balance Limit of Efficiency of p-n Junction Solar Cells,” Journal of Applied Physics, vol. 32, no. 3, pp. 510–519, 1961, doi: 10.1063/1.1736034.'
]
for x in refs: p(x)
page()

h('Appendix A Complete SCAPS Parameter Sheet',1)
p('Enter the following values in SCAPS as the literature-derived starting model. Record any changes in the “actual run value” column before calculation.')
rows=[]
data=[('ITO','Thickness','0.30 µm'),('ITO','Eg / χ','3.60 eV / 4.10 eV'),('ITO','ND / NA','1×10¹⁹ / 0 cm⁻³'),('i-ZnO','Thickness','0.05 µm'),('i-ZnO','Eg / χ','3.30 eV / 4.45 eV'),('i-ZnO','ND / NA','1×10¹⁸ / 1×10¹⁸ cm⁻³'),('CdS','Thickness','0.07 µm'),('CdS','Eg / χ','2.40 eV / 4.20 eV'),('CdS','ND / NA','1×10¹⁷ / 1×10² cm⁻³'),('Sb₂Se₃','Thickness','1.50 µm'),('Sb₂Se₃','Eg / χ','1.17 eV / 4.30 eV'),('Sb₂Se₃','ND / NA','0 / 1×10¹⁶ cm⁻³'),('Sb₂Se₃','Bulk defect','Neutral; Et 0.6 eV above EV; Nt 1×10¹² cm⁻³'),('Cu₂O','Thickness','0.06 µm'),('Cu₂O','Eg / χ','2.17 eV / 3.20 eV'),('Cu₂O','ND / NA','0 / 1×10¹⁹ cm⁻³'),('Mo','Work function','5.0 eV'),('Al','Work function','4.28 eV'),('Global','Temperature / spectrum','300 K / AM1.5G, 100 mW cm⁻²')]
for a,b,c in data: rows.append([a,b,c,'________________'])
table(['Component','Parameter','Published starting value','Actual run value'],rows,[1.0,1.4,2.5,1.35])
h('Appendix B Results Record Sheet',1)
p('For every completed run retain: device definition file; SCAPS version; date/time; exact modified parameter; dark and illuminated J-V exports; energy-band plot where relevant; and numerical summary. Name each result file consistently, for example E3_Sb2Se3_1p50um.def and E3_Sb2Se3_1p50um_JV.png.')
h('Appendix C Screenshot Integration Sheet',1)
p('Paste original screenshots below in the stated order. Keep each image at least 12 cm wide and preserve the visible software context. Replace a slot only with a screenshot generated from the matching run; one screenshot may not stand in for several different parameter conditions.')
screenshot_slot('4.3','SCAPS Action Panel for the team baseline.','Show temperature, AM1.5G spectrum, illumination direction, voltage range, and resistance settings.')
screenshot_slot('4.4','SCAPS Cu₂O layer-property panel.','Show the 0.06 µm baseline or state the swept thickness visibly.')
screenshot_slot('4.5','SCAPS Sb₂Se₃ absorber-property panel.','Show thickness, bandgap, electron affinity, doping, and bulk-defect inputs.')
screenshot_slot('4.6','SCAPS CdS buffer-property panel.','Show all material inputs used in the team definition file.')
screenshot_slot('4.7','SCAPS i-ZnO and ITO layer-property panels.','Use two screenshots if both panels cannot be read in one image.')
screenshot_slot('4.8','SCAPS Mo and Al contact panels.','Show work functions and surface-recombination settings.')
h('Appendix D AI Tools Usage Declaration',1)
p('AI-based tools were used for literature organization, technical explanation, drafting, formatting, and language refinement. They were not used to replace actual SCAPS 1D calculations. The students are responsible for validating all sources, parameter values, simulation configurations, numerical results, figures, and conclusions before submission.')

fix_unicode_subscripts(doc)
doc.core_properties.title='Numerical Investigation and Performance Optimization of Sb2Se3 Based Thin Film Solar Cells Using SCAPS 1D'
doc.core_properties.author='Aansh Jain; Priyansh Jain; Divyansh Sharma'
doc.save(OUT/'Sb2Se3_SCAPS1D_JUIT_Project_Report.docx')
print(OUT/'Sb2Se3_SCAPS1D_JUIT_Project_Report.docx')
