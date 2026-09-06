"""Extension declaration, capabilities, health check for Adobe Experience Manager Assets Connector."""
from __future__ import annotations
import json
from imperal_sdk import ChatExtension, Extension

ext = Extension(
    "adobe-experience-manager-assets-connector",
    version="0.1.0",
    display_name="Adobe Experience Manager Assets",
    icon="icon.svg",
    capabilities=["aem_assets:manage"],
    description="Official Imperal connector for Adobe Experience Manager Assets (C30. Email Marketing & Newsletter). Manage operations securely."
)

chat = ChatExtension(ext)

@ext.health_check
async def health_check(ctx) -> dict:
    raw = await ctx.secrets.get("aem_assets_connections")
    try:
        count = len(json.loads(raw)) if raw else 0
    except Exception:
        count = 0
    return {
        "healthy": True,
        "detail": f"{count} Adobe Experience Manager Assets connection(s) configured." if count else "Not connected yet."
    }
