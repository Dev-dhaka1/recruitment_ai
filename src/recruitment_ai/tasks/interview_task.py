from crewai import Task
from crewai import Agent


def create_interview_task(agent: Agent, job_description: str) -> Task:
    return Task(
        description=(
            "Based on the candidate profile and scoring from previous agents, "
            "and the following job description:\n\n"
            f"JOB DESCRIPTION:\n{job_description}\n\n"
            "Generate a personalized interview question set. Include:\n"
            "- 3 behavioral questions (STAR format — 'Tell me about a time...')\n"
            "- 4 technical questions tailored to the candidate's specific stack\n"
            "- 2 role-specific questions about the actual job responsibilities\n"
            "- 1 motivation/culture question\n"
            "- 1 red flag question IF the scoring agent found gaps or inconsistencies "
            "(skip otherwise)\n\n"
            "Each question must include:\n"
            "  [Category] The question itself\n"
            "  → What this assesses: (one line)\n\n"
            "Make questions specific to this candidate, not generic."
        ),
        expected_output=(
            "A numbered list of 10-11 interview questions, each clearly labeled with "
            "its category (Behavioral / Technical / Role-Specific / Motivation / Red Flag) "
            "and a one-line note on what competency or trait it is designed to assess."
        ),
        agent=agent,
        context=[],  # Will be updated in crew.py
    )