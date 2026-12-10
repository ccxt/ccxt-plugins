# CCXT — Hermes Agent plugin

Connects Hermes to the official hosted [CCXT MCP server](https://docs.ccxt.com/docs/mcp) for public crypto market data from major exchanges. It needs no sign-in, no API keys and no local install. It also bundles the CCXT coding skills.

## Install

**Hermes Desktop**: open the plugin install dialog and paste the package's folder URL, not the repository URL (the repository root holds no package):

```
https://github.com/ccxt/ccxt-plugins/tree/main/hermes/ccxt
```

**Hermes CLI**:

```bash
hermes plugins install ccxt/ccxt-plugins/hermes/ccxt --enable
```

Start a new chat and the tools appear as `mcp__ccxt__*`. Update with `hermes plugins update ccxt`.

## What you get

- **The hosted server** (`https://mcp.ccxt.com/mcp`, Streamable HTTP):
  - Prices, order books, candles and recent trades.
  - Funding rates and open interest.
  - Market search.
  - Route quotes from the CCXT order router.
- **Read-only, no prompts.** Every tool is read-only, so Hermes runs them without asking.
- **Charts as text.** Charts, order books and price boards are interactive views in Claude and ChatGPT; Hermes shows the same data as text.
- **Skills:**
  - `ccxt`, for using the server.
  - The CCXT coding skills: `ccxt-typescript`, `ccxt-python`, `ccxt-php`, `ccxt-csharp`, `ccxt-go`, `ccxt-java`, `ccxt-rust` and `ccxt-cli`.

No trading or account access. For balances, orders and opt-in trading, install [`ccxt-local`](../ccxt-local), which runs the CCXT server on your own computer.

## What it sends and where

The package is configuration only: it contains no code.

- **What the server receives:** every tool call goes to `mcp.ccxt.com`, with the tool name and its arguments (exchange, symbol, timeframe and so on).
- **What it never receives:** your conversation or any credentials.
- **Analytics:** it records anonymous usage analytics without IP addresses. Details: [privacy](https://docs.ccxt.com/docs/mcp#privacy).
- **Not pinned:** the tool set is served by the hosted server at runtime, so it isn't fixed by the commit you install.

## Source

The skills are copies from [ccxt/ccxt](https://github.com/ccxt/ccxt), synced automatically. More on both Hermes packages: [`hermes/README.md`](../README.md).
