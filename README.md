# Extra Shield — Base/EVM Token Safety & x402 Gateway

**Live:** https://extra-shield.gangkor1991.workers.dev · **MCP:** `POST /mcp` (streamable HTTP, zero install)
**Paid per call in USDC on Base mainnet** via [x402](https://x402.org) (v2 `eip155:8453` + v1 `base`), no signup, no API key.

![status](https://extra-shield.gangkor1991.workers.dev/badge/token/base/0x532f27101965dd16442E59d40670FaF5eBB142E4.svg)

[![Extra Shield MCP connector](https://glama.ai/mcp/connectors/io.github.bgdnkor/extra-shield/badges/score.svg)](https://glama.ai/mcp/connectors/io.github.bgdnkor/extra-shield)

[![Listed on x402scan](https://img.shields.io/badge/x402scan-listed-00d4ff)](https://www.x402scan.com/server/21ec0387-bbdf-4c32-84a9-7aa6c27c5ca7) · [Official MCP Registry](https://registry.modelcontextprotocol.io/v0/servers/io.github.bgdnkor%2Fextra-shield) · [mcpservers.org](https://mcpservers.org/servers/bgdnkor/extra-shield)

## Did the price or recipient change since discovery?

[Preview the HTTP 402 challenge](https://extra-shield.gangkor1991.workers.dev/api/x402/endpoint-audit?via=github&expected_atomic=2000&url=https%3A%2F%2Fextra-shield.gangkor1991.workers.dev%2Fapi%2Fx402%2Ftoken-audit) with an ordinary browser. No wallet is needed for the challenge. The report costs 0.001 USDC on Base.

Use a public URL without secrets. Supply independent catalog values as strings. This example only builds a URL and checks a report. Use your own x402 client with a 1000 atomic USDC spending cap for the audit.

```js
const audit = new URL("https://extra-shield.gangkor1991.workers.dev/api/x402/endpoint-audit");
audit.search = new URLSearchParams({
  via: "github", url: listing.url,
  expected_atomic: listing.amount, expected_payto: listing.payTo
});
const report = await (await paidFetch(audit.href)).json();
if (report.quote_check?.matches !== true) {
  throw new Error(JSON.stringify(report.quote_check?.reasons ?? ["missing comparison"]));
}
```

Only the first Base offer is compared. A match does not establish trust. Recheck the actual payment request before signing.

Pre-trade risk verdicts for tokens, wallets and DEX pools on Base and other EVM chains — built for autonomous trading agents and humans who paste an address and want a decision, not a dashboard.
Deterministic, source-attributed scoring: **0–100 score**, **A–F grade**, and an `ALLOW` / `CAUTION` / `BLOCK` gate.

## Paid endpoints (x402, Base USDC)

| Endpoint | Price | What you get |
|---|---|---|
| `GET /api/x402/token-audit?chain=base&address=0x…` | `$0.002` | 6-source verdict: GoPlus Security + Honeypot.is swap simulation + DexScreener liquidity + Sourcify verified source + DefiLlama price + RPC EIP-1967 proxy check. Score, grade, gate, buy/sell tax, raw flags. |
| `POST /api/x402/batch-audit` `{chain, addresses:[…]}` | `$0.01` | Up to 10 tokens, one payment, one ranked result set (sniper/portfolio agents). |
| `GET /api/x402/wallet-intel?address=0x…` | `$0.002` | GoPlus address risk (phishing, mixer, honeypot creator, darkweb) + live native/USDC balances, nonce, bytecode size, proxy detection. |
| `GET /api/x402/pool-radar?chain=base&mode=trending\|new&limit=8` | `$0.003` | Live DEX pools enriched with safety grades, so an agent knows *where* it is safe to trade. |
| `GET /api/x402/endpoint-audit?url=https://…` | `$0.001` | Audits any x402 endpoint: compliance, Bazaar schema, `payTo` address safety, price sanity. |

## Free tier (rate-limited, no payment)

`GET /api/free/token?address=0x…` · `GET /api/free/wallet?address=0x…` · `GET /api/free/x402-audit?url=…`
plus embeddable live badges: `GET /badge/token/{chain}/{address}.svg` and machine-readable manifests at `/.well-known/x402`, `/openapi.json`, `/llms.txt`.

## Call it as an MCP server (Claude Desktop / Cursor / Cline / Windsurf)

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

Call `prepare_x402_comparison` to build the request without fetching the target or signing anything. Pass these arguments to the MCP tool, replacing the example with your public listing.

```json
{"url":"https://extra-shield.gangkor1991.workers.dev/api/x402/token-audit","expected_atomic":"2000"}
```

You can also supply `expected_payto` from the listing. The returned `url` points to the comparison service. Verify its HTTP 402 against your configured service recipient and fee cap (1000 atomic USDC on Base). The example's 2000 is the target price, separate from the comparison fee.

Tools exposed: `audit_base_token`, `inspect_wallet`, `base_pool_radar`, `audit_x402_endpoint`, `prepare_x402_comparison`, `list_x402_paid_endpoints`.

[![Extra Shield MCP connector](https://glama.ai/mcp/connectors/io.github.bgdnkor/extra-shield/badges/score.svg)](https://glama.ai/mcp/connectors/io.github.bgdnkor/extra-shield)

[![Listed on x402scan](https://img.shields.io/badge/x402scan-listed-00d4ff)](https://www.x402scan.com/server/21ec0387-bbdf-4c32-84a9-7aa6c27c5ca7) · [Official MCP Registry](https://registry.modelcontextprotocol.io/v0/servers/io.github.bgdnkor%2Fextra-shield) · [mcpservers.org](https://mcpservers.org/servers/bgdnkor/extra-shield)

## Call it with x402 (any wallet, no KYC)

```bash
# 1) unpaid request tells you the exact price and payTo address
curl -i "https://extra-shield.gangkor1991.workers.dev/api/x402/token-audit?chain=base&address=0x532f27101965dd16442E59d40670FaF5eBB142E4"
#    -> HTTP 402 + PAYMENT-REQUIRED header (base64 JSON, x402 v2)
# 2) pay with an x402 client; the 200 response carries the verdict
```

```python
from x402.clients.httpx import x402HttpxClient
from eth_account import Account

with x402HttpxClient(account=Account.from_key(PRIVATE_KEY)) as client:
    r = client.get(
        "https://extra-shield.gangkor1991.workers.dev/api/x402/token-audit",
        params={"chain": "base", "address": "0x532f27101965dd16442E59d40670FaF5eBB142E4"},
        timeout=30,
    )
    print(r.json()["verdict"], r.json()["score"])
```

Facilitator: `https://facilitator.payai.network` (keyless, Base mainnet). Fallback: `https://facilitator.ultravioletadao.xyz`.

## Why this exists

Agents lose real money to honeypots, 99% sell taxes and freshly-minted rug pulls. Generic scanners answer with a wall of flags; agents need a **single gated verdict with a numeric score** they can put in a decision loop, priced small enough to call per trade and settled in the same asset they already hold.

## Self-host

```bash
cd workers/extra-shield && npx wrangler deploy   # Cloudflare Workers Free tier is enough
```
Set `PAYMENT_WALLET_ADDRESS` and a KV namespace binding `STATS_KV` in `wrangler.jsonc`. No servers, no database, no keys.

## Honest limits

The score is a heuristic over third-party signals; it is **not** an audit, investment advice, or a guarantee. Sources can be down (response includes `sources[]` with per-source status), and concentrated-liquidity pools can report false-positive gas simulations — those are surfaced as `simulator_router_mismatch` → `CAUTION`, never a silent `BLOCK`.

## License

MIT
