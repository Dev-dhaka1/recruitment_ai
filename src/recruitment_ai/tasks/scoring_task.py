from crewai import Task
from crewai import Agent


def create_scoring_task(agent: Agent, job_description: str) -> Task:
    return Task(
        description=(
            "Using the candidate profile extracted by the Resume Parser Agent, "
            "evaluate and score the candidate against the following job description:\n\n"
            f"JOB DESCRIPTION:\n{job_description}\n\n"
            "Score the candidate from 0 to 100 using this breakdown:\n"
            "- Technical Skills Match: up to 35 points\n"
            "- Years of Experience: up to 20 points\n"
            "- Education: up to 15 points\n"
            "- Relevant Projects/Achievements: up to 15 points\n"
            "- Soft Skills & Communication: up to 10 points\n"
            "- Certifications & Extras: up to 5 points\n\n"
            "Be objective, specific, and reference exact items from both the resume and JD."
        ),
        expected_output=(
            "A detailed scoring report containing:\n"
            "1. Overall Score (0-100)\n"
            "2. Score breakdown by category with points earned\n"
            "3. Top 3 strengths with specific evidence from the resume\n"
            "4. Top 3 gaps or weaknesses relative to the JD\n"
            "5. Final recommendation: Strongly Recommend / Recommend / Maybe / Do Not Recommend\n"
            "6. One paragraph justification for the recommendation"
        ),
        agent=agent,
        context=[],  # Will be updated in crew.py
    )