from crewai import Task
from crewai import Agent


def create_resume_task(agent: Agent, resume_path: str) -> Task:
    return Task(
        description=(
            f"Read and parse the resume file located at: {resume_path}\n\n"
            "Extract the following information in a structured format:\n"
            "- Full name and contact details (email, phone, LinkedIn, GitHub)\n"
            "- Work experience (company, role, duration, key responsibilities, achievements)\n"
            "- Education (degree, institution, graduation year)\n"
            "- Technical skills and tools\n"
            "- Certifications and awards\n"
            "- Projects (name, description, technologies used, outcomes)\n"
            "- Any notable achievements or quantified metrics\n\n"
            "First use the appropriate reader tool (PDF or DOCX) based on the file extension, "
            "then use the Resume Extractor Tool to pull out structured data, "
            "then combine everything into a clean structured candidate profile."
        ),
        expected_output=(
            "A comprehensive, structured candidate profile containing all extracted "
            "resume information organized into clear sections: Contact Information, "
            "Work Experience (with dates), Education, Technical Skills, Certifications, "
            "Projects, and Key Achievements."
        ),
        agent=agent,
    )