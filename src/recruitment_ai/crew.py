from crewai import Crew, Process

from agents.resume_parser_agent import create_resume_parser_agent
from agents.candidate_scoring_agent import create_candidate_scoring_agent
from agents.interview_question_agent import create_interview_question_agent
from agents.hr_report_agent import create_hr_report_agent

from tasks.resume_task import create_resume_task
from tasks.scoring_task import create_scoring_task
from tasks.interview_task import create_interview_task
from tasks.report_task import create_report_task


def build_recruitment_crew(
    resume_path: str,
    job_title: str,
    job_description: str,
    candidate_name: str,
    send_email: bool = False,
    hr_email: str = "",
) -> Crew:
    """
    Builds and returns the Recruitment AI Crew.
    Sequential process: Parse → Score → Interview Questions → Report
    """

    # Instantiate agents
    resume_agent = create_resume_parser_agent()
    scoring_agent = create_candidate_scoring_agent()
    interview_agent = create_interview_question_agent()
    report_agent = create_hr_report_agent()

    # Create tasks
    resume_task = create_resume_task(
        agent=resume_agent,
        resume_path=resume_path,
    )

    scoring_task = create_scoring_task(
        agent=scoring_agent,
        job_description=job_description,
    )
    scoring_task.context = [resume_task]

    interview_task = create_interview_task(
        agent=interview_agent,
        job_description=job_description,
    )
    interview_task.context = [resume_task, scoring_task]

    report_task = create_report_task(
        agent=report_agent,
        job_title=job_title,
        job_description=job_description,
        candidate_name=candidate_name,
        send_email=send_email,
        hr_email=hr_email,
    )
    report_task.context = [resume_task, scoring_task, interview_task]

    # Build crew
    crew = Crew(
        agents=[resume_agent, scoring_agent, interview_agent, report_agent],
        tasks=[resume_task, scoring_task, interview_task, report_task],
        process=Process.sequential,
        verbose=True,
    )

    return crew