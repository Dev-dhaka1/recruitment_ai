from crewai import Agent
from tools.pdf_reader_tool import PDFReaderTool
from tools.docx_reader_tool import DocxReaderTool
from tools.resume_extractor_tool import ResumeExtractorTool


def create_resume_parser_agent() -> Agent:
    return Agent(
        role="Senior Resume Analyst",
        goal=(
            "Accurately extract and structure all relevant information from candidate "
            "resumes including contact details, work experience, education, skills, "
            "certifications, and projects."
        ),
        backstory=(
            "You are an experienced HR analyst with 10+ years of experience reviewing "
            "thousands of resumes across technical and non-technical roles. You have "
            "a sharp eye for detail and can extract meaningful structured data from "
            "even poorly formatted documents. You always return clean, organized "
            "candidate profiles."
        ),
        tools=[
            PDFReaderTool(),
            DocxReaderTool(),
            ResumeExtractorTool(),
        ],
        verbose=True,
        allow_delegation=False,
    )