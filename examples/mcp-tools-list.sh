#!/usr/bin/env bash
# List the MCP tools exposed at https://payapi.market/mcp. Free, no key.
set -euo pipefail
curl -s -X POST "https://payapi.market/mcp" \
  -H "content-type: application/json" \
  -H "accept: application/json, text/event-stream" \
  -d '{"jsonrpc":"2.0","id":1,"method":"tools/list"}'
