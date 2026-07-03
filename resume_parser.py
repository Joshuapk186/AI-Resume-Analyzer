import pdfplumber
from docx import Document


def extract_pdf(pdf_file):
    text = ""

    with pdfplumber.open(pdf_file) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text()

            if page_text:
                text += page_text + "\n"

    return text


from docx import Document

def extract_docx(docx_file):
    doc = Document(docx_file)

    text = []

    # Read paragraphs
    for para in doc.paragraphs:
        if para.text.strip():
            text.append(para.text)

    # Read tables
    for table in doc.tables:
        for row in table.rows:
            for cell in row.cells:
                if cell.text.strip():
                    text.append(cell.text)

    return "\n".join(text)

def extract_text(uploaded_file):
    filename = uploaded_file.name.lower()

    if filename.endswith(".pdf"):
        return extract_pdf(uploaded_file)

    elif filename.endswith(".docx"):
        return extract_docx(uploaded_file)

    else:
        raise ValueError("Unsupported file type")