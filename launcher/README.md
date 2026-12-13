# nem-explorer-mcp launchers

Two thin packages, both named `nem-explorer-mcp`, that let MCP clients which
only start local (stdio) servers use the hosted NEM Explorer server at
`https://chat.scadaminer.com/mcp`. Neither has tools or logic of its own: they
sign in with OAuth in the browser and pass every request through.

| Directory | Registry | Proxy it wraps |
|-----------|----------|----------------|
| [`npm/`](npm/) | npm, run with `npx -y nem-explorer-mcp` | `mcp-remote`, pinned to one version |
| [`python/`](python/) | PyPI, run with `uvx nem-explorer-mcp` | FastMCP's proxy, pinned to one version |

Both are listed as `packages` of `com.scadaminer/nem-explorer` in the official
MCP registry. The registry checks ownership: `mcpName` in `npm/package.json`
and the `mcp-name:` comment in `python/README.md` must stay
`com.scadaminer/nem-explorer`.

## Release

Bump the version in `npm/package.json` and `python/pyproject.toml` together,
then:

```bash
# npm (needs an npm account with publish rights on nem-explorer-mcp)
cd launcher/npm && npm publish --access public

# PyPI (needs a PyPI API token for nem-explorer-mcp)
cd launcher/python && python -m build && python -m twine upload dist/*
```

Then update the package versions in the registry's `server.json` and publish a
new registry version.

## Test locally

Point a scratch copy at a local nem-mcp (`make mcp-dev` in the energyhistorian
repo, which accepts unauthenticated requests) by replacing `SERVER_URL`, then
drive it with any stdio MCP client. Check that the server's name and
instructions come through, `tools/list` returns the server's tools, and a tool
call such as `get_data_freshness` succeeds, from clients that start with the
2025 initialize handshake and from 2026-07-28 clients.
