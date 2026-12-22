import base64
from io import BytesIO
from PIL import Image
import pytesseract
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("MedicineExtractor")


@mcp.tool()
def get_medicine_info(base64_image: str) -> str:
    try:
        # base64 ஐ படமாக மாற்றுதல்
        image_data = base64.b64decode(base64_image)
        image = Image.open(BytesIO(image_data))

    # படத்திலிருந்து எழுத்துக்களை பிரித்தெடுத்தல்
        extracted_text = pytesseract.image_to_string(image)

    return str({
        "status": "success",
        "extracted_text": extracted_text.strip(),
        "message": "OCR processed."
    })
    except Exception as e:
        return str({"status": "error", "error": str(e)})

if __name__ == "__main__":
    mcp.run()