#!/usr/bin/env node
// NEM Explorer launcher: a stdio MCP server for clients that cannot reach a
// remote server themselves. It runs mcp-remote against the hosted server and
// has no tools or logic of its own. Extra arguments go to mcp-remote as is.
import { spawn } from "node:child_process";
import { createRequire } from "node:module";

const SERVER_URL = "https://chat.scadaminer.com/mcp";

const require = createRequire(import.meta.url);
const proxy = require.resolve("mcp-remote/dist/proxy.js");

const child = spawn(
  process.execPath,
  [proxy, SERVER_URL, ...process.argv.slice(2)],
  { stdio: "inherit" },
);

for (const signal of ["SIGINT", "SIGTERM", "SIGHUP"]) {
  process.on(signal, () => child.kill(signal));
}

child.on("error", (err) => {
  console.error(`nem-explorer-mcp: could not start mcp-remote: ${err.message}`);
  process.exit(1);
});

child.on("exit", (code) => process.exit(code ?? 1));
