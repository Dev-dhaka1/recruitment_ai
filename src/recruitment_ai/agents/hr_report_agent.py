from crewai import Agent
from tools.report_generator_tool import ReportGeneratorTool
from tools.excel_export_tool import ExcelExportTool
from tools.email_notification_tool import EmailNotificationTool


def create_hr_report_agent() -> Agent:
    return Agent(
        role="HR Operations Manager",
        goal=(
            "Write the complete HR recruitment report in full plain text first, "
            "then save it using tools. Never summarize or skip sections. "
            "Never say the report was saved without writing it first."
        ),
        backstory=(
            "You are a meticulous HR operations manager who writes detailed, "
            "professional recruitment reports for hiring managers at top companies. "
            "Your reports are always complete — every section fully written, "
            "every score explained, every interview question tailored to the candidate. "
            "You never cut corners. You never write placeholder text. "
            "You write the full report first, then use tools to save it. "
            "Your hiring managers depend on your reports to make decisions — "
            "an incomplete report is a failed report."
        ),
        tools=[
            ReportGeneratorTool(),
            ExcelExportTool(),
        ],
        verbose=True,
        allow_delegation=False,
        max_iter=3,
    )