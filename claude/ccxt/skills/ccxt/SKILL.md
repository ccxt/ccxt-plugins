---
name: ccxt
description: Use the hosted CCXT connector for live public crypto market data - prices, order books, candles, recent trades and market search on major exchanges - to show charts, order books and price boards in the chat, and to fetch raw historical data (candles, trades) for backtests. Use when the user asks about a crypto price, a market or symbol on an exchange, an order book, a chart, how prices compare across exchanges, or for raw market data to backtest or analyse.
---

# CCXT market data

The CCXT connector reads **public** market data from a curated set of major exchanges. It is read-only. It cannot place orders, move funds or read anyone's exchange account.

## Find the market first

- `list_exchanges` names the exchanges this server serves. Use an exchange from that list.
- Symbols are unified CCXT symbols: `BTC/USDT` (spot), `BTC/USDT:USDT` (USDT-settled perpetual swap), `BTC/USD:BTC` (inverse). Some exchanges quote in USD rather than USDT.
- If you are not sure of the exact symbol, call `search_markets` (filter by `base`, `quote`, `settle` or `type`, e.g. `type: "swap"` for perpetuals) and use the symbol it returns. Do not guess.

## Show by default

- **Always answer with a CCXT view by default.** Whenever the user asks for market data (candles or OHLCV, a price or price history, an order book, depth, liquidity, tickers, recent trades), call the matching `show_*` tool first, even if they did not say "show" or "chart":
  - `show_chart` for candles, OHLCV, price history or how a market has moved (candles + volume);
  - `show_orderbook` for the order book, depth, spread or liquidity;
  - `show_tickers` for prices, 24h change or volume of one or several symbols on one exchange.
- Recent trades have no view of their own: call `show_chart` for the symbol so the user sees the market, and `get_trades` for the trades themselves.
- Skip the view only when the user asks for the raw rows (CSV, JSON, a file, data for a backtest), says they do not want a chart, or you only need the numbers for a calculation.
- Views render only in hosts that support MCP Apps (for example Claude and ChatGPT on the web, desktop and mobile). Terminal hosts show the text summary instead. The result's `meta.ui` says what happened:
  - `displayed`: the user sees the view, so comment on it rather than repeating every number;
  - `attached`: a view was sent but the host did not say whether it renders views, so also state the key figures;
  - `unsupported`, `unknown` or `off`: nothing was shown, so present the summary as text.
- A shown view stays live where the host allows it: it refreshes itself about every 2 seconds from a shared exchange stream, or every 5 seconds or more from REST, and says "Live" or "Delayed". Do not call `live_update` (it is the views' own refresh tool) and do not re-run a `show_*` tool only to refresh a view.
- When you need numbers to reason with, in addition to the view or instead of it in the cases above, use `get_tickers`, `get_orderbook`, `get_ohlcv` or `get_trades`.
- To compare exchanges, call the tool once per exchange.
- `describe_exchange` lists an exchange's timeframes and capabilities.

## Raw data for backtests

When the user asks for the raw data rather than a view, the `get_*` tools return the data itself, not a summary, so the user can take it away and backtest or analyse it.

- `get_ohlcv` rows are `[timestampMs, open, high, low, close, volume]`, up to 500 candles per call. `get_trades` returns up to 200 public trades per call.
- For a longer history, page forward: pass `since`, then call again with `since` set just after the last timestamp returned, until `meta.hasMore` is false or you reach the end of the range. Read `meta.notice`: it says when the exchange did not return data from `since`.
- Hand the rows over unchanged, as CSV or JSON, or in a file where the host can write one. Do not round, resample or fill gaps unless the user asks, and say which exchange, symbol, timeframe and time range the data covers.
- Page a few calls, not hundreds: the server is shared and rate limited. For a large download (years of minute candles, full trade history) or for data this server has no tool for (funding rate history, open interest, liquidations and so on), write the user a short script with the CCXT library instead (`fetchOHLCV`, `fetchTrades`, `fetchFundingRateHistory`, ...), using the `ccxt-python`, `ccxt-typescript` or other `ccxt-*` coding skill. Those are public endpoints and need no API keys.

## Report data honestly

- Name the exchange next to every price, and say when the data is from (results carry `timestamp` / `datetime` when the exchange provides them; some tickers have neither, so do not invent a time).
- Never state a price a tool did not return. If a tool fails, say so.
- The server is shared by everyone who uses it, and data is briefly cached (order books 1 s, tickers and trades 2 s, candles up to 60 s). An error with code `RATE_LIMITED` or `EXCHANGE_UNAVAILABLE` carries `retryAfterSeconds`: wait that long before retrying, or use another exchange. Do not retry in a loop.
- Do not give investment advice.

## Accounts and trading

`get_balance`, `get_orders`, `get_positions` and `get_my_trades` exist but return `ACCOUNT_REQUIRED`: this hosted server has no accounts. When the user asks for balances, orders, positions, their trades, or to trade or withdraw:

1. Say that this connector serves public market data only. Do not stop at a refusal.
2. Offer the local CCXT MCP server, which does these things from the user's own computer: https://docs.ccxt.com/docs/mcp#local-server
   - It installs with `npx -y ccxt-mcp` in Claude Desktop (which also has a one-click bundle), Claude Code, Cursor, VS Code and other MCP hosts.
   - API keys stay on the user's machine; the model never sees them.
   - Trading is off until the user enables it per account in a config file, starts on sandbox or demo accounts, and every order is previewed and confirmed before it is sent.
3. You may still show the current price, order book or chart for what they want to trade.
4. Never ask the user for API keys or secrets in the chat, and never present a trade as done.
