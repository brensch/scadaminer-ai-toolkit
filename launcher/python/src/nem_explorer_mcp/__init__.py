"""NEM Explorer launcher: a stdio MCP server for clients that cannot reach a
remote server themselves.

It proxies every request to the hosted server with FastMCP and has no tools or
logic of its own. Sign-in is OAuth in the browser; the tokens are kept under
~/.nem-explorer-mcp (or $NEM_EXPLORER_MCP_CONFIG_DIR) so it happens once.
"""

import asyncio
import os
from pathlib import Path

SERVER_URL = "https://chat.scadaminer.com/mcp"


def _token_dir() -> Path:
    configured = os.environ.get("NEM_EXPLORER_MCP_CONFIG_DIR")
    base = Path(configured) if configured else Path.home() / ".nem-explorer-mcp"
    directory = base / "oauth"
    directory.mkdir(mode=0o700, parents=True, exist_ok=True)
    return directory


def main() -> None:
    from fastmcp import Client
    from fastmcp.client.auth import OAuth
    from fastmcp.client.transports import StreamableHttpTransport
    from fastmcp.server import create_proxy
    from key_value.aio.stores.filetree import (
        FileTreeStore,
        FileTreeV1CollectionSanitizationStrategy,
        FileTreeV1KeySanitizationStrategy,
    )

    directory = _token_dir()
    store = FileTreeStore(
        data_directory=directory,
        key_sanitization_strategy=FileTreeV1KeySanitizationStrategy(directory),
        collection_sanitization_strategy=FileTreeV1CollectionSanitizationStrategy(
            directory
        ),
    )
    auth = OAuth(client_name="NEM Explorer launcher", token_storage=store)
    client = Client(StreamableHttpTransport(SERVER_URL, auth=auth))

    # Sign in before serving, as mcp-remote does: the browser round trip then
    # happens before the MCP client's first request, not inside it.
    asyncio.run(_connect_once(client))

    # identity="upstream": clients see the hosted server's name, title and
    # icons, not FastMCP's.
    create_proxy(client, name="NEM Explorer", identity="upstream").run(
        transport="stdio", show_banner=False
    )


async def _connect_once(client) -> None:
    async with client:
        pass
