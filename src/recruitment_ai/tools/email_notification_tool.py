import os
from crewai.tools import BaseTool
from pydantic import BaseModel, Field

try:
    import resend
except ImportError:
    resend = None


class EmailNotificationInput(BaseModel):
    recipient_email: str = Field(..., description="Email address of the HR manager")
    candidate_name: str = Field(..., description="Name of the candidate")
    job_title: str = Field(..., description="Job title applied for")
    overall_score: int = Field(..., description="Overall match score out of 100")
    recommendation: str = Field(..., description="Final recommendation")
    report_file_path: str = Field(..., description="Full path to the report file")


class EmailNotificationTool(BaseTool):
    name: str = "Email Notification Tool"
    description: str = (
        "Sends an email to the HR manager with the recruitment report summary. "
        "Uses Resend email platform. Provide recipient email, candidate details, "
        "score, recommendation, and report file path."
    )
    args_schema: type[BaseModel] = EmailNotificationInput

    def _run(
        self,
        recipient_email: str,
        candidate_name: str,
        job_title: str,
        overall_score: int,
        recommendation: str,
        report_file_path: str,
    ) -> str:
        if resend is None:
            return "Error: resend is not installed. Run: pip install resend"

        api_key = os.getenv("RESEND_API_KEY")
        sender_email = os.getenv("EMAIL_SENDER", "onboarding@resend.dev")

        if not api_key:
            return "Error: RESEND_API_KEY not set in .env file."

        resend.api_key = api_key

        # Score color
        if overall_score >= 80:
            score_color = "#28A745"
        elif overall_score >= 60:
            score_color = "#FFC107"
        else:
            score_color = "#DC3545"

        # Read report content if file exists
        report_preview = ""
        if os.path.exists(report_file_path):
            try:
                with open(report_file_path, "r", encoding="utf-8") as f:
                    content = f.read()
                    # Show first 1000 chars as preview
                    report_preview = content[:1000] + "..." if len(content) > 1000 else content
            except Exception:
                report_preview = "Report file could not be read."
        else:
            report_preview = "Report file not found."

        html_body = f"""
<html>
<body style="font-family: Arial, sans-serif; max-width: 650px; margin: 0 auto; padding: 20px;">

  <div style="background: #1A1A2E; padding: 25px; border-radius: 10px 10px 0 0; text-align: center;">
    <h1 style="color: white; margin: 0; font-size: 22px;">🤖 Recruitment AI Report</h1>
    <p style="color: #aaa; margin: 8px 0 0; font-size: 13px;">Powered by DevDhakaTech</p>
  </div>

  <div style="border: 1px solid #ddd; padding: 25px; border-radius: 0 0 10px 10px;">
    <p style="font-size: 15px;">Hello,</p>
    <p>A candidate evaluation has been completed. Here is your summary:</p>

    <table style="width: 100%; border-collapse: collapse; margin: 20px 0; font-size: 14px;">
      <tr style="background: #f5f5f5;">
        <td style="padding: 12px; font-weight: bold; border: 1px solid #ddd; width: 35%;">Candidate</td>
        <td style="padding: 12px; border: 1px solid #ddd;">{candidate_name}</td>
      </tr>
      <tr>
        <td style="padding: 12px; font-weight: bold; border: 1px solid #ddd;">Position</td>
        <td style="padding: 12px; border: 1px solid #ddd;">{job_title}</td>
      </tr>
      <tr style="background: #f5f5f5;">
        <td style="padding: 12px; font-weight: bold; border: 1px solid #ddd;">Match Score</td>
        <td style="padding: 12px; border: 1px solid #ddd;">
          <span style="background: {score_color}; color: white; padding: 4px 14px;
                border-radius: 20px; font-weight: bold; font-size: 15px;">
            {overall_score} / 100
          </span>
        </td>
      </tr>
      <tr>
        <td style="padding: 12px; font-weight: bold; border: 1px solid #ddd;">Recommendation</td>
        <td style="padding: 12px; border: 1px solid #ddd;"><strong>{recommendation}</strong></td>
      </tr>
    </table>

    <div style="background: #f9f9f9; border-left: 4px solid #1A1A2E;
                padding: 15px; border-radius: 4px; margin: 20px 0;">
      <p style="font-weight: bold; margin: 0 0 10px;">Report Preview:</p>
      <pre style="font-size: 12px; white-space: pre-wrap; color: #444; margin: 0;">{report_preview}</pre>
    </div>

    <p style="color: #666; font-size: 13px; margin-top: 25px;">
      — Recruitment AI Assistant by DevDhakaTech<br>
      <a href="https://linkedin.com/in/dev-dhaka-493609381">LinkedIn</a> |
      <a href="https://github.com/Dev-dhaka1">GitHub</a>
    </p>
  </div>

</body>
</html>
"""

        try:
            params = {
                "from": f"Recruitment AI <{sender_email}>",
                "to": [recipient_email],
                "subject": f"[Recruitment AI] {candidate_name} — {job_title} | Score: {overall_score}/100",
                "html": html_body,
            }

            email = resend.Emails.send(params)
            return f"Email sent successfully! Message ID: {email['id']}"

        except Exception as e:
            return f"Error sending email via Resend: {str(e)}"