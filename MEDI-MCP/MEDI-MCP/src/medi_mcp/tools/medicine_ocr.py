import pytesseract
from src.medi_mcp.ocr.preprocess import preprocess_for_ocr
from src.medi_mcp.ocr.tesseract import run_tesseract_ocr
from src.medi_mcp.ocr.validator import decode_and_validate_image


def extract_medicine_info_text(base64_image: str) -> str:
    """Validate image, run Tesseract OCR, and return safe text output."""
    try:
        image = decode_and_validate_image(base64_image)
        prepared = preprocess_for_ocr(image)
        extracted_text = run_tesseract_ocr(prepared)
        if not extracted_text:
            return "No readable medicine text found in the image."
        return extracted_text
    except ValueError as exc:
        return f"Input error: {exc}"
    except pytesseract.TesseractNotFoundError:
        return "OCR error: Tesseract binary is not installed or not in PATH."
    except Exception:
        return "Unexpected error while processing the image."
