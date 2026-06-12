# 🤖 Recruitment AI Assistant
**Built by DevDhakaTech | Powered by CrewAI**

A production-ready AI recruitment assistant that automatically analyzes resumes, 
scores candidates, generates interview questions, and produces HR reports — 
saving recruiters hours of manual screening time.

---

## What It Does

1. **Reads resumes** — PDF and DOCX support
2. **Extracts candidate info** — skills, experience, education, projects
3. **Scores candidates** — 0-100 match score against the job description
4. **Identifies strengths & gaps** — specific, evidence-based analysis
5. **Generates interview questions** — personalized to the candidate's profile
6. **Creates an HR report** — professional, hiring-manager ready
7. **Exports to Excel** — structured data for tracking multiple candidates
8. **Emails the report** — optional delivery to HR manager

---

## Setup

### 1. Install dependencies
```bash
pip install crewai[tools] python-dotenv PyPDF2 python-docx openpyxl pandas
```

### 2. Configure your `.env`
```env
OPENAI_API_KEY=your_key_here
MODEL=gpt-4o-mini
```

### 3. Add a resume
Place a `.pdf` or `.docx` resume in:
```
src/recruitment_ai/data/resumes/
```

### 4. Run
```bash
cd src/recruitment_ai
python main.py
```

---

## Project Structure

```
recruitment_ai/
├── knowledge/          # Hiring guidelines, scoring rules, interview templates
├── src/recruitment_ai/
│   ├── main.py         # Entry point (CLI)
│   ├── crew.py         # Crew assembly
│   ├── agents/         # 4 specialized agents
│   ├── tasks/          # 4 tasks (one per agent)
│   ├── tools/          # 7 custom tools
│   ├── config/         # agents.yaml, tasks.yaml
│   └── data/           # resumes/, reports/, exports/
```

---

## Agents

| Agent | Role | Tools |
|-------|------|-------|
| Resume Parser | Extracts structured info from resumes | PDF Reader, DOCX Reader, Extractor |
| Candidate Scorer | Scores against JD (0-100) | — |
| Interview Coach | Generates personalized questions | — |
| HR Report Manager | Compiles and saves final report | Report Generator, Excel Export, Email |

---

## Output Files

- **`data/reports/`** — `.txt` HR report for each candidate
- **`data/exports/`** — `.xlsx` structured Excel summary

---

## Pricing Suggestion (for selling to recruiters)

| Package | Price | Includes |
|---------|-------|---------|
| Starter | ₹8,000 setup + ₹2,000/mo | Single role, 10 resumes/mo |
| Professional | ₹15,000 setup + ₹4,000/mo | Multi-role, 50 resumes/mo, email delivery |
| Agency | ₹25,000 setup + ₹8,000/mo | Unlimited, custom branding, priority support |