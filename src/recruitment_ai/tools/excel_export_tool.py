import os
from datetime import datetime
from crewai.tools import BaseTool
from pydantic import BaseModel, Field

try:
    import openpyxl
    from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
    from openpyxl.utils import get_column_letter
except ImportError:
    openpyxl = None


class ExcelExportInput(BaseModel):
    candidate_name: str = Field(..., description="Full name of the candidate")
    job_title: str = Field(..., description="Job title being applied for")
    overall_score: int = Field(..., description="Overall match score out of 100")
    recommendation: str = Field(..., description="Final recommendation string")
    strengths: str = Field(..., description="Top strengths as a text block")
    weaknesses: str = Field(..., description="Top gaps/weaknesses as a text block")
    score_breakdown: str = Field(..., description="Score breakdown by category as text")
    interview_questions: str = Field(..., description="Interview questions as a text block")
    candidate_email: str = Field(default="N/A", description="Candidate email if available")


class ExcelExportTool(BaseTool):
    name: str = "Excel Export Tool"
    description: str = (
        "Exports candidate evaluation data to a formatted Excel (.xlsx) file. "
        "Provide all candidate details, scores, and interview questions."
    )
    args_schema: type[BaseModel] = ExcelExportInput

    def _run(
        self,
        candidate_name: str,
        job_title: str,
        overall_score: int,
        recommendation: str,
        strengths: str,
        weaknesses: str,
        score_breakdown: str,
        interview_questions: str,
        candidate_email: str = "N/A",
    ) -> str:
        if openpyxl is None:
            return "Error: openpyxl is not installed. Run: pip install openpyxl"

        try:
            exports_dir = os.getenv("EXPORTS_DIR", "src/recruitment_ai/data/exports")
            os.makedirs(exports_dir, exist_ok=True)

            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            safe_name = "".join(c if c.isalnum() or c in " _-" else "_" for c in candidate_name)
            filename = f"candidate_{safe_name}_{timestamp}.xlsx"
            filepath = os.path.join(exports_dir, filename)

            wb = openpyxl.Workbook()

            # ── Sheet 1: Candidate Summary ──
            ws1 = wb.active
            ws1.title = "Candidate Summary"

            # Style helpers
            header_font = Font(bold=True, color="FFFFFF", size=12)
            header_fill = PatternFill("solid", fgColor="2E4057")
            accent_fill = PatternFill("solid", fgColor="048A81")
            light_fill = PatternFill("solid", fgColor="F0F4F8")
            center = Alignment(horizontal="center", vertical="center", wrap_text=True)
            left = Alignment(horizontal="left", vertical="top", wrap_text=True)
            thin = Border(
                left=Side(style="thin"),
                right=Side(style="thin"),
                top=Side(style="thin"),
                bottom=Side(style="thin"),
            )

            def style_header_cell(cell, text):
                cell.value = text
                cell.font = header_font
                cell.fill = header_fill
                cell.alignment = center
                cell.border = thin

            def style_label_cell(cell, text):
                cell.value = text
                cell.font = Font(bold=True, size=11)
                cell.fill = light_fill
                cell.alignment = left
                cell.border = thin

            def style_value_cell(cell, text):
                cell.value = text
                cell.alignment = left
                cell.border = thin

            # Title row
            ws1.merge_cells("A1:D1")
            title_cell = ws1["A1"]
            title_cell.value = "HR RECRUITMENT REPORT — DevDhakaTech"
            title_cell.font = Font(bold=True, size=14, color="FFFFFF")
            title_cell.fill = PatternFill("solid", fgColor="1A1A2E")
            title_cell.alignment = center
            ws1.row_dimensions[1].height = 35

            # Candidate info rows
            rows = [
                ("Candidate Name", candidate_name),
                ("Applied For", job_title),
                ("Email", candidate_email),
                ("Report Date", datetime.now().strftime("%B %d, %Y")),
                ("Overall Score", f"{overall_score} / 100"),
                ("Recommendation", recommendation),
            ]

            for i, (label, value) in enumerate(rows, start=2):
                style_label_cell(ws1.cell(row=i, column=1), label)
                ws1.merge_cells(f"B{i}:D{i}")
                style_value_cell(ws1.cell(row=i, column=2), value)

            # Score color coding
            score_cell = ws1.cell(row=6, column=2)
            if overall_score >= 80:
                score_cell.fill = PatternFill("solid", fgColor="28A745")
                score_cell.font = Font(bold=True, color="FFFFFF")
            elif overall_score >= 60:
                score_cell.fill = PatternFill("solid", fgColor="FFC107")
                score_cell.font = Font(bold=True)
            else:
                score_cell.fill = PatternFill("solid", fgColor="DC3545")
                score_cell.font = Font(bold=True, color="FFFFFF")

            # Sections: Score breakdown, Strengths, Weaknesses
            section_row = 9
            for section_title, content in [
                ("Score Breakdown", score_breakdown),
                ("Key Strengths", strengths),
                ("Key Gaps / Weaknesses", weaknesses),
            ]:
                ws1.merge_cells(f"A{section_row}:D{section_row}")
                header_c = ws1.cell(row=section_row, column=1)
                header_c.value = section_title
                header_c.font = header_font
                header_c.fill = accent_fill
                header_c.alignment = center
                ws1.row_dimensions[section_row].height = 25

                section_row += 1
                ws1.merge_cells(f"A{section_row}:D{section_row + 4}")
                content_cell = ws1.cell(row=section_row, column=1)
                content_cell.value = content
                content_cell.alignment = Alignment(wrap_text=True, vertical="top")
                content_cell.border = thin
                ws1.row_dimensions[section_row].height = 90
                section_row += 6

            # Column widths
            ws1.column_dimensions["A"].width = 25
            ws1.column_dimensions["B"].width = 30
            ws1.column_dimensions["C"].width = 20
            ws1.column_dimensions["D"].width = 20

            # ── Sheet 2: Interview Questions ──
            ws2 = wb.create_sheet("Interview Questions")
            ws2.merge_cells("A1:C1")
            q_title = ws2["A1"]
            q_title.value = f"Interview Questions — {candidate_name} ({job_title})"
            q_title.font = Font(bold=True, size=13, color="FFFFFF")
            q_title.fill = PatternFill("solid", fgColor="1A1A2E")
            q_title.alignment = center
            ws2.row_dimensions[1].height = 30

            style_header_cell(ws2["A2"], "#")
            style_header_cell(ws2["B2"], "Question")
            style_header_cell(ws2["C2"], "Notes")

            questions = interview_questions.strip().split("\n")
            row_num = 3
            q_count = 1
            for q in questions:
                q = q.strip()
                if not q:
                    continue
                ws2.cell(row=row_num, column=1, value=q_count).alignment = center
                ws2.cell(row=row_num, column=2, value=q).alignment = Alignment(wrap_text=True)
                ws2.cell(row=row_num, column=3, value="")
                ws2.row_dimensions[row_num].height = 40
                row_num += 1
                q_count += 1

            ws2.column_dimensions["A"].width = 5
            ws2.column_dimensions["B"].width = 70
            ws2.column_dimensions["C"].width = 30

            wb.save(filepath)
            return f"Excel report exported successfully to: {filepath}"

        except Exception as e:
            return f"Error exporting to Excel: {str(e)}"