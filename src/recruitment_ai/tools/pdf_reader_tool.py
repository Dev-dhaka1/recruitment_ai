import os
from crewai.tools import BaseTool
from pydantic import BaseModel, Field

try:
    import PyPDF2
except ImportError:
    PyPDF2 = None


class PDFReaderInput(BaseModel):
    file_path: str = Field(..., description="Absolute or relative path to the PDF file")


class PDFReaderTool(BaseTool):
    name: str = "PDF Resume Reader"
    description: str = (
        "Reads and extracts text content from a PDF file. "
        "Use this to read candidate resumes in PDF format. "
        "Input should be the file path to the PDF."
    )
    args_schema: type[BaseModel] = PDFReaderInput

    def _run(self, file_path: str) -> str:
        if PyPDF2 is None:
            return "Error: PyPDF2 is not installed. Run: pip install PyPDF2"

        if not os.path.exists(file_path):
            return f"Error: File not found at path: {file_path}"

        if not file_path.lower().endswith(".pdf"):
            return f"Error: File is not a PDF: {file_path}"

        try:
            text_content = []
            with open(file_path, "rb") as pdf_file:
                reader = PyPDF2.PdfReader(pdf_file)
                num_pages = len(reader.pages)

                for page_num in range(num_pages):
                    page = reader.pages[page_num]
                    page_text = page.extract_text()
                    if page_text:
                        text_content.append(f"--- Page {page_num + 1} ---\n{page_text}")

            if not text_content:
                return "Warning: No text could be extracted from this PDF. It may be image-based."

            full_text = "\n\n".join(text_content)
            return f"PDF Content from '{os.path.basename(file_path)}':\n\n{full_text}"

        except Exception as e:
            return f"Error reading PDF: {str(e)}"