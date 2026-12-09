# CCXT for Hermes Agent

Two [Hermes Agent](https://github.com/NousResearch/hermes-agent) packages in the portable Agent Plugins v1 format:

| Package | Gives Hermes |
|---|---|
| [`ccxt`](ccxt) | the hosted CCXT server (`https://mcp.ccxt.com/mcp`: public market data, read-only, no keys), a skill for using it, and the CCXT coding skills: `ccxt-typescript`, `ccxt-python`, `ccxt-php`, `ccxt-csharp`, `ccxt-go`, `ccxt-java`, `ccxt-rust`, `ccxt-cli` |
| [`ccxt-local`](ccxt-local) | the CCXT server on your computer (`npx -y ccxt-mcp`, Node.js 20+) for balances, orders, positions and opt-in trading, and its skill |

## Install

```bash
hermes plugins install ccxt/ccxt-plugins/hermes/ccxt --enable
```

```bash
hermes plugins install ccxt/ccxt-plugins/hermes/ccxt-local --enable
```

Hermes installs packages disabled; `--enable` turns it on in the same step (or run `hermes plugins enable ccxt` later). Start a new chat and the tools appear as `mcp__ccxt__*` and `mcp__ccxt_local__*`. The two packages can be enabled together.

Charts, order books and price boards are interactive views in Claude and ChatGPT. Hermes doesn't render MCP views, so it gets the same data as text.

## Approval prompts on `ccxt-local`

`ccxt-local` declares its server `trust: untrusted`, because it can place orders, transfer and withdraw once you enable that in its config. Hermes then asks before every call to it, reads included (Hermes doesn't trust the server's read-only hints). Answer **Always** for the read tools you use and Hermes stops asking for those. The hosted `ccxt` server is read-only and never asks.

To drop the prompts for `ccxt-local` entirely, define the server yourself in your Hermes `config.yaml`; a same-name entry there replaces the package's:

```yaml
mcp_servers:
  ccxt-local:
    command: npx
    args: ["-y", "ccxt-mcp"]
    trust: full
```

The local server's own rails still apply: trading is off until you enable it per account, and orders are previewed before they are sent.

API keys for `ccxt-local` go in its config on your machine, never in the chat: see the [local server docs](https://docs.ccxt.com/docs/mcp#local-server).

## Updating

```bash
hermes plugins update ccxt
```

```bash
hermes plugins update ccxt-local
```

Hermes tracks the commit it installed from, not the `version` field.

## For maintainers

The skills are copies from ccxt/ccxt, synced with the Claude and OpenAI copies by [`scripts/sync-from-ccxt.sh`](../scripts/sync-from-ccxt.sh). The manifests are maintained here. Check a package with `hermes plugins validate hermes/ccxt` (CI checks both manifests against the Agent Plugins schemas).

Hermes refuses a second MCP server with a name already taken, so the local package names its server `ccxt-local`, not `ccxt`. Keep the names distinct.
