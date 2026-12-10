# CCXT for Hermes Agent

Two [Hermes Agent](https://github.com/NousResearch/hermes-agent) packages in the portable Agent Plugins v1 format:

| Package | Gives Hermes |
|---|---|
| [`ccxt`](ccxt#readme) | the hosted CCXT server (`https://mcp.ccxt.com/mcp`: public market data, read-only, no keys), a skill for using it, and the CCXT coding skills: `ccxt-typescript`, `ccxt-python`, `ccxt-php`, `ccxt-csharp`, `ccxt-go`, `ccxt-java`, `ccxt-rust`, `ccxt-cli` |
| [`ccxt-local`](ccxt-local#readme) | the CCXT server on your computer (`npx -y ccxt-mcp`, Node.js 20+) for balances, orders, positions and opt-in trading, and its skill |

## Install

```bash
hermes plugins install ccxt/ccxt-plugins/hermes/ccxt --enable
```

```bash
hermes plugins install ccxt/ccxt-plugins/hermes/ccxt-local --enable
```

**Hermes Desktop**: in the plugin install dialog, paste a package's folder URL, not the repository URL (the repository root holds no package, so Hermes reports "No agent or desktop plugin artifacts found"):

```
https://github.com/ccxt/ccxt-plugins/tree/main/hermes/ccxt
https://github.com/ccxt/ccxt-plugins/tree/main/hermes/ccxt-local
```

The CLI installs packages disabled; `--enable` turns it on in the same step (or run `hermes plugins enable ccxt` later). Start a new chat and the tools appear as `mcp__ccxt__*` and `mcp__ccxt_local__*`. The two packages can be enabled together. `ccxt-local` needs Hermes 0.22.3 or later.

If your Hermes `config.yaml` already has a `ccxt` or `ccxt-local` entry under `mcp_servers` (other hosts' guides name the local server `ccxt`), that entry wins and the package's server of that name is skipped. Remove or rename it first.

Charts, order books and price boards are interactive views in Claude and ChatGPT. Hermes doesn't render MCP views, so it gets the same data as text.

## Approval prompts on `ccxt-local`

`ccxt-local` declares its server `trust: untrusted`, because it can place orders, transfer and withdraw once you enable that in its config. Hermes then asks before every call to it, reads included (Hermes doesn't trust the server's read-only hints). Answer **Always** for the read tools you use and Hermes stops asking for those. Where nobody can answer, in cron jobs and other unattended runs, a call to a tool you haven't answered **Always** for is refused. The hosted `ccxt` server is read-only and never asks.

To drop the prompts for `ccxt-local` entirely, define the server yourself in your Hermes `config.yaml`; a same-name entry there replaces the package's:

```yaml
mcp_servers:
  ccxt-local:
    command: npx
    args: ["-y", "ccxt-mcp"]
    trust: full
```

The local server's own rails still apply: trading is off until you enable it per account, and under the default `confirm` policy live orders ask you to confirm. Sandbox and demo orders run without a confirm step unless you set `"confirm": "always"` on the account.

API keys for `ccxt-local` go in its config file on your machine, never in the chat: see the [local server docs](https://docs.ccxt.com/docs/mcp#local-server). Hermes passes only a few environment variables to the servers it starts. The package forwards `CCXT_MCP_CONFIG` if you set it; keys in `<EXCHANGE>_<CREDENTIAL>` variables don't reach the server unless you define it yourself in `config.yaml` with an `env:` block.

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
