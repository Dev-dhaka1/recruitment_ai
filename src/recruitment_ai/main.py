import os
import sys
from dotenv import load_dotenv
from crew import build_recruitment_crew

load_dotenv()


def print_banner():
    print("""
╔══════════════════════════════════════════════════════════════╗
║           🤖 RECRUITMENT AI ASSISTANT                        ║
║           Powered by CrewAI — Built by DevDhakaTech          ║
╚══════════════════════════════════════════════════════════════╝
""")


def get_resume_path() -> str:
    resume_dir = os.getenv("RESUME_DIR", "src/recruitment_ai/data/resumes")
    print(f"\n📁 Resume directory: {resume_dir}")

    if not os.path.exists(resume_dir):
        os.makedirs(resume_dir, exist_ok=True)
        print(f"   Created directory: {resume_dir}")

    # List available resumes
    resumes = [
        f for f in os.listdir(resume_dir)
        if f.lower().endswith((".pdf", ".docx"))
    ]

    if resumes:
        print("\n   Available resumes:")
        for i, r in enumerate(resumes, 1):
            print(f"   {i}. {r}")
        print()

    resume_path = input("Enter the full path to the resume file: ").strip()

    if not resume_path and resumes:
        # Allow selecting by number
        choice = input(
            f"Or enter a number (1-{len(resumes)}) to select from above: "
        ).strip()
        if choice.isdigit() and 1 <= int(choice) <= len(resumes):
            resume_path = os.path.join(resume_dir, resumes[int(choice) - 1])

    if not os.path.exists(resume_path):
        print(f"\n❌ Error: File not found: {resume_path}")
        sys.exit(1)

    return resume_path


def get_candidate_name(resume_path: str) -> str:
    filename = os.path.splitext(os.path.basename(resume_path))[0]
    suggested = filename.replace("_", " ").replace("-", " ").title()
    name = input(f"Candidate name (press Enter to use '{suggested}'): ").strip()
    return name if name else suggested


def get_job_description() -> tuple[str, str]:
    print("\n📋 Job Description Setup")
    print("   Option 1: Enter job title and paste description")
    print("   Option 2: Load from a .txt file\n")

    choice = input("Choose option (1 or 2): ").strip()

    job_title = input("\nJob Title: ").strip()

    if choice == "2":
        jd_path = input("Path to job description .txt file: ").strip()
        if os.path.exists(jd_path):
            with open(jd_path, "r", encoding="utf-8") as f:
                job_description = f.read()
            print(f"✅ Loaded JD from: {jd_path}")
        else:
            print(f"❌ File not found: {jd_path}. Switching to manual input.")
            choice = "1"

    if choice != "2":
        print("\nPaste the job description below.")
        print("When done, enter a single line with just 'END' and press Enter:\n")
        lines = []
        while True:
            line = input()
            if line.strip().upper() == "END":
                break
            lines.append(line)
        job_description = "\n".join(lines)

    return job_title, job_description


def get_email_settings() -> tuple[bool, str]:
    send = input("\n📧 Send report via email? (y/n): ").strip().lower()
    if send == "y":
        hr_email = input("HR Manager email address: ").strip()
        return True, hr_email
    return False, ""


def main():
    print_banner()

    # Validate model config
    if not os.getenv("OPENAI_API_KEY") and not os.getenv("GROQ_API_KEY"):
        print("⚠️  Warning: No API key found. Set OPENAI_API_KEY or GROQ_API_KEY in .env")
        sys.exit(1)

    # Collect inputs
    resume_path = get_resume_path()
    candidate_name = get_candidate_name(resume_path)
    job_title, job_description = get_job_description()
    send_email, hr_email = get_email_settings()

    if not job_description.strip():
        print("❌ Error: Job description cannot be empty.")
        sys.exit(1)

    print(f"""
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
  🚀 Starting Recruitment AI Analysis
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
  Candidate : {candidate_name}
  Resume    : {resume_path}
  Role      : {job_title}
  Email     : {'Yes → ' + hr_email if send_email else 'No'}
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
""")

    try:
        crew = build_recruitment_crew(
            resume_path=resume_path,
            job_title=job_title,
            job_description=job_description,
            candidate_name=candidate_name,
            send_email=send_email,
            hr_email=hr_email,
        )

        result = crew.kickoff()

        print("""
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
  ✅ ANALYSIS COMPLETE
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
""")
        print(result)

        print(f"""
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
  📁 Output Files
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
  Reports : {os.getenv('REPORTS_DIR', 'src/recruitment_ai/data/reports')}
  Exports : {os.getenv('EXPORTS_DIR', 'src/recruitment_ai/data/exports')}
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
""")

    except KeyboardInterrupt:
        print("\n\n⚠️  Process interrupted by user.")
        sys.exit(0)
    except Exception as e:
        print(f"\n❌ Error during analysis: {str(e)}")
        raise


if __name__ == "__main__":
    main()