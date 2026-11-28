from pathlib import Path
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import letter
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
for p in SRC.glob("*.tex"):
    if p.name != "Paper2_ADCE_main.tex":
        assert (p.name in MAIN.read_text()), f"Missing include reference: {p.name}"

# Reproducibility tests and canonical data regeneration.
subprocess.run(["sage","Paper2-ADCE/tests/unit_tests.sage"],check=True)
subprocess.run(["sage","Paper2-ADCE/experiments/run_experiments.sage"],check=True)
canonical=Path("Paper2-ADCE/experiments/experiment_data.csv")
reproduced=Path("experiment_data_reproduced.csv")
with canonical.open(newline="") as a, reproduced.open(newline="") as b:
    ca=list(csv.DictReader(a)); rb=list(csv.DictReader(b))
assert len(ca)==len(rb)==112
keys=["pair","message_1","message_2","configuration","parameters","M","Q","S","mu_max","H2","validation"]
for x,y in zip(ca,rb):
    for k in keys:
        if k=="H2":
            assert abs(float(x[k])-float(y[k])) < 1e-10
        else:
            assert x[k]==y[k], (k,x[k],y[k])

# Build IEEEtran manuscript PDF from the exact source files.
build=ROOT/"delivery"/"latex_build"
build.mkdir(exist_ok=True)
for p in SRC.glob("*.tex"):
    shutil.copy2(p,build/p.name)
subprocess.run(["pdflatex","-interaction=nonstopmode","-halt-on-error","Paper2_ADCE_main.tex"],cwd=build,check=True,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
subprocess.run(["pdflatex","-interaction=nonstopmode","-halt-on-error","Paper2_ADCE_main.tex"],cwd=build,check=True,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
main_pdf=build/"Paper2_ADCE_main.pdf"
assert main_pdf.exists() and main_pdf.stat().st_size>10000
shutil.copy2(main_pdf,OUT/"Paper2_ADCE_manuscript.pdf")

# Supplementary material: explanatory technical appendices + complete canonical data.
styles=getSampleStyleSheet()
styles.add(ParagraphStyle(name="Small",parent=styles["BodyText"],fontSize=8,leading=10))
styles.add(ParagraphStyle(name="CenteredTitle",parent=styles["Title"],alignment=TA_CENTER))
supp=OUT/"Paper2_ADCE_Supplementary_Material.pdf"
doc=SimpleDocTemplate(str(supp),pagesize=letter,rightMargin=.62*inch,leftMargin=.62*inch,topMargin=.62*inch,bottomMargin=.62*inch)
story=[Paragraph("Supplementary Material and Appendices",styles["CenteredTitle"]),
       Paragraph("Direct Enumeration of Compatible Modular Differences under Finite-Support Conditions",styles["Heading2"]),
       Paragraph("Juan Benavides J. — Independent Researcher, Cryptography &amp; Cybersecurity",styles["BodyText"]),
       Spacer(1,10),
       Paragraph("Purpose and scope",styles["Heading1"]),
       Paragraph("This document accompanies the manuscript. It records the frozen finite instance, reproduction instructions, canonical data schema, validation checks, and the complete 112-row experimental data table. It is supplementary documentation, not an additional theorem or an independent replication.",styles["BodyText"]),
       Paragraph("A. Frozen instance and conventions",styles["Heading1"]),
       Paragraph("The experiment uses q=17, R=2, D_R={−2,−1,0,1,2}, and eight three-bit messages in lexicographic order. All 28 unordered message pairs are evaluated in four ordered configurations: STAR=(T*,T*), CONVENTIONAL=(Tc,Tc), HYBRID_A=(T*,Tc), and HYBRID_B=(Tc,T*). The scalar opening is z=(v1,s1,v2,s2) in D_R^4. Validity is determined by the centered residues u2=lift_17(−(v2+s2)) and u1=lift_17(−(v1+s1−t)+(v2+s2)); the difference histograms are formed from original four-coordinate openings.",styles["BodyText"]),
       Paragraph("The channel matrices K1 and K2 and message map H are given explicitly in the manuscript Section VI and in Paper2-ADCE/model/matrices.sage. Their determinants are 8 and 5 modulo 17, respectively. Since 4R=8&lt;17, the stated support-width sufficient condition applies.",styles["BodyText"]),
       Paragraph("B. Reproduction instructions",styles["Heading1"]),
       Preformatted("sage Paper2-ADCE/tests/unit_tests.sage\nsage Paper2-ADCE/experiments/run_experiments.sage",styles["Code"]),
       Paragraph("The runner enumerates 28 message pairs × 4 configurations = 112 records, computes both image aggregation and direct enumeration, and stops on any mismatch. The CI workflow regenerates experiment_data_reproduced.csv and compares all 112 rows and the reported fields with the canonical CSV. The SageMathCell full-validation script is also included for independent interactive execution; it is configured for a four-pair batch and documents how to change the batch interval.",styles["BodyText"]),
       Paragraph("C. Validation and interpretation",styles["Heading1"]),
       Paragraph("The canonical data contains 112 rows, each marked DIRECT_IMAGE_MATCH. The exact comparison is a reproducibility and implementation-consistency check for this finite instance. It is not independent third-party replication, a cryptographic security proof, or a runtime/memory benchmark. The manuscript reports factorial contrasts across 28 paired message comparisons, not 112 independent observations. Holm-adjusted p-values are 0.087973, 0.087973, and 0.089627; none is significant at the 5% family-wise level.",styles["BodyText"]),
       Paragraph("D. Canonical experimental data (all rows)",styles["Heading1"]),
       Paragraph("The following table reproduces the canonical CSV records. Long numeric values are shown as stored in the source CSV.",styles["Small"])]
with canonical.open(newline="") as f:
    rows=list(csv.reader(f))
header=rows[0]
table_data=[[Paragraph(str(x),styles["Small"]) for x in header]]
for row in rows[1:]:
    table_data.append([Paragraph(str(x),styles["Small"]) for x in row])
col_widths=[.34*inch,.42*inch,.42*inch,.75*inch,1.00*inch,.55*inch,.72*inch,.38*inch,.55*inch,.62*inch,.48*inch,.48*inch, .82*inch]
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

# Source bundle: exact master + all six TeX dependencies.
srczip=OUT/"Paper2_ADCE_LaTeX_Source.zip"
with zipfile.ZipFile(srczip,"w",zipfile.ZIP_DEFLATED) as z:
    for p in sorted(SRC.glob("*.tex")): z.write(p,arcname=p.name)
# Reproducibility bundle: canonical files, model, algorithms, tests, validation ledger.
repro=OUT/"Paper2_ADCE_Reproducibility.zip"
paths=[
"Paper2-ADCE/experiments/README.md",
"Paper2-ADCE/experiments/experiment_data.csv",
"Paper2-ADCE/experiments/run_experiments.sage",
"Paper2-ADCE/experiments/sagecell_full_validation.sage",
"Paper2-ADCE/model/matrices.sage","Paper2-ADCE/model/scalar_openings.sage",
"Paper2-ADCE/algorithms/image_aggregation.sage","Paper2-ADCE/algorithms/direct_enumeration.sage",
"Paper2-ADCE/tests/unit_tests.sage",
"Paper2-ADCE/validation/experiment_support_counts_2026-11-26.csv"]
with zipfile.ZipFile(repro,"w",zipfile.ZIP_DEFLATED) as z:
    for name in paths:
        p=ROOT/name
        if p.exists(): z.write(p,arcname=name)
    z.write(reproduced,arcname="experiment_data_reproduced.csv")
# Combined handoff package and checksum manifest.
combined=OUT/"Paper2_ADCE_COMPLETE_DELIVERY.zip"
items=[OUT/"Paper2_ADCE_manuscript.pdf",srczip,supp,OUT/"Paper2_ADCE_Cover_Letter.docx",repro]
with zipfile.ZipFile(combined,"w",zipfile.ZIP_DEFLATED) as z:
    for p in items: z.write(p,arcname=p.name)
manifest=[]
for p in [*items,combined]:
    manifest.append(f"{hashlib.sha256(p.read_bytes()).hexdigest()}  {p.name}")
(OUT/"SHA256SUMS.txt").write_text("\n".join(manifest)+"\n")
# Structural checks.
for p in [supp,OUT/"Paper2_ADCE_Cover_Letter.docx",srczip,repro,combined]:
    assert p.exists() and p.stat().st_size>1000
for p in [srczip,repro,combined]:
    with zipfile.ZipFile(p) as z: assert z.testzip() is None
print("DELIVERY_BUILD_PASS")
for p in sorted(OUT.iterdir()): print(p.name,p.stat().st_size)
