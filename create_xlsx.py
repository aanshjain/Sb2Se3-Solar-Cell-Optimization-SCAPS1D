# -*- coding: utf-8 -*-
"""
Generate native .xlsx files using Python's standard library (zipfile + xml)
"""

import os
import zipfile
import csv

def csv_to_xlsx(csv_path, xlsx_path):
    if not os.path.exists(csv_path):
        return
    with open(csv_path, 'r', encoding='utf-8') as f:
        reader = csv.reader(f)
        rows = list(reader)

    # Build worksheet XML
    sheet_xml = ['<?xml version="1.0" encoding="UTF-8" standalone="yes"?>',
                 '<worksheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main">',
                 '<sheetData>']

    for r_idx, row in enumerate(rows, 1):
        sheet_xml.append(f'<row r="{r_idx}">')
        for c_idx, val in enumerate(row, 1):
            col_letter = ""
            temp = c_idx
            while temp > 0:
                temp, remainder = divmod(temp - 1, 26)
                col_letter = chr(65 + remainder) + col_letter
            cell_ref = f"{col_letter}{r_idx}"
            # escape xml
            clean_val = str(val).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")
            sheet_xml.append(f'<c r="{cell_ref}" t="inlineStr"><is><t>{clean_val}</t></is></c>')
        sheet_xml.append('</row>')
    sheet_xml.append('</sheetData></worksheet>')
    sheet_content = "".join(sheet_xml)

    # Standard OpenXML boilerplate
    content_types = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">
  <Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>
  <Default Extension="xml" ContentType="application/xml"/>
  <Override PartName="/xl/workbook.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet.main+xml"/>
  <Override PartName="/xl/worksheets/sheet1.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.worksheet+xml"/>
</Types>"""

    rels = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
  <Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="xl/workbook.xml"/>
</Relationships>"""

    workbook_xml = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<workbook xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships">
  <sheets>
    <sheet name="Sheet1" sheetId="1" r:id="rId1"/>
  </sheets>
</workbook>"""

    workbook_rels = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
  <Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/worksheet" Target="worksheets/sheet1.xml"/>
</Relationships>"""

    with zipfile.ZipFile(xlsx_path, 'w', zipfile.ZIP_DEFLATED) as z:
        z.writestr('[Content_Types].xml', content_types)
        z.writestr('_rels/.rels', rels)
        z.writestr('xl/workbook.xml', workbook_xml)
        z.writestr('xl/_rels/workbook.xml.rels', workbook_rels)
        z.writestr('xl/worksheets/sheet1.xml', sheet_content)
    print(f"Created {xlsx_path}")

def main():
    base = "Sb2Se3_SCAPS_Project"
    csv_to_xlsx(f"{base}/01_Research/Material_Parameter_Reference.csv", f"{base}/01_Research/Material_Parameter_Reference.xlsx")
    csv_to_xlsx(f"{base}/10_Comparison_And_Analysis/Baseline_vs_Optimized.csv", f"{base}/10_Comparison_And_Analysis/Baseline_vs_Optimized.xlsx")
    csv_to_xlsx(f"{base}/12_CLAUDE_HANDOFF/Verified_Results.csv", f"{base}/12_CLAUDE_HANDOFF/Verified_Results.xlsx")
    csv_to_xlsx(f"{base}/12_CLAUDE_HANDOFF/Material_Parameter_Reference.csv", f"{base}/12_CLAUDE_HANDOFF/Material_Parameter_Reference.xlsx")

if __name__ == '__main__':
    main()
