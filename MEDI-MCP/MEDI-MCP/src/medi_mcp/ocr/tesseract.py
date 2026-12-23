import pytesseract
from PIL import Image
from config.settings import settings


def run_tesseract_ocr(image: Image.Image) -> str:
    """Run Tesseract OCR with timeout guard."""
    text = pytesseract.image_to_string(
        image,
        timeout=settings.tesseract_timeout_sec,
    )
    return text.strip()
