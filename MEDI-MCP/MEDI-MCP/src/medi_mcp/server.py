"""FastMCP entrypoint for MedicineExtractor (Streamable HTTP & stdio)."""

from __future__ import annotations

import logging
from typing import Any
import uvicorn
from mcp.server.fastmcp import FastMCP
from config.settings import settings
from src.medi_mcp.tools.medicine_ocr import extract_medicine_info_text
from src.medi_mcp.transport import build_transport_security

logging.basicConfig(level=getattr(logging, settings.log_level.upper(), logging.INFO))
logger = logging.getLogger("medi_mcp.server")

mcp = FastMCP(
    settings.server_name,
    host=settings.host,
    port=settings.port,
    transport_security=build_transport_security(),
)


@mcp.tool()
def get_medicine_info(base64_image: str) -> str:
    """Extract medicine text from a base64-encoded image using Tesseract OCR."""
    return extract_medicine_info_text(base64_image)


def build_http_app() -> Any:
    """Create the ASGI app for Streamable HTTP without static Bearer auth."""
    if hasattr(mcp, "streamable_http_app"):
        return mcp.streamable_http_app()
    raise RuntimeError("Installed mcp SDK does not expose streamable_http_app().")


app = build_http_app()


def run_server(transport: str = "streamable-http") -> None:
    """Run MedicineExtractor over Streamable HTTP or stdio."""
    if transport == "stdio":
        mcp.run(transport="stdio")
        return

    logger.info(
        "Starting %s on %s:%s (allowed_host=%s)",
        settings.server_name,
        settings.host,
        settings.port,
        settings.allowed_host,
    )
    uvicorn.run(
        app,
        host=settings.host,
        port=settings.port,
        log_level=settings.log_level.lower(),
    )


if __name__ == "__main__":
    run_server("streamable-http")