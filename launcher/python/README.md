# NEM Explorer: AEMO MCP server for Australia's National Electricity Market

<!-- mcp-name: com.scadaminer/nem-explorer -->

NEM Explorer by [SCADA Miner](https://chat.scadaminer.com) answers questions
about Australia's National Electricity Market (NEM) from AEMO data: spot and
FCAS prices, generation by unit and fuel, demand, interconnector flows,
constraints and bids, for NSW, QLD, VIC, SA and TAS, plus Western Australia's
WEM. It runs as a hosted MCP server at `https://chat.scadaminer.com/mcp`.

This package is a launcher for MCP clients that only start local (stdio)
servers. It proxies to the hosted server with
[FastMCP](https://pypi.org/project/fastmcp/), so it has no tools of its own:
the tools, their descriptions and the workflow guidance all come from the
server and are always current. If your client can add a remote (streamable
HTTP) server, add the URL above directly instead.

## Install

Needs Python 3.11 or later and [uv](https://docs.astral.sh/uv/). Add this to
your client's MCP configuration:

```json
{
  "mcpServers": {
    "nem-explorer": {
      "command": "uvx",
      "args": ["nem-explorer-mcp"]
    }
  }
}
```

Or install it with `pip install nem-explorer-mcp` and use `nem-explorer-mcp`
as the command.

The first time it starts, your browser opens to sign in to NEM Explorer
(OAuth; no API keys). New users can create an account on that page.

Prefer Node.js? The same launcher is on npm: `npx -y nem-explorer-mcp`.

## Tools

- **Find things**: `search_entities` (units, stations, regions,
  interconnectors), `list_tables`, `get_table_schema`, `search_columns`,
  `get_data_freshness`, `get_concept`.
- **Answer questions**: `start_question`, `list_capabilities` and
  `run_capability` (validated SQL for common questions), `execute_sql`
  (read-only ClickHouse SQL), `fetch_result_rows`, `build_chart`.
- **Share and keep results**: `share_artifact`, `export_data`,
  `pin_live_query`, `list_live_queries`, saved dashboards
  (`get_dashboard_guide`, `list_dashboards`, `get_dashboard`,
  `save_dashboard`, `delete_dashboard`, `share_dashboard`), and a scratchpad
  (`store_result`, `list_results`).
- **Feedback**: `report_gap` tells the SCADA Miner team about something the
  tools could not do.

Full documentation: https://chat.scadaminer.com/docs

## Sign-in and tokens

The launcher registers an OAuth client with the server, opens the sign-in page
in your browser and listens on a localhost port for the redirect. It keeps the
client registration and tokens as JSON files in `~/.nem-explorer-mcp/oauth`
(or `$NEM_EXPLORER_MCP_CONFIG_DIR/oauth`), a directory only your user can
read. Delete it to sign out.

## Links

- App and sign-up: https://chat.scadaminer.com
- Documentation: https://chat.scadaminer.com/docs
- Privacy policy: https://chat.scadaminer.com/privacy
- Issues: https://github.com/brensch/scadaminer-ai-toolkit/issues
