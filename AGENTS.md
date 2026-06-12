# Recruitment AI — Agent Overview

## Agents

### 1. Resume Parser Agent
- **Role:** Senior Resume Analyst
- **Goal:** Extract structured information from resumes (PDF/DOCX)
- **Tools:** PDFReaderTool, DocxReaderTool, ResumeExtractorTool

### 2. Candidate Scoring Agent
- **Role:** Technical Recruitment Specialist
- **Goal:** Score candidates against a job description (0–100)
- **Tools:** None (uses extracted resume data + JD)

### 3. Interview Question Agent
- **Role:** Senior HR Interview Coach
- **Goal:** Generate tailored interview questions per candidate
- **Tools:** None (uses candidate profile + JD)

### 4. HR Report Agent
- **Role:** HR Operations Manager
- **Goal:** Compile a final structured HR report
- **Tools:** ReportGeneratorTool, ExcelExportTool, EmailNotificationTool

## Flow
Resume Upload → Parse → Score → Interview Questions → Final Report → Excel Export → (Optional Email)