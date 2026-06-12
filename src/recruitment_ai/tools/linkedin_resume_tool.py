from crewai.tools import BaseTool
from pydantic import BaseModel, Field


class LinkedInResumeInput(BaseModel):
    linkedin_url: str = Field(..., description="LinkedIn profile URL of the candidate")


class LinkedInResumeTool(BaseTool):
    name: str = "LinkedIn Resume Tool"
    description: str = (
        "Placeholder tool for LinkedIn profile data extraction. "
        "In production, this would use the LinkedIn API or a scraping service. "
        "Currently returns a structured prompt for manual LinkedIn data input."
    )
    args_schema: type[BaseModel] = LinkedInResumeInput

    def _run(self, linkedin_url: str) -> str:
        return f"""
LinkedIn Resume Tool — Notice:

Direct LinkedIn scraping requires LinkedIn API access or a third-party service.

Profile URL provided: {linkedin_url}

To use LinkedIn data in this workflow:
1. Manually export the LinkedIn profile as a PDF (LinkedIn → Profile → More → Save to PDF)
2. Place the exported PDF in the resumes directory
3. Use the PDF Reader Tool to process it

Alternatively, integrate with:
- Proxycurl API (https://nubela.co/proxycurl) — paid LinkedIn data API
- PhantomBuster LinkedIn Agent — automation-based extraction

For now, please provide a PDF or DOCX resume file to proceed.
"""