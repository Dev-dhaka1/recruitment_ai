import re
from crewai.tools import BaseTool
from pydantic import BaseModel, Field


class ResumeExtractorInput(BaseModel):
    raw_text: str = Field(..., description="Raw text content extracted from a resume")


class ResumeExtractorTool(BaseTool):
    name: str = "Resume Information Extractor"
    description: str = (
        "Extracts and structures key information from raw resume text. "
        "Identifies email addresses, phone numbers, LinkedIn URLs, skills, "
        "and other structured data. Pass in the raw text from a PDF or DOCX reader."
    )
    args_schema: type[BaseModel] = ResumeExtractorInput

    def _run(self, raw_text: str) -> str:
        if not raw_text or not raw_text.strip():
            return "Error: No text provided for extraction."

        extracted = {}

        # Extract email
        email_pattern = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'
        emails = re.findall(email_pattern, raw_text)
        extracted["emails"] = list(set(emails)) if emails else []

        # Extract phone numbers
        phone_pattern = r'(\+?[\d\s\-\(\)]{10,15})'
        phones = re.findall(phone_pattern, raw_text)
        cleaned_phones = [p.strip() for p in phones if len(re.sub(r'\D', '', p)) >= 10]
        extracted["phones"] = list(set(cleaned_phones[:3])) if cleaned_phones else []

        # Extract LinkedIn URL
        linkedin_pattern = r'linkedin\.com/in/[A-Za-z0-9\-_%]+'
        linkedin = re.findall(linkedin_pattern, raw_text, re.IGNORECASE)
        extracted["linkedin"] = linkedin[0] if linkedin else None

        # Extract GitHub URL
        github_pattern = r'github\.com/[A-Za-z0-9\-_%]+'
        github = re.findall(github_pattern, raw_text, re.IGNORECASE)
        extracted["github"] = github[0] if github else None

        # Common tech skills detection
        tech_skills = [
            "Python", "JavaScript", "TypeScript", "Java", "C++", "C#", "Go", "Rust",
            "React", "Vue", "Angular", "Node.js", "FastAPI", "Django", "Flask",
            "PostgreSQL", "MySQL", "MongoDB", "Redis", "SQLite",
            "Docker", "Kubernetes", "AWS", "GCP", "Azure", "CI/CD",
            "Git", "Linux", "REST", "GraphQL", "gRPC",
            "TensorFlow", "PyTorch", "Scikit-learn", "Pandas", "NumPy",
            "LangChain", "CrewAI", "OpenAI", "Machine Learning", "AI", "NLP",
            "HTML", "CSS", "SQL", "Bash", "PowerShell", "Terraform", "Ansible"
        ]

        found_skills = [
            skill for skill in tech_skills
            if re.search(r'\b' + re.escape(skill) + r'\b', raw_text, re.IGNORECASE)
        ]
        extracted["detected_tech_skills"] = found_skills

        # Detect years of experience mentions
        exp_pattern = r'(\d+)\+?\s*years?\s*(of\s*)?(experience|exp)'
        exp_matches = re.findall(exp_pattern, raw_text, re.IGNORECASE)
        extracted["experience_mentions"] = [m[0] + " years" for m in exp_matches]

        # Build summary string
        summary_lines = [
            "=== EXTRACTED RESUME DATA ===",
            f"Emails Found: {', '.join(extracted['emails']) if extracted['emails'] else 'None'}",
            f"Phone Numbers: {', '.join(extracted['phones']) if extracted['phones'] else 'None'}",
            f"LinkedIn: {extracted['linkedin'] or 'Not found'}",
            f"GitHub: {extracted['github'] or 'Not found'}",
            f"Detected Tech Skills: {', '.join(extracted['detected_tech_skills']) if extracted['detected_tech_skills'] else 'None detected'}",
            f"Experience Mentions: {', '.join(extracted['experience_mentions']) if extracted['experience_mentions'] else 'None detected'}",
            "",
            "Note: Full profile extraction (work history, education, projects) "
            "is performed by the Resume Parser Agent using the full raw text.",
        ]

        return "\n".join(summary_lines)