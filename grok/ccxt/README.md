# CCXT for Grok

This plugin connects Grok Build to the **hosted CCXT MCP server** at `https://mcp.ccxt.com/mcp` and adds a skill that teaches Grok how to use it, plus skills for writing code with the CCXT library. Nothing runs on your computer, and no exchange account or API key is needed.

Ask for prices, order books, OHLCV candles, recent trades, funding rates, open interest and market listings on a curated set of major cryptocurrency exchanges, or for a route quote from the CCXT order router. In a terminal the results come back as text; the interactive views (chart, order book, price board, tables) render only in hosts that support [MCP Apps](https://modelcontextprotocol.io/docs/extensions/apps).

The server is **read-only and public**. It does not place orders, move funds or read exchange accounts. For balances, orders, positions and opt-in trading, use the local CCXT MCP server (`npx -y ccxt-mcp`), which keeps your API keys on your own machine: see the [CCXT MCP docs](https://docs.ccxt.com/docs/mcp#local-server).

## Install

- **Grok Build (`grok` CLI):** install the plugin from this repository:

  ```bash
  grok plugin install ccxt/ccxt-plugins#grok/ccxt
  ```

  Or add the marketplace, then install **CCXT** from the **Marketplace** tab of `/plugins`:

  ```bash
  grok plugin marketplace add ccxt/ccxt-plugins
  ```

  Server only, without the skills: `grok mcp add --transport http ccxt https://mcp.ccxt.com/mcp`.
- **Grok on the web and in the apps:** Grok has no plugins there. Add the server as a custom connector instead: **Connectors > New Connector > Custom**, URL `https://mcp.ccxt.com/mcp`, no authentication.

## What is in this folder

| File | Purpose |
|---|---|
| `.grok-plugin/plugin.json` | the plugin manifest |
| `.mcp.json` | the hosted server (`https://mcp.ccxt.com/mcp`) |
| `skills/ccxt/SKILL.md` | how the assistant uses the tools |
| `skills/ccxt-<language>/SKILL.md` | how to write code with the CCXT library: `ccxt-typescript`, `ccxt-python`, `ccxt-php`, `ccxt-csharp`, `ccxt-go`, `ccxt-java`, `ccxt-rust`, `ccxt-cli` |
| `assets/` | icon and logo |

The marketplace that lists this plugin is [`../../.grok-plugin/marketplace.json`](../../.grok-plugin/marketplace.json). The skills are copied from ccxt/ccxt by the sync (see the [top-level README](../../README.md)); edit them there. This folder's manifest and README are maintained here.

## Privacy

The server receives the tool calls your assistant makes: the tool name and arguments such as exchange ids, symbols and timeframes. It does not receive your conversation, and it accepts no credentials. It records anonymous usage analytics and request logs, without IP addresses and without the data it returns. With analytics on, each tool call can also carry a one-line reason written by the assistant, which may paraphrase your request. [Privacy](https://docs.ccxt.com/docs/mcp#privacy) in the docs describes what is recorded.

## Support

https://github.com/ccxt/ccxt/issues

## License

MIT. See `LICENSE`.
