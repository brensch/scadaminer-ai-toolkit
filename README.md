# NEM Explorer: AEMO MCP server for Claude

**NEM Explorer** by [SCADA Miner](https://www.scadaminer.com/nem-explorer-aemo-data-chatbot/)
is a hosted MCP server for AEMO data from Australia's National Electricity Market
(NEM). Connect Claude or any other MCP client, ask about spot and FCAS prices,
generation, interconnectors, constraints, bids and more in plain English, and get
answers with numbers and charts. Setup for other agents is in the
[AEMO MCP server docs](https://chat.scadaminer.com/docs).

Everything lives on the remote MCP server:

```
https://chat.scadaminer.com/mcp
```

This repo only points at it. The tools, their descriptions, and the workflow
guidance all come from the server, so they are always current. Sign-in is OAuth
with dynamic client registration; no keys to paste.

## Install

**Claude Desktop app (Windows / Mac)**

The desktop app adds marketplaces through its own menu, not `/plugin`.

1. Open **Customize → Plugins** (or Settings → Plugins).
2. Click **+ Add → Add marketplace** and enter `brensch/scadaminer-ai-toolkit`.
3. On the **Discover** tab, search **NEM Explorer** and click **Add**.
4. Open the plugin's **Connectors** tab, click **Connect**, and sign in.

Requires Claude Pro, Max, Team, or Enterprise. The plugin is saved to your
claude.ai account, so it also shows up in Claude Code sessions, chat, and Cowork.

**Claude Code CLI**

Inside a session (v2.1.275 or later):

```
/plugin install scadaminer --marketplace brensch/scadaminer-ai-toolkit
```

Or from your shell:

```
claude plugin marketplace add brensch/scadaminer-ai-toolkit
claude plugin install scadaminer@scadaminer
```

Without the plugin:

```
claude mcp add --transport http scadaminer https://chat.scadaminer.com/mcp
```

**Claude.ai (connector only)**

Settings → Connectors → Add custom connector → paste
`https://chat.scadaminer.com/mcp` → sign in. On Team/Enterprise plans an owner
adds it under Organization settings first.

**Any other MCP client**

Add a remote (streamable HTTP) server with the URL above.

**Clients that only start local (stdio) servers**

Run the launcher package, which proxies to the URL above and opens your browser
to sign in the first time:

```json
{
  "mcpServers": {
    "nem-explorer": { "command": "npx", "args": ["-y", "nem-explorer-mcp"] }
  }
}
```

Or with Python: `"command": "uvx", "args": ["nem-explorer-mcp"]`. Source and
details are in [`launcher/`](launcher/).

## What the tools can do

Most of the server's tools only read: they look up units and regions, describe
tables, and run read-only SQL against the warehouse. The tools below do more
than read. In Claude, the ones that publish, delete or replace something are
marked destructive, so Claude asks you before it runs them.

### Publish

Anyone with the link can see what these publish, without signing in.

- `share_artifact` publishes an analysis (charts and text) as a public web
  page. You can revoke it from the web app.
- `share_dashboard` publishes one of your saved dashboards at a public link, or
  takes that link down. This changes who can see the dashboard.

### Delete or replace

- `delete_dashboard` deletes one of your saved dashboards. Support can restore
  it on request.
- `save_dashboard` creates a saved dashboard, or replaces one with a new
  version. Earlier versions are kept.

### Create links to your data

These links are unguessable but not password-protected: anyone you give one to
can fetch the data.

- `export_data` saves a query result as a CSV file and returns a private
  download link that expires.
- `execute_sql` returns large results through a temporary link (24 hours), and
  can return a live link that re-runs the query when fetched (24 hours).
- `pin_live_query` keeps a live link working for longer, up to indefinitely.
  `list_live_queries` lists your links.

### Store

- `store_result` saves a query result as a private scratch table that expires
  after six hours of disuse.
- `start_question` records the question being answered with the log of the
  tool calls, as the [privacy policy](https://chat.scadaminer.com/privacy)
  describes.

### Send

- `report_gap` sends a short note to the SCADA Miner team about something the
  tools could not do. It is free.

### Spend credits

Queries, exports, dashboard saves and scratch tables use NEM Explorer credits
from the signed-in account. No tool takes a payment or charges a card: credits
are bought in the web app.

## Try it on Glama

[![NEM Explorer MCP connector](https://glama.ai/mcp/connectors/com.scadaminer/nem-explorer/badges/score.svg)](https://glama.ai/mcp/connectors/com.scadaminer/nem-explorer)

NEM Explorer is listed on Glama as the
[`com.scadaminer/nem-explorer` connector](https://glama.ai/mcp/connectors/com.scadaminer/nem-explorer).
There you can browse its tools and quality score, and try it in your browser
with the [MCP Inspector](https://glama.ai/mcp/inspector) before you add it to
a client.

## Links

- App: https://chat.scadaminer.com
- Glama: https://glama.ai/mcp/connectors/com.scadaminer/nem-explorer
- Issues: https://github.com/brensch/scadaminer-ai-toolkit/issues
