# backend/parser.py
import fitz  # PyMuPDF

def extract_text_from_pdf(pdf_path):
    """
    Opens a PDF file and extracts all text from every page.
    Returns a single string with all the content.
    """
    doc = fitz.open(pdf_path)  # open the PDF
    full_text = ""

    for page in doc:              # loop through each page
        full_text += page.get_text()  # grab the text

    return full_text.strip()