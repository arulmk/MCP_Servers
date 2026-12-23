from typing import Any, Dict
from config.settings import settings
from src.medi_mcp.cache.keys import build_cache_key
from src.medi_mcp.cache.sqlite_ttl import SQLiteTTLCache


class DrugLookupClient:
    """Optional external drug-validation client backed by SQLite TTL cache."""

    def __init__(self, cache: SQLiteTTLCache | None = None) -> None:
        self.cache = cache or SQLiteTTLCache()

    def lookup(self, term: str) -> Dict[str, Any]:
        if not settings.enable_enrichment:
            return {"term": term, "status": "disabled", "cached": False}

        key = build_cache_key("drug_lookup", term)
        cached = self.cache.get(key)
        if cached is not None:
            return {"term": term, "status": "ok", "cached": True, "data": cached}

        # Placeholder hook for future verified API integration
        result = {"note": "external lookup not configured"}
        self.cache.set(key, result)
        return {"term": term, "status": "ok", "cached": False, "data": result}
