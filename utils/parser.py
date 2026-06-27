from pathlib import Path

from pdfminer.high_level import extract_text

from docx import Document


def extract_pdf(file_path):

    return extract_text(file_path)


def extract_docx(file_path):

    document = Document(file_path)

    text = []

    for para in document.paragraphs:

        text.append(para.text)

    return "\n".join(text)


def extract_txt(file_path):

    with open(file_path, "r", encoding="utf-8") as f:

        return f.read()


def parse_resume(file_path):

    extension = Path(file_path).suffix.lower()

    if extension == ".pdf":

        return extract_pdf(file_path)

    elif extension == ".docx":

        return extract_docx(file_path)

    elif extension == ".txt":

        return extract_txt(file_path)

    else:

        raise ValueError("Unsupported File Format")