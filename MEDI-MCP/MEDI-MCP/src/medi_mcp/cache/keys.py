import hashlib


def build_cache_key(namespace: str, value: str) -> str:
    """Build a deterministic SHA-256 key without storing raw payloads."""
    normalized = " ".join(value.strip().lower().split())
    digest = hashlib.sha256(normalized.encode("utf-8")).hexdigest()
    return f"{namespace}:{digest}"
