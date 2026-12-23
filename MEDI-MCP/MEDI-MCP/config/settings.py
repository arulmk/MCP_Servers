import os
from dataclasses import dataclass


@dataclass(frozen=True)
class Settings:
    server_name: str = "MedicineExtractor"
    host: str = os.getenv("MCP_HOST", "0.0.0.0")
    port: int = int(os.getenv("MCP_PORT", "3000"))
    allowed_host: str = os.getenv(
        "MCP_ALLOWED_HOST",
        "3000-agrj7n763skck6hp6sozm5fr5a.instabox.tech",
    )
    max_base64_length: int = int(os.getenv("MAX_BASE64_LENGTH", str(10 * 1024 * 1024)))
    max_image_pixels: int = int(os.getenv("MAX_IMAGE_PIXELS", "25000000"))
    tesseract_timeout_sec: int = int(os.getenv("TESSERACT_TIMEOUT_SEC", "20"))
    cache_db_path: str = os.getenv("CACHE_DB_PATH", "data/cache.db")
    cache_ttl_sec: int = int(os.getenv("CACHE_TTL_SEC", "86400"))
    cache_max_entries: int = int(os.getenv("CACHE_MAX_ENTRIES", "1000"))
    enable_enrichment: bool = os.getenv("ENABLE_ENRICHMENT", "false").lower() == "true"


settings = Settings()
