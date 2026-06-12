import os
from crewai.tools import BaseTool
from pydantic import BaseModel, Field

try:
    from docx import Document
except ImportError:
    Document = None


class DocxReaderInput(BaseModel):
    file_path: str = Field(..., description="Absolute or relative path to the DOCX file")


class DocxReaderTool(BaseTool):
    name: str = "DOCX Resume Reader"
    description: str = (
        "Reads and extracts text content from a Microsoft Word (.docx) file. "
        "Use this to read candidate resumes in DOCX format. "
        "Input should be the file path to the DOCX file."
    )
    args_schema: type[BaseModel] = DocxReaderInput

    def _run(self, file_path: str) -> str:
        if Document is None:
            return "Error: python-docx is not installed. Run: pip install python-docx"

        if not os.path.exists(file_path):
            return f"Error: File not found at path: {file_path}"

        if not file_path.lower().endswith(".docx"):
            return f"Error: File is not a DOCX: {file_path}"

        try:
            doc = Document(file_path)
            content_parts = []

            # Extract paragraphs
            paragraphs = [p.text.strip() for p in doc.paragraphs if p.text.strip()]
            if paragraphs:
                content_parts.append("=== Document Content ===")
                content_parts.extend(paragraphs)

            # Extract tables
            for i, table in enumerate(doc.tables):
                content_parts.append(f"\n=== Table {i + 1} ===")
                for row in table.rows:
                    row_text = " | ".join(
                        cell.text.strip() for cell in row.cells if cell.text.strip()
                    )
                    if row_text:
                        content_parts.append(row_text)

            if not content_parts:
                return "Warning: No text content found in this DOCX file."

            full_text = "\n".join(content_parts)
            return f"DOCX Content from '{os.path.basename(file_path)}':\n\n{full_text}"

        except Exception as e:
            return f"Error reading DOCX: {str(e)}"