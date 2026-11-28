from pathlib import Path
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import letter, landscape
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak, Preformatted
from docx import Document
from docx.shared import Inches, Pt
import csv, hashlib, zipfile, shutil, subprocess, os

ROOT=Path(".")
OUT=ROOT/"delivery"/"output"
OUT.mkdir(parents=True,exist_ok=True)
SRC=ROOT/"delivery"/"source"
MAIN=SRC/"Paper2_ADCE_main.tex"
assert MAIN.exists()
assert len(list(SRC.glob("*.tex"))) == 7, "Expected master plus six dependencies"
all_source="\n".join(p.read_text() for p in SRC.glob("*.tex"))
for p in SRC.glob("*.tex"):
    if p.name != "Paper2_ADCE_main.tex":
        assert (p.name in all_source), f"Missing include reference: {p.name}"

# Validate the canonical experiment record without changing or relabeling it.
# Independent SageMath reproduction was already completed in the dedicated project workflow.
canonical=Path("Paper2-ADCE/experiments/experiment_data.csv")
with canonical.open(newline="") as f:
    ca=list(csv.DictReader(f))
assert len(ca)==112
assert len({(r["pair"],r["configuration"]) for r in ca})==112
assert {r["configuration"] for r in ca}=={"STAR","CONVENTIONAL","HYBRID_A","HYBRID_B"}
assert {r["pair"] for r in ca}=={str(i) for i in range(1,29)}
assert all(r["validation"]=="DIRECT_IMAGE_MATCH" for r in ca)

# The manuscript PDF is compiled from the exact standalone .tex generated below.
# Supplementary material: explanatory technical appendices + complete canonical data.
styles=getSampleStyleSheet()
styles.add(ParagraphStyle(name="Small",parent=styles["BodyText"],fontSize=6.5,leading=7.5))
styles.add(ParagraphStyle(name="CenteredTitle",parent=styles["Title"],alignment=TA_CENTER))
supp=OUT/"Paper2_ADCE_Supplementary_Material.pdf"
doc=SimpleDocTemplate(str(supp),pagesize=landscape(letter),rightMargin=.5*inch,leftMargin=.5*inch,topMargin=.5*inch,bottomMargin=.5*inch)
story=[Paragraph("Supplementary Material and Appendices",styles["CenteredTitle"]),
       Paragraph("Direct Enumeration of Compatible Modular Differences under Finite-Support Conditions",styles["Heading2"]),
       Paragraph("Juan Benavides J. — Independent Researcher, Cryptography &amp; Cybersecurity",styles["BodyText"]),
       Spacer(1,10),
       Paragraph("Purpose and scope",styles["Heading1"]),
       Paragraph("This document accompanies the manuscript. It records the frozen finite instance, reproduction instructions, canonical data schema, validation checks, and the complete 112-row experimental data table. It is supplementary documentation, not an additional theorem or an independent replication.",styles["BodyText"]),
       Paragraph("A. Frozen instance and conventions",styles["Heading1"]),
       Paragraph("The experiment uses q=17, R=2, D_R={-2,-1,0,1,2}, and eight three-bit messages in lexicographic order. All 28 unordered message pairs are evaluated in four ordered configurations: STAR=(T*,T*), CONVENTIONAL=(Tc,Tc), HYBRID_A=(T*,Tc), and HYBRID_B=(Tc,T*). The scalar opening is z=(v1,s1,v2,s2) in D_R^4. Validity is determined by the centered residues u2=lift_17(-(v2+s2)) and u1=lift_17(-(v1+s1-t)+(v2+s2)); the difference histograms are formed from original four-coordinate openings.",styles["BodyText"]),
       Paragraph("The channel matrices K1 and K2 and message map H are given explicitly in the manuscript Section VI and in Paper2-ADCE/model/matrices.sage. Their determinants are 8 and 5 modulo 17, respectively. Since 4R=8&lt;17, the stated support-width sufficient condition applies.",styles["BodyText"]),
       Paragraph("B. Reproduction instructions",styles["Heading1"]),
       Preformatted("sage Paper2-ADCE/tests/unit_tests.sage\nsage Paper2-ADCE/experiments/run_experiments.sage",styles["Code"]),
       Paragraph("The canonical record contains 28 message pairs x 4 configurations = 112 evaluations, each marked DIRECT_IMAGE_MATCH. A separate SageMath CI run previously regenerated and reconciled the complete record against the canonical CSV. The SageMathCell full-validation script is included for independent interactive execution; it is configured for a four-pair batch and documents how to change the batch interval.",styles["BodyText"]),
       Paragraph("C. Validation and interpretation",styles["Heading1"]),
       Paragraph("The canonical data contains 112 rows, each marked DIRECT_IMAGE_MATCH. The exact comparison is a reproducibility and implementation-consistency check for this finite instance. It is not independent third-party replication, a cryptographic security proof, or a runtime/memory benchmark. The manuscript reports factorial contrasts across 28 paired message comparisons, not 112 independent observations. Holm-adjusted p-values are 0.087973, 0.087973, and 0.089627; none is significant at the 5% family-wise level.",styles["BodyText"]),
       Paragraph("D. Canonical experimental data (all rows)",styles["Heading1"]),
       Paragraph("All 112 records are included. For legibility, H2 is rounded to six decimal places and the validation flag is abbreviated as PASS; the exact unrounded values and DIRECT_IMAGE_MATCH flags are preserved in the accompanying reproducibility CSV.",styles["Small"])]
with canonical.open(newline="") as f:
    rows=list(csv.reader(f))
header=rows[0]
table_data=[[Paragraph(str(x),styles["Small"]) for x in header]]
for row in rows[1:]:
    display_row=list(row)
    display_row[header.index("H2")]=("" if not display_row[header.index("H2")] else f"{float(display_row[header.index('H2')]):.6f}")
    display_row[header.index("validation")]="PASS" if display_row[header.index("validation")]=="DIRECT_IMAGE_MATCH" else display_row[header.index("validation")]
    table_data.append([Paragraph(str(x),styles["Small"]) for x in display_row])
col_widths=[.42*inch,.52*inch,.52*inch,.95*inch,1.15*inch,.70*inch,.95*inch,.42*inch,.75*inch,.72*inch,.65*inch,.65*inch,1.10*inch]
t=Table(table_data,colWidths=col_widths,repeatRows=1)
t.setStyle(TableStyle([("BACKGROUND",(0,0),(-1,0),colors.HexColor("#e8edf3")),("GRID",(0,0),(-1,-1),.25,colors.grey),("VALIGN",(0,0),(-1,-1),"TOP"),("LEFTPADDING",(0,0),(-1,-1),2),("RIGHTPADDING",(0,0),(-1,-1),2),("TOPPADDING",(0,0),(-1,-1),2),("BOTTOMPADDING",(0,0),(-1,-1),2)]))
story.append(t)
doc.build(story)

# Formal Word cover letter. Avoid unverifiable claims about exclusivity, ethics, funding, or author approvals.
letter=Document()
sec=letter.sections[0]
sec.top_margin=Inches(.85); sec.bottom_margin=Inches(.85); sec.left_margin=Inches(1); sec.right_margin=Inches(1)
normal=letter.styles["Normal"]; normal.font.name="Times New Roman"; normal.font.size=Pt(11)
letter.add_paragraph("Juan Benavides J.\nIndependent Researcher — Cryptography & Cybersecurity\nQuito, Ecuador\njuan.benavides.research@gmail.com")
letter.add_paragraph("27 November 2026")
letter.add_paragraph("Editor-in-Chief\nIEEE Transactions on Computers")
letter.add_paragraph("Subject: Submission of “Direct Enumeration of Compatible Modular Differences under Finite-Support Conditions”")
letter.add_paragraph("Dear Editor-in-Chief,")
letter.add_paragraph("Please consider the enclosed manuscript, “Direct Enumeration of Compatible Modular Differences under Finite-Support Conditions,” for evaluation as a Regular Paper in IEEE Transactions on Computers.")
letter.add_paragraph("The manuscript studies weighted compatibility statistics for finite integer supports under modular linear constraints. It gives sufficient finite-support conditions for exact centered recovery, establishes the agreement of direct enumeration and image-class aggregation under those conditions, and reports an exhaustive computational evaluation of a fixed instance. The paper states the scope and limitations of the results explicitly; in particular, it does not claim a cryptographic security proof or universal performance superiority.")
letter.add_paragraph("I wish to disclose that an earlier related manuscript (Paper 1) in this research sequence has been submitted separately to IEEE Transactions on Computers. I provide this information so that the editorial office can assess the relationship between the submissions and any potential overlap. The present manuscript is intended to be evaluated on its own stated contribution; I can provide the related manuscript and a point-by-point explanation of the distinction if useful.")
letter.add_paragraph("Thank you for your consideration.")
letter.add_paragraph("Sincerely,\n\nJuan Benavides J.\nIndependent Researcher — Cryptography & Cybersecurity")
letter.save(OUT/"Paper2_ADCE_Cover_Letter.docx")
# Verify docx has no draft wording or footer disclaimer.
check=Document(OUT/"Paper2_ADCE_Cover_Letter.docx")
alltext="\n".join(p.text for p in check.paragraphs)
assert "DRAFT" not in alltext.upper()
assert "Paper 1" in alltext and "Juan Benavides J." in alltext

# Submission source: one self-contained .tex file, with all six dependencies inlined.
# This is the actual LaTeX source, not a .txt file and not a ZIP substitute.
import re
source_files={p.name:p.read_text() for p in SRC.glob("*.tex")}
standalone=source_files["Paper2_ADCE_main.tex"]
# Expand each declared dependency exactly once, in dependency order.  Do not
# recursively replace arbitrary text: LaTeX examples in comments can otherwise
# be mistaken for live includes and duplicate whole sections.
dependency_order=[
    "Paper2_Section_II_system_model.tex",
    "Paper2_Section_III_compatible_statistics.tex",
    "Paper2_Section_IV_characterization_algorithm.tex",
    "Paper2_Section_V_revised.tex",
    "Paper2_Section_VI_revised.tex",
]
for name in dependency_order:
    token=r"\input{"+name+"}"
    assert standalone.count(token)==1, f"Expected exactly one include for {name}"
    standalone=standalone.replace(token,source_files[name],1)
table_token=r"\input{Paper2_canonical_tables.tex}"
assert standalone.count(table_token)==1, "Expected exactly one canonical-table include"
standalone=standalone.replace(table_token,source_files["Paper2_canonical_tables.tex"],1)
assert not re.search(r"\\input\\{[^}]+\\}",standalone), "Unresolved LaTeX input remains"
(OUT/"Paper2_ADCE_manuscript.tex").write_text(standalone)

# Compile the delivered PDF from the exact standalone source file.
# Two passes resolve references and table/section cross-references.
for _ in range(2):
    subprocess.run(
        ["pdflatex", "-interaction=nonstopmode", "-halt-on-error",
         "Paper2_ADCE_manuscript.tex"],
        cwd=OUT, check=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
        text=True
    )
compiled_pdf=OUT/"Paper2_ADCE_manuscript.pdf"
assert compiled_pdf.exists() and compiled_pdf.stat().st_size>10000
from pypdf import PdfReader
reader=PdfReader(str(compiled_pdf))
assert len(reader.pages)>=10, f"Expected at least 10 manuscript pages, got {len(reader.pages)}"
pdf_text="\\n".join(page.extract_text() or "" for page in reader.pages)
assert "ACKNOWLEDGMENT" in pdf_text.upper(), "Acknowledgment missing from compiled PDF"

# Keep only the four intended submission files in the delivery output directory.
for extra in ["Paper2_ADCE_LaTeX_Source.zip","Paper2_ADCE_Reproducibility.zip",
              "Paper2_ADCE_COMPLETE_DELIVERY.zip","SHA256SUMS.txt"]:
    p=OUT/extra
    if p.exists(): p.unlink()
# Structural checks.
for p in [supp,OUT/"Paper2_ADCE_Cover_Letter.docx",OUT/"Paper2_ADCE_manuscript.tex"]:
    assert p.exists() and p.stat().st_size>1000
expected_names={"Paper2_ADCE_manuscript.pdf","Paper2_ADCE_manuscript.tex",
                 "Paper2_ADCE_Supplementary_Material.pdf","Paper2_ADCE_Cover_Letter.docx"}
for p in OUT.iterdir():
    if p.name not in expected_names:
        if p.is_file(): p.unlink()
        elif p.is_dir(): shutil.rmtree(p)
assert {p.name for p in OUT.iterdir()}==expected_names, "Delivery must contain exactly four files"
print("DELIVERY_BUILD_PASS")
for p in sorted(OUT.iterdir()): print(p.name,p.stat().st_size)
