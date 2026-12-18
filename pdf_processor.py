"""PDF text extraction and chunking helpers."""
from pathlib import Path
import fitz


def extract_pdf_text(pdf_path: str | Path) -> str:
    """Extract selectable text from a PDF. Scanned PDFs need OCR separately."""
    path = Path(pdf_path)
    if not path.is_file():
        raise FileNotFoundError(f"PDF not found: {path}")
    if path.suffix.lower() != ".pdf":
        raise ValueError("Please upload a PDF file.")
    try:
        with fitz.open(path) as document:
            if document.is_encrypted:
                raise ValueError("This PDF is password-protected.")
            pages = [page.get_text("text") for page in document]
    except (fitz.FileDataError, RuntimeError) as exc:
        raise ValueError("The file is not a readable PDF.") from exc
    text = "\n".join(pages).strip()
    if not text:
        raise ValueError("No selectable text found. The PDF may be scanned; OCR is not included in this version.")
    return text


def chunk_text(text: str, max_chars: int = 9000) -> list[str]:
    """Split text into chunks without dropping characters."""
    if max_chars <= 0:
        raise ValueError("max_chars must be greater than zero")
    clean = text.strip()
    if not clean:
        return []
    return [clean[i:i + max_chars] for i in range(0, len(clean), max_chars)]
