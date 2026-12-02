"""
Export Service — SentinelTranslate AI
=======================================
Exports translation results in multiple formats:
  - TXT: Plain text with section headers
  - JSON: Structured JSON with all metadata
  - DOCX: Formatted Word document with styled sections
  - PDF: Formatted PDF via ReportLab with Unicode font support

All exports are generated in-memory (BytesIO) — no disk writes.
"""

import io
import json
from datetime import datetime, timezone
from typing import Any, Optional

from loguru import logger


class ExportService:
    """Handles document export to multiple formats."""

    @staticmethod
    def export_txt(data: dict[str, Any]) -> bytes:
        """Generate plain text export."""
        lines = [
            "=" * 60,
            "SENTINEL TRANSLATE AI — TRANSLATION RESULT",
            "=" * 60,
            f"Generated: {datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M:%S UTC')}",
            f"Source Language: {data.get('source_language', 'Unknown')}",
            f"Target Language: English",
            f"Translation Model: {data.get('translation_model', 'Unknown')}",
            f"Trust Score: {round(data.get('trust_score', 0) * 100, 1)}%",
            "",
            "-" * 60,
            "ORIGINAL TEXT (OCR OUTPUT)",
            "-" * 60,
            data.get("ocr_text", ""),
            "",
            "-" * 60,
            "TRANSLATED TEXT",
            "-" * 60,
            data.get("translated_text", ""),
        ]

        cultural_notes = data.get("cultural_notes", [])
        if cultural_notes:
            lines.extend([
                "",
                "-" * 60,
                "CULTURAL CONTEXT NOTES",
                "-" * 60,
            ])
            for note in cultural_notes:
                lines.append(f"• {note.get('english_name', '')}: {note.get('explanation', '')}")

        entities = data.get("entities", [])
        if entities:
            lines.extend([
                "",
                "-" * 60,
                "NAMED ENTITIES DETECTED",
                "-" * 60,
            ])
            for ent in entities:
                lines.append(f"• [{ent.get('entity_type', '')}] {ent.get('text', '')}")

        lines.extend([
            "",
            "=" * 60,
            "END OF DOCUMENT",
            "=" * 60,
        ])

        return "\n".join(lines).encode("utf-8")

    @staticmethod
    def export_json(data: dict[str, Any]) -> bytes:
        """Generate structured JSON export."""
        output = {
            "sentinel_translate_ai": {
                "version": "1.0",
                "generated_at": datetime.now(timezone.utc).isoformat(),
                "offline": True,
            },
            "document": {
                "source_language": data.get("source_language"),
                "target_language": "English",
                "translation_model": data.get("translation_model"),
                "ocr_used": data.get("ocr_used", False),
            },
            "content": {
                "original_text": data.get("ocr_text"),
                "translated_text": data.get("translated_text"),
            },
            "quality": {
                "ocr_confidence": data.get("ocr_confidence"),
                "language_confidence": data.get("language_confidence"),
                "translation_quality": data.get("translation_quality"),
                "trust_score": data.get("trust_score"),
                "trust_label": data.get("trust_label"),
            },
            "cultural_notes": data.get("cultural_notes", []),
            "named_entities": data.get("entities", []),
            "performance": {
                "ocr_time_ms": data.get("ocr_time_ms"),
                "lang_detect_time_ms": data.get("lang_detect_time_ms"),
                "translation_time_ms": data.get("translation_time_ms"),
                "total_time_ms": data.get("total_time_ms"),
            },
        }
        return json.dumps(output, ensure_ascii=False, indent=2).encode("utf-8")

    @staticmethod
    def export_docx(data: dict[str, Any]) -> bytes:
        """Generate formatted DOCX export using python-docx."""
        try:
            from docx import Document  # type: ignore
            from docx.shared import Pt, RGBColor, Inches
            from docx.enum.text import WD_ALIGN_PARAGRAPH

            doc = Document()

            # Title
            title = doc.add_heading("SentinelTranslate AI — Translation Report", 0)
            title.alignment = WD_ALIGN_PARAGRAPH.CENTER

            # Metadata table
            doc.add_heading("Document Metadata", level=1)
            table = doc.add_table(rows=1, cols=2)
            table.style = "Table Grid"
            hdr_cells = table.rows[0].cells
            hdr_cells[0].text = "Field"
            hdr_cells[1].text = "Value"

            meta_rows = [
                ("Source Language", data.get("source_language", "Unknown")),
                ("Target Language", "English"),
                ("Translation Model", data.get("translation_model", "Unknown")),
                ("Trust Score", f"{round(data.get('trust_score', 0) * 100, 1)}%"),
                ("Generated", datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")),
            ]
            for field, value in meta_rows:
                row = table.add_row().cells
                row[0].text = field
                row[1].text = str(value)

            doc.add_paragraph()

            # Original text
            doc.add_heading("Original Text (OCR Output)", level=1)
            ocr_text = data.get("ocr_text", "")
            for para in ocr_text.split("\n\n"):
                if para.strip():
                    doc.add_paragraph(para.strip())

            # Translation
            doc.add_heading("Translated Text (English)", level=1)
            translated = data.get("translated_text", "")
            for para in translated.split("\n\n"):
                if para.strip():
                    p = doc.add_paragraph(para.strip())

            # Cultural notes
            cultural_notes = data.get("cultural_notes", [])
            if cultural_notes:
                doc.add_heading("Cultural Context Notes", level=1)
                for note in cultural_notes:
                    p = doc.add_paragraph(style="List Bullet")
                    run = p.add_run(f"{note.get('english_name', '')}: ")
                    run.bold = True
                    p.add_run(note.get("explanation", ""))

            # Named entities
            entities = data.get("entities", [])
            if entities:
                doc.add_heading("Named Entities Detected", level=1)
                ent_table = doc.add_table(rows=1, cols=3)
                ent_table.style = "Table Grid"
                hdr = ent_table.rows[0].cells
                hdr[0].text = "Entity"
                hdr[1].text = "Type"
                hdr[2].text = "Confidence"
                for ent in entities:
                    row = ent_table.add_row().cells
                    row[0].text = ent.get("text", "")
                    row[1].text = ent.get("entity_type", "")
                    row[2].text = f"{round(ent.get('confidence', 0) * 100, 1)}%"

            buf = io.BytesIO()
            doc.save(buf)
            buf.seek(0)
            return buf.read()

        except ImportError:
            logger.warning("python-docx not installed. Falling back to TXT export.")
            return ExportService.export_txt(data)

    @staticmethod
    def export_pdf(data: dict[str, Any]) -> bytes:
        """Generate formatted PDF export using ReportLab."""
        try:
            from reportlab.lib.pagesizes import A4  # type: ignore
            from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
            from reportlab.lib.colors import HexColor
            from reportlab.lib.units import cm
            from reportlab.platypus import (
                SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,
                HRFlowable,
            )
            from reportlab.lib import colors

            buf = io.BytesIO()
            doc = SimpleDocTemplate(
                buf,
                pagesize=A4,
                rightMargin=2 * cm,
                leftMargin=2 * cm,
                topMargin=2 * cm,
                bottomMargin=2 * cm,
            )

            styles = getSampleStyleSheet()
            accent = HexColor("#00D4FF")
            dark = HexColor("#0A0A1A")

            title_style = ParagraphStyle(
                "CustomTitle",
                parent=styles["Title"],
                fontSize=20,
                textColor=dark,
                spaceAfter=12,
            )
            h1_style = ParagraphStyle(
                "CustomH1",
                parent=styles["Heading1"],
                fontSize=14,
                textColor=accent,
                spaceAfter=8,
            )
            body_style = ParagraphStyle(
                "CustomBody",
                parent=styles["Normal"],
                fontSize=10,
                leading=14,
                spaceAfter=6,
            )

            story = []

            story.append(Paragraph("SentinelTranslate AI", title_style))
            story.append(Paragraph("Translation Intelligence Report", styles["Heading2"]))
            story.append(HRFlowable(width="100%", thickness=1, color=accent))
            story.append(Spacer(1, 12))

            # Metadata
            story.append(Paragraph("Document Metadata", h1_style))
            meta_data = [
                ["Source Language", data.get("source_language", "Unknown")],
                ["Target Language", "English"],
                ["Translation Model", data.get("translation_model", "Unknown")],
                ["Trust Score", f"{round(data.get('trust_score', 0) * 100, 1)}%"],
                ["Generated", datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")],
            ]
            meta_table = Table(meta_data, colWidths=[5 * cm, 12 * cm])
            meta_table.setStyle(TableStyle([
                ("BACKGROUND", (0, 0), (0, -1), HexColor("#f0f0f0")),
                ("FONTNAME", (0, 0), (0, -1), "Helvetica-Bold"),
                ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
                ("FONTSIZE", (0, 0), (-1, -1), 9),
                ("ROWBACKGROUNDS", (0, 0), (-1, -1), [colors.white, HexColor("#f9f9f9")]),
            ]))
            story.append(meta_table)
            story.append(Spacer(1, 16))

            # Original text
            story.append(Paragraph("Original Text (OCR Output)", h1_style))
            story.append(HRFlowable(width="100%", thickness=0.5, color=colors.grey))
            story.append(Spacer(1, 6))
            ocr_text = data.get("ocr_text", "")
            for para in ocr_text.split("\n\n")[:20]:  # Limit for PDF size
                if para.strip():
                    safe_para = para.strip().replace("<", "&lt;").replace(">", "&gt;")
                    story.append(Paragraph(safe_para, body_style))

            story.append(Spacer(1, 12))

            # Translation
            story.append(Paragraph("Translated Text (English)", h1_style))
            story.append(HRFlowable(width="100%", thickness=0.5, color=colors.grey))
            story.append(Spacer(1, 6))
            translated = data.get("translated_text", "")
            for para in translated.split("\n\n")[:20]:
                if para.strip():
                    safe_para = para.strip().replace("<", "&lt;").replace(">", "&gt;")
                    story.append(Paragraph(safe_para, body_style))

            # Executive Summary & Risk Analysis
            summary_info = data.get("summary", {})
            risk_info = data.get("risk_analysis", {})
            if summary_info or risk_info:
                story.append(Spacer(1, 12))
                story.append(Paragraph("Intelligence & Risk Assessment", h1_style))
                if summary_info.get("short_summary"):
                    story.append(Paragraph(f"<b>Summary:</b> {summary_info.get('short_summary')}", body_style))
                if risk_info.get("risk_level"):
                    story.append(Paragraph(f"<b>Risk Level:</b> {risk_info.get('risk_level')} — {risk_info.get('explanation')}", body_style))

            # Insights
            insights = data.get("insights", [])
            if insights:
                story.append(Spacer(1, 10))
                story.append(Paragraph("AI Intelligence Insights", h1_style))
                for ins in insights:
                    story.append(Paragraph(f"• {ins}", body_style))

            doc.build(story)
            buf.seek(0)
            return buf.read()

        except ImportError:
            logger.warning("ReportLab not installed. Falling back to TXT.")
            return ExportService.export_txt(data)

    @staticmethod
    def export_csv(data: dict[str, Any]) -> bytes:
        """Generate structured CSV export."""
        import csv
        output = io.StringIO()
        writer = csv.writer(output)

        writer.writerow(["Field", "Value"])
        writer.writerow(["Generated At", datetime.now(timezone.utc).isoformat()])
        writer.writerow(["Source Language", data.get("source_language", "")])
        writer.writerow(["Target Language", "English"])
        writer.writerow(["Translation Model", data.get("translation_model", "")])
        writer.writerow(["Trust Score", data.get("trust_score", 0.0)])
        writer.writerow(["OCR Used", data.get("ocr_used", False)])
        writer.writerow(["OCR Text", data.get("ocr_text", "")])
        writer.writerow(["Translated Text", data.get("translated_text", "")])

        # Write entities
        entities = data.get("entities", [])
        for ent in entities:
            writer.writerow(["Entity", f"{ent.get('entity_type')}: {ent.get('text')} ({ent.get('label')})"])

        return output.getvalue().encode("utf-8")
