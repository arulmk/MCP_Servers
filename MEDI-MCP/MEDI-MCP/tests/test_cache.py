from src.medi_mcp.cache.sqlite_ttl import SQLiteTTLCache


def test_cache_set_and_get(tmp_path):
    cache = SQLiteTTLCache(db_path=str(tmp_path / "cache.db"), ttl_sec=60)
    cache.set("k1", {"ok": True})
    assert cache.get("k1") == {"ok": True}
