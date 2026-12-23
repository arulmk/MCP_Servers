import base64
from io import BytesIO
from PIL import Image, UnidentifiedImageError
from config.settings import settings


def decode_and_validate_image(base64_image: str) -> Image.Image:
    """Decode, bounds-check, and normalize a base64-encoded image."""
    if not isinstance(base64_image, str) or not base64_image.strip():
        raise ValueError("Image payload must be a non-empty base64 string.")

    payload = base64_image.split(",", 1)[-1].strip()
    if len(payload) > settings.max_base64_length:
        raise ValueError("Image payload exceeds maximum allowed size.")

    try:
        raw_bytes = base64.b64decode(payload, validate=True)
    except Exception as exc:
        raise ValueError("Invalid base64 image data.") from exc

    try:
        image = Image.open(BytesIO(raw_bytes))
        image.load()
    except UnidentifiedImageError as exc:
        raise ValueError("Unsupported or corrupted image format.") from exc

    width, height = image.size
    if width <= 0 or height <= 0 or (width * height) > settings.max_image_pixels:
        raise ValueError("Image dimensions are outside allowed limits.")

    return image.convert("RGB")
