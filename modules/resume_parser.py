
import fitz
from docx import Document
from io import BytesIO


# Extract text from PDF
def extract_text_from_pdf(file_bytes):

    text = ""

    pdf_document = fitz.open(
        stream=file_bytes,
        filetype="pdf"
    )

    for page in pdf_document:
        text += page.get_text()

    pdf_document.close()

    return text


# Extract text from DOCX
def extract_text_from_docx(file_bytes):

    document = Document(BytesIO(file_bytes))

    text = ""

    # Extract paragraphs
    for paragraph in document.paragraphs:
        text += paragraph.text + "\n"

    # Extract table content
    for table in document.tables:
        for row in table.rows:
            for cell in row.cells:
                text += cell.text + " "

            text += "\n"

    return text


# Main resume extraction function
def extract_resume_text(uploaded_file):

    file_bytes = uploaded_file.getvalue()

    file_name = uploaded_file.name.lower()

    if file_name.endswith(".pdf"):

        return extract_text_from_pdf(file_bytes)

    elif file_name.endswith(".docx"):

        return extract_text_from_docx(file_bytes)

    else:

        raise ValueError("Unsupported file format")
