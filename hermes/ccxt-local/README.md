# CCXT Local — Hermes Agent plugin

Runs the official [CCXT MCP server](https://docs.ccxt.com/docs/mcp#local-server) on your own computer (`npx -y ccxt-mcp`, Node.js 20+) and loads its usage skill. It connects Hermes to 100+ crypto exchanges and prediction markets:

- **Market data on every exchange, without keys.**
- **Your account data, once you configure an account:** balances, orders and positions.
- **Opt-in trading.**

## Install

**Hermes Desktop**: open the plugin install dialog and paste the package's folder URL, not the repository URL (the repository root holds no package):

```
https://github.com/ccxt/ccxt-plugins/tree/main/hermes/ccxt-local
```

**Hermes CLI**:

```bash
hermes plugins install ccxt/ccxt-plugins/hermes/ccxt-local --enable
```

Start a new chat and the tools appear as `mcp__ccxt_local__*`. Update with `hermes plugins update ccxt-local`. Needs Hermes 0.22.3 or later. The package can be enabled together with [`ccxt`](../ccxt), the hosted server; the two use different server names.

## Accounts and API keys

Add accounts in the server's config file on your machine, never in the chat. See the [local server docs](https://docs.ccxt.com/docs/mcp#local-server).

- **Config location:** the default path works as is. To use another path, set `CCXT_MCP_CONFIG`; the package forwards it.
- **Keys in environment variables:** Hermes passes only a few environment variables to the servers it starts, so keys set as `<EXCHANGE>_<CREDENTIAL>` don't reach this one. To use them, define the server yourself in your Hermes `config.yaml` with an `env:` block.

## Approval prompts

The package marks its server untrusted, so Hermes asks before every call to it, reads included.

- **Answering:** pick **Always** for the read tools you use and Hermes stops asking for those.
- **Unattended runs:** in cron jobs and other runs with nobody to answer, a call without an **Always** answer is refused.
- **Turning prompts off:** see [`hermes/README.md`](../README.md#approval-prompts-on-ccxt-local).

The server's own rails apply on top of these prompts:

- Trading, transfers and withdrawals are off until you enable them per account in the config file.
- Under the default `confirm` policy, live orders ask you to confirm. Sandbox and demo orders run without that step unless you set `"confirm": "always"` on the account.

## What it runs and where

The package is configuration only: it contains no code.

- **Download:** on first start, `npx` downloads the `ccxt-mcp` package from npm. It isn't pinned, so the server's code and tool set are not fixed by the commit you install.
- **Network:** the server runs on your machine and calls only the APIs of the exchanges you use or configure. It sends no telemetry.
- **Keys:** your API keys stay in the local config file and go only to their exchange, never to the model or to CCXT.
- **Files:** it keeps a markets cache and a journal of every mutating call in its cache directory.

## Source

The bundled `ccxt-mcp` skill is a copy of `.claude/skills/ccxt-mcp` in [ccxt/ccxt](https://github.com/ccxt/ccxt), synced automatically.
