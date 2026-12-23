from PIL import Image, ImageOps


def preprocess_for_ocr(image: Image.Image) -> Image.Image:
    """Normalize contrast and grayscale for prescription OCR."""
    gray = ImageOps.grayscale(image)
    return ImageOps.autocontrast(gray)
