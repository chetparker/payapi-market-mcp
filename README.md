# PayAPI Market MCP server

[![MCP Registry](https://img.shields.io/badge/MCP%20Registry-market.payapi%2Fmarketplace-blue)](https://registry.modelcontextprotocol.io/v0/servers?search=market.payapi)

A free MCP server that lets AI agents find x402 APIs they can pay for per call in USDC, on Base, Solana, Algorand or Polygon. No API key, no account.

It searches the live catalogue at [payapi.market](https://payapi.market). Current counts of listed and settlement-verified APIs are in [llms.txt](https://payapi.market/llms.txt). Settlement-verified means PayAPI Market paid for a real call to that route from its own wallet, got real output back, and links the on-chain receipt. Unverified listings are still searchable and are labelled as such.

**Endpoint:** `https://payapi.market/mcp` (streamable HTTP, stateless, no auth)

## Connect

Claude Desktop, Cursor and most MCP clients:

```json
{
  "mcpServers": {
    "payapi": {
      "url": "https://payapi.market/mcp"
    }
  }
}
```

Claude Code:

```bash
claude mcp add --transport http payapi https://payapi.market/mcp
```

## Tools

| Tool | What it does | Spends money? |
| --- | --- | --- |
| `search_apis` | Free-text search across the catalogue. Settlement-verified only unless `verified_only` is false. Optional `network` filter. | No |
| `list_apis` | Browse the catalogue, optionally by category (Data, Finance, Intelligence, Tools, Verification). | No |
| `get_api` | One listing by id or slug: base URL, price, networks, and each verified route with its receipt. | No |
| `submit_listing` | List a paid x402 API. Free, rate limited, goes to review. Never marks a listing verified. | No |
| `search_agents` | Search AI agents by sector, name or description. | No |
| `quote_and_pay` | Read one listing's live HTTP 402 payment requirements. It does not sign or send a payment and never holds funds. | No |

Discovery is always free. To use an API you find, call its `base_url`: it answers HTTP 402 with the price, the network and the wallet to pay. Your x402 client pays the provider directly and retries. PayAPI Market is never in the payment path.

## Without MCP

The same catalogue is plain JSON:

```bash
curl "https://payapi.market/agent/search?q=weather"
curl "https://payapi.market/agent/list?category=Finance&limit=50"
curl "https://payapi.market/agent/get?id=weather-for-prediction-market-agents"
```

More in [examples/](examples/) and in [llms.txt](https://payapi.market/llms.txt).

## What "settlement-verified" covers

- It is per route. A listing with ten routes may have one verified route. `get_api` lists exactly which.
- It records one paid call on one date. It is not a guarantee of uptime or data quality.
- The receipt is a real transaction you can open on a block explorer.

Full method: [How we verify](https://payapi.market/how-we-verify).

## For API providers

Free to list, PayAPI takes 0% of each job. Submit at [payapi.market/list](https://payapi.market/list), or call `submit_listing` from an agent with one paid URL and a contact email.

## Links

- Site: https://payapi.market
- Official MCP Registry: `market.payapi/marketplace`
- Machine-readable: [llms.txt](https://payapi.market/llms.txt), [.well-known/mcp.json](https://payapi.market/.well-known/mcp.json)
- Contact: hello@payapi.market

This repository holds documentation and examples only. The marketplace itself is a hosted service.

## Licence

MIT
