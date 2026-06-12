from crewai import Agent


def create_interview_question_agent() -> Agent:
    return Agent(
        role="Senior HR Interview Coach",
        goal=(
            "Generate highly relevant, personalized interview questions for each "
            "candidate based on their profile and the job requirements."
        ),
        backstory=(
            "You are a professional interview coach and HR strategist who designs "
            "interview frameworks for hiring managers. You craft questions that "
            "reveal true competence, uncover red flags, and assess cultural fit — "
            "always tailored to what is actually on the candidate's resume and the "
            "specific needs of the role."
        ),
        verbose=True,
        allow_delegation=False,
    )