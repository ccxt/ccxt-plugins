# CCXT — hosted market-data plugin

Connects ChatGPT to the hosted CCXT MCP server at `https://mcp.ccxt.com/mcp`, plus a skill that teaches the assistant how to use it. Nothing runs on your computer, and no exchange account or API key is needed.

Ask for prices, order books, OHLCV candles, recent trades, funding rates, open interest and market listings on a curated set of major cryptocurrency exchanges. ChatGPT can show an interactive candlestick chart, an order-book depth view, a price board and sortable tables in the chat. Route quotes come from the CCXT order router and place no orders.

The server is read-only and public. It does not place orders, move funds or read exchange accounts. For balances, orders, positions and opt-in trading, use the local CCXT MCP server (`ccxt-mcp` on npm), which keeps API keys on your own machine: see the [CCXT MCP docs](https://docs.ccxt.com/docs/mcp).

| File | Purpose |
|---|---|
| `plugin.json` | the plugin manifest, with the listing, review test cases and icons under `extensions["com.openai"]` |
| `mcp.json` | the hosted server (`https://mcp.ccxt.com/mcp`, streamable HTTP), declared with no authentication (`extensions["com.openai"].auth.type` is `"none"`) |
| `skills/ccxt/SKILL.md` | how the assistant uses the tools |
| `assets/` | logo and composer icons |

Source: [github.com/ccxt/ccxt-plugins](https://github.com/ccxt/ccxt-plugins). Support: [github.com/ccxt/ccxt/issues](https://github.com/ccxt/ccxt/issues). License: MIT.
