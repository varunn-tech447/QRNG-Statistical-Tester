"""Render docs/PROJECT_REPORT.md to a clean PDF with reportlab."""
import re
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.platypus import (SimpleDocTemplate, Paragraph, Spacer, Table,
                                TableStyle, Image, HRFlowable)

md = open("docs/PROJECT_REPORT.md", encoding="utf-8").read()
styles = getSampleStyleSheet()
sTitle = ParagraphStyle("t", parent=styles["Title"], fontSize=20, leading=24)
sH1 = ParagraphStyle("h1", parent=styles["Heading1"], fontSize=14, leading=17, spaceBefore=12)
sH2 = ParagraphStyle("h2", parent=styles["Heading2"], fontSize=12, leading=15, spaceBefore=10)
sBody = ParagraphStyle("b", parent=styles["BodyText"], fontSize=10.5, leading=14.5, spaceAfter=6)
sBullet = ParagraphStyle("bl", parent=sBody, leftIndent=14, bulletIndent=4, spaceAfter=3)
sCell = ParagraphStyle("c", parent=styles["BodyText"], fontSize=8, leading=10)
sCellH = ParagraphStyle("ch", parent=sCell, textColor=colors.white, fontName="Helvetica-Bold")

def esc(t):
    t = t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    t = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", t)
    t = re.sub(r"`([^`]+)`", r"<font face='Courier'>\1</font>", t)
    return t

story, lines, i = [], md.split("\n"), 0
while i < len(lines):
    line = lines[i].rstrip()
    if line.startswith("|") and i + 1 < len(lines) and set(lines[i+1].replace("|","").replace(":","").replace("-","").strip()) == set():
        rows = []
        header = [c.strip() for c in line.strip("|").split("|")]
        rows.append([Paragraph(esc(c), sCellH) for c in header])
        i += 2
        while i < len(lines) and lines[i].startswith("|"):
            rows.append([Paragraph(esc(c.strip()), sCell) for c in lines[i].strip().strip("|").split("|")])
            i += 1
        t = Table(rows, repeatRows=1, hAlign="CENTER")
        t.setStyle(TableStyle([
            ("BACKGROUND", (0,0), (-1,0), colors.HexColor("#1F3B57")),
            ("GRID", (0,0), (-1,-1), 0.4, colors.HexColor("#9db3c8")),
            ("ROWBACKGROUNDS", (0,1), (-1,-1), [colors.white, colors.HexColor("#eaf0f6")]),
            ("VALIGN", (0,0), (-1,-1), "MIDDLE"),
            ("TOPPADDING", (0,0), (-1,-1), 3), ("BOTTOMPADDING", (0,0), (-1,-1), 3),
        ]))
        story += [Spacer(1, 4), t, Spacer(1, 6)]
        continue
    if line.startswith("# "):
        story.append(Paragraph(esc(line[2:]), sTitle))
    elif line.startswith("## "):
        story.append(Paragraph(esc(line[3:]), sH1))
    elif line.startswith("### "):
        story.append(Paragraph(esc(line[4:]), sH2))
    elif line.startswith("- "):
        story.append(Paragraph(esc(line[2:]), sBullet, bulletText="•"))
    elif re.match(r"^\d+\. ", line):
        story.append(Paragraph(esc(line), sBullet))
    elif line.strip():
        story.append(Paragraph(esc(line), sBody))
    i += 1

story += [Spacer(1, 8), HRFlowable(width="100%"),
          Paragraph("Figure 1 — QRNG circuit: Hadamard on every qubit, then measurement.", sBody),
          Image("results/circuit_diagram.png", width=150*mm, height=95*mm),
          Spacer(1, 6),
          Paragraph("Figure 2 — Zero/one balance per bitstream (canonical run).", sBody),
          Image("results/bit_balance.png", width=150*mm, height=83*mm)]

doc = SimpleDocTemplate("docs/Project_Report.pdf", pagesize=A4,
                        leftMargin=18*mm, rightMargin=18*mm, topMargin=16*mm, bottomMargin=16*mm,
                        title="QRNG & Statistical Tester — Project Report",
                        author="Varun Tej Kallaganti")
doc.build(story)
print("built docs/Project_Report.pdf")
