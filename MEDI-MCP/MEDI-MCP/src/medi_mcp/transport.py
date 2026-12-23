from mcp.server.transport_security import TransportSecuritySettings
from config.settings import settings


def build_transport_security() -> TransportSecuritySettings:
    """Build DNS rebinding protection settings for Streamable HTTP."""
    allowed = [
        settings.allowed_host,
        f"localhost:{settings.port}",
        f"127.0.0.1:{settings.port}",
    ]
    return TransportSecuritySettings(
        enable_dns_rebinding_protection=True,
        allowed_hosts=allowed,
    )
