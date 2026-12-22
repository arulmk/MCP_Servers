import base64
import os
from io import BytesIO
from mcp.server.fastmcp import FastMCP
from mcp.server.transport_security import TransportSecuritySettings
from PIL import Image, UnidentifiedImageError
import pytesseract

MAX_BASE64_LENGTH = 10 * 1024 * 1024  # ~7.5 MB decoded limit
MAX_IMAGE_PIXELS = 25_000_000
ALLOWED_HOST = os.getenv(
    "MCP_ALLOWED_HOST",
    "3000-agrj7n763skck6hp6sozm5fr5a.instabox.tech",
)

mcp = FastMCP(
    "MedicineExtractor",
    host="0.0.0.0",
    port=3000,
    transport_security=TransportSecuritySettings(
        enable_dns_rebinding_protection=True,
        allowed_hosts=[ALLOWED_HOST, "localhost:3000", "127.0.0.1:3000"],
    ),
)


def _decode_and_validate_image(base64_image: str) -> Image.Image:
    if not isinstance(base64_image, str) or not base64_image.strip():
        raise ValueError("Image payload must be a non-empty base64 string.")

    payload = base64_image.split(",", 1)[-1].strip()
    if len(payload) > MAX_BASE64_LENGTH:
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
    if width <= 0 or height <= 0 or (width * height) > MAX_IMAGE_PIXELS:
        raise ValueError("Image dimensions are outside allowed limits.")

    return image.convert("RGB")


@mcp.tool()
def get_medicine_info(base64_image: str) -> str:
    """Extract medicine text from a base64-encoded image using Tesseract OCR."""
    try:
        image = _decode_and_validate_image(base64_image)
        extracted_text = pytesseract.image_to_string(image).strip()
        if not extracted_text:
            return "No readable medicine text found in the image."
        return extracted_text
    except ValueError as exc:
        return f"Input error: {exc}"
    except pytesseract.TesseractNotFoundError:
        return "OCR error: Tesseract binary is not installed or not in PATH."
    except Exception:
        return "Unexpected error while processing the image."


if __name__ == "__main__":
    mcp.run(transport="streamable-http")