from pypdf import PdfReader
import io


def extract_resume_text(pdf_file):

    reader = PdfReader(io.BytesIO(pdf_file.read()))

    resume_text = ""

    for page in reader.pages:
        text = page.extract_text()

        if text:
            resume_text += text + "\n"

    if not resume_text.strip():
        raise ValueError("No readable text found in the PDF.")

    return resume_text