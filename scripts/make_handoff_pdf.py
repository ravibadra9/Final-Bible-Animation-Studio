"""HANDOFF.md -> HANDOFF.pdf (works on any PC). usage: .venv\\Scripts\\python -I scripts\\make_handoff_pdf.py"""
import html
import re
from pathlib import Path
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import (
    HRFlowable,
    Paragraph,
    Preformatted,
    SimpleDocTemplate,
    Spacer,
    Table,
    TableStyle,
)

HERE = Path(__file__).resolve().parent.parent  # the studio folder, on any PC


def inline_md(text: str) -> str:
    """Convert basic inline markdown (**bold**, `code`) to ReportLab XML."""
    esc = html.escape(text)
    esc = re.sub(r"`([^`]+)`", r'<font name="Courier" color="#0F172A"><b>\1</b></font>', esc)
    esc = re.sub(r"\*\*([^*]+)\*\*", r"<b>\1</b>", esc)
    return esc


def build_pdf(md_path: Path, pdf_path: Path) -> None:
    lines = md_path.read_text(encoding="utf-8").splitlines()

    styles = {
        "title": ParagraphStyle(
            "Title", fontName="Helvetica-Bold", fontSize=18, leading=22,
            textColor=colors.HexColor("#0F172A"), spaceAfter=4,
        ),
        "h2": ParagraphStyle(
            "H2", fontName="Helvetica-Bold", fontSize=13, leading=17,
            textColor=colors.HexColor("#1E3A8A"), spaceBefore=10, spaceAfter=4,
        ),
        "h3": ParagraphStyle(
            "H3", fontName="Helvetica-Bold", fontSize=10.5, leading=14,
            textColor=colors.HexColor("#0F766E"), spaceBefore=6, spaceAfter=2,
        ),
        "body": ParagraphStyle(
            "Body", fontName="Helvetica", fontSize=9.3, leading=13,
            textColor=colors.HexColor("#1E293B"), spaceAfter=3,
        ),
        "bullet": ParagraphStyle(
            "Bullet", fontName="Helvetica", fontSize=9.2, leading=12.8,
            leftIndent=12, firstLineIndent=-8, textColor=colors.HexColor("#1E293B"),
            spaceAfter=2.5,
        ),
        "quote": ParagraphStyle(
            "Quote", fontName="Helvetica", fontSize=9.0, leading=12.5,
            textColor=colors.HexColor("#1E293B"),
        ),
        "code": ParagraphStyle(
            "Code", fontName="Courier", fontSize=7.7, leading=10.2,
            textColor=colors.HexColor("#0F172A"),
        ),
    }

    story = []
    i = 0
    while i < len(lines):
        raw = lines[i]
        s = raw.strip()

        if not s:
            i += 1
            continue

        if s == "---":
            story.append(Spacer(1, 3))
            story.append(HRFlowable(width="100%", thickness=0.6, color=colors.HexColor("#CBD5E1")))
            story.append(Spacer(1, 4))
            i += 1
            continue

        if s.startswith("```"):
            buf = []
            i += 1
            while i < len(lines) and not lines[i].strip().startswith("```"):
                buf.append(lines[i])
                i += 1
            i += 1
            box = Table(
                [[Preformatted("\n".join(buf), styles["code"])]],
                colWidths=[178 * mm],
            )
            box.setStyle(TableStyle([
                ("BACKGROUND", (0, 0), (-1, -1), colors.HexColor("#F1F5F9")),
                ("BOX", (0, 0), (-1, -1), 0.5, colors.HexColor("#94A3B8")),
                ("LEFTPADDING", (0, 0), (-1, -1), 7),
                ("RIGHTPADDING", (0, 0), (-1, -1), 7),
                ("TOPPADDING", (0, 0), (-1, -1), 5),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
            ]))
            story += [Spacer(1, 2), box, Spacer(1, 4)]
            continue

        if s.startswith(">"):
            q_lines = []
            while i < len(lines) and lines[i].strip().startswith(">"):
                q_lines.append(lines[i].strip()[1:].strip())
                i += 1
            q_html = "<br/>".join(inline_md(x) for x in q_lines if x)
            callout = Table([[Paragraph(q_html, styles["quote"])]], colWidths=[178 * mm])
            callout.setStyle(TableStyle([
                ("BACKGROUND", (0, 0), (-1, -1), colors.HexColor("#FEF3C7")),
                ("LINEBEFORE", (0, 0), (0, -1), 3.0, colors.HexColor("#D97706")),
                ("BOX", (0, 0), (-1, -1), 0.5, colors.HexColor("#F59E0B")),
                ("LEFTPADDING", (0, 0), (-1, -1), 8),
                ("RIGHTPADDING", (0, 0), (-1, -1), 8),
                ("TOPPADDING", (0, 0), (-1, -1), 6),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
            ]))
            story += [Spacer(1, 3), callout, Spacer(1, 5)]
            continue

        if s.startswith("# "):
            story.append(Paragraph(inline_md(s[2:].strip()), styles["title"]))
            i += 1
            continue
        if s.startswith("## "):
            story.append(Paragraph(inline_md(s[3:].strip()), styles["h2"]))
            i += 1
            continue
        if s.startswith("### "):
            story.append(Paragraph(inline_md(s[4:].strip()), styles["h3"]))
            i += 1
            continue

        if s.startswith("- ") or re.match(r"^\d+\.\s+", s):
            indent = len(raw) - len(raw.lstrip())
            if s.startswith("- "):
                bullet = "• "
                body = s[2:].strip()
            else:
                m = re.match(r"^(\d+\.)\s+(.*)$", s)
                bullet = f"<b>{m.group(1)}</b> "
                body = m.group(2)
            st = ParagraphStyle(
                f"b_{indent}", parent=styles["bullet"],
                leftIndent=12 + min(indent, 6) * 4,
            )
            story.append(Paragraph(bullet + inline_md(body), st))
            i += 1
            continue

        story.append(Paragraph(inline_md(s), styles["body"]))
        i += 1

    def footer(canvas, doc):
        canvas.saveState()
        canvas.setFont("Helvetica", 8)
        canvas.setFillColor(colors.HexColor("#64748B"))
        canvas.drawString(16 * mm, 10 * mm, "GeoGlobeTales + Bible Explainer Studio — Handoff (read first, update on exit)")
        canvas.drawRightString(A4[0] - 16 * mm, 10 * mm, f"Page {doc.page}")
        canvas.restoreState()

    doc = SimpleDocTemplate(
        str(pdf_path),
        pagesize=A4,
        leftMargin=16 * mm,
        rightMargin=16 * mm,
        topMargin=14 * mm,
        bottomMargin=16 * mm,
        title=md_path.stem,
    )
    doc.build(story, onFirstPage=footer, onLaterPages=footer)


def main():
    src = HERE / "HANDOFF.md"
    out_local = HERE / "HANDOFF.pdf"
    build_pdf(src, out_local)
    print("Wrote", out_local)


if __name__ == "__main__":
    main()
