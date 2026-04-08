from pypdf import PdfReader

def load_pdf(file_path):
<<<<<<< HEAD
    """
    Extract text from a PDF file.
    First tries pypdf (works for text-based PDFs).
    Falls back to pdfplumber for more complex layouts.
    Falls back to pytesseract OCR for scanned/image-based PDFs.
    """
    # --- Attempt 1: pypdf ---
    try:
        reader = PdfReader(file_path)
        text = ""
        for page in reader.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text
        if text.strip():
            return text
    except Exception:
        pass

    # --- Attempt 2: pdfplumber (handles complex layouts better) ---
    try:
        import pdfplumber
        text = ""
        with pdfplumber.open(file_path) as pdf:
            for page in pdf.pages:
                page_text = page.extract_text()
                if page_text:
                    text += page_text
        if text.strip():
            return text
    except Exception:
        pass

    # --- Attempt 3: OCR with pytesseract (for scanned/image-based PDFs) ---
    try:
        import pytesseract
        from pdf2image import convert_from_path
        images = convert_from_path(file_path)
        text = ""
        for img in images:
            text += pytesseract.image_to_string(img)
        if text.strip():
            return text
    except Exception:
        pass

    # All methods failed
    return ""
=======
    reader = PdfReader(file_path)
    text = ""
    
    for page in reader.pages:
        text += page.extract_text()
    
    return text
>>>>>>> c56bc468bffac61b560bdb9ff89c97d9dde99892


def load_txt(file_path):
    with open(file_path, "r", encoding="utf-8") as f:
        return f.read()