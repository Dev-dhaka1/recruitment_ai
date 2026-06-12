import os
from datetime import datetime
from crewai.tools import BaseTool
from pydantic import BaseModel, Field


class ReportGeneratorInput(BaseModel):
    report_content: str = Field(..., description="The full report content as a string")
    candidate_name: str = Field(..., description="Name of the candidate for the filename")
    job_title: str = Field(..., description="Job title being applied for")


class ReportGeneratorTool(BaseTool):
    name: str = "HR Report Generator"
    description: str = (
        "Saves the final HR recruitment report as a formatted .txt file. "
        "Provide the full report content, candidate name, and job title."
    )
    args_schema: type[BaseModel] = ReportGeneratorInput

    def _run(self, report_content: str, candidate_name: str, job_title: str) -> str:
        try:
            reports_dir = os.getenv("REPORTS_DIR", "src/recruitment_ai/data/reports")
            os.makedirs(reports_dir, exist_ok=True)

            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            safe_name = "".join(c if c.isalnum() or c in " _-" else "_" for c in candidate_name)
            safe_title = "".join(c if c.isalnum() or c in " _-" else "_" for c in job_title)
            filename = f"report_{safe_name}_{safe_title}_{timestamp}.txt"
            filepath = os.path.join(reports_dir, filename)

            header = f"""
╔══════════════════════════════════════════════════════════════╗
║              HR RECRUITMENT REPORT — DevDhakaTech            ║
╚══════════════════════════════════════════════════════════════╝

Candidate : {candidate_name}
Position  : {job_title}
Generated : {datetime.now().strftime("%B %d, %Y at %I:%M %p")}

{"=" * 64}

"""
            full_report = header + report_content

            with open(filepath, "w", encoding="utf-8") as f:
                f.write(full_report)

            return f"Report saved successfully to: {filepath}"

        except Exception as e:
            return f"Error saving report: {str(e)}"