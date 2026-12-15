# CCXT for Antigravity

This plugin connects the Antigravity CLI (`agy`) and the Antigravity app to the **hosted CCXT MCP server** at `https://mcp.ccxt.com/mcp`, and adds a skill that teaches the agent how to use it. Nothing runs on your computer, and no exchange account or API key is needed.

Ask for prices, order books, OHLCV candles, recent trades, funding rates, open interest and market listings on a curated set of major cryptocurrency exchanges, or for a route quote from the CCXT order router. In a terminal the results come back as text; the interactive views (chart, order book, price board, tables) render only in hosts that support [MCP Apps](https://modelcontextprotocol.io/docs/extensions/apps).

The server is **read-only and public**. It does not place orders, move funds or read exchange accounts. For balances, orders, positions and opt-in trading, use the local CCXT MCP server (`npx -y ccxt-mcp`), which keeps your API keys on your own machine: see the [CCXT MCP docs](https://docs.ccxt.com/docs/mcp#local-server).

## Install

`agy plugin install` takes a plugin folder, and this plugin lives in a folder of the repository, so clone it first:

```bash
git clone --depth 1 https://github.com/ccxt/ccxt-plugins
agy plugin install ./ccxt-plugins/antigravity/ccxt
```

Check it with `agy plugin list`. To update, pull the clone and install again.

Coming from Gemini CLI: this plugin replaces adding the server by hand. Remove any `ccxt` server you added to your MCP config before, so the tools are not listed twice.

## What is in this folder

| File | Purpose |
|---|---|
| `plugin.json` | the plugin manifest ([schema](https://antigravity.google/schemas/v1/plugin.json)) |
| `mcp_config.json` | the hosted server (`https://mcp.ccxt.com/mcp`) |
| `skills/ccxt/SKILL.md` | how the agent uses the tools |
| `assets/` | icon and logo |

The coding skills for the CCXT library (`ccxt-python`, `ccxt-typescript` and the others) are not in this plugin: they are larger than the 24,000 bytes Antigravity loads from a skill. The Claude, Codex, Grok and Hermes plugins in this repository carry them.

The skill is copied from ccxt/ccxt by the sync (see the [top-level README](../../README.md)); edit it there. This folder's manifest and README are maintained here.

## Privacy

The server receives the tool calls your agent makes: the tool name and arguments such as exchange ids, symbols and timeframes. It does not receive your conversation, and it accepts no credentials. It records anonymous usage analytics and request logs, without IP addresses and without the data it returns. With analytics on, each tool call can also carry a one-line reason written by the agent, which may paraphrase your request. [Privacy](https://docs.ccxt.com/docs/mcp#privacy) in the docs describes what is recorded.

## Support

https://github.com/ccxt/ccxt/issues

## License

MIT. See `LICENSE`.
