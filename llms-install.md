# Installing Extra Shield MCP in Cline

Extra Shield is a **remote Streamable HTTP MCP server** — no install, no API key, no local process.

1. Open Cline → MCP Servers → Configure MCP Servers (or edit `cline_mcp_settings.json`).
2. Add this server entry:

```json
{
  "mcpServers": {
    "extra-shield": {
      "type": "streamable-http",
      "url": "https://extra-shield.gangkor1991.workers.dev/mcp"
    }
  }
}
```

3. Save. Cline will connect and discover 5 tools:
   - `audit_base_token` — 6-source token risk verdict (score, grade, ALLOW/CAUTION/BLOCK)
   - `inspect_wallet` — wallet risk flags + live balances
   - `base_pool_radar` — trending/new Base DEX pools with safety grades
   - `audit_x402_endpoint` — verify any x402 endpoint before paying
   - `list_x402_paid_endpoints` — unlimited paid x402 endpoints (Base USDC)

No authentication is required. Paid per-call endpoints settle in USDC on Base via x402.
Repo: https://github.com/bgdnkor/extra-shield
