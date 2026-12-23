import base64
from io import BytesIO
from PIL import Image
from src.medi_mcp.ocr.validator import decode_and_validate_image


def test_valid_png_roundtrip():
    img = Image.new("RGB", (64, 32), color="white")
    buf = BytesIO()
    img.save(buf, format="PNG")
    b64 = base64.b64encode(buf.getvalue()).decode("ascii")
    out = decode_and_validate_image(b64)
    assert out.size == (64, 32)
