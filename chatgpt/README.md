# CCXT for ChatGPT and Codex

| Where | How |
|---|---|
| ChatGPT desktop app and Codex CLI | `codex plugin marketplace add ccxt/ccxt-plugins`, then `codex plugin add ccxt@ccxt`. Restart the ChatGPT desktop app; CCXT appears in its Plugins Directory under the CCXT marketplace. |
| ChatGPT workspaces (admins) | **Admin > Plugins > Add > Import marketplace**, source `https://github.com/ccxt/ccxt-plugins` |
| ChatGPT web and mobile | not installable from here until the plugin is in OpenAI's directory: add the server URL `https://mcp.ccxt.com/mcp` as a custom MCP server ([steps](https://docs.ccxt.com/docs/mcp#chatgpt-web)) |

Files: [`../.agents/plugins/marketplace.json`](../.agents/plugins/marketplace.json) and [`ccxt/`](ccxt/).

For the OpenAI directory, upload `ccxt-openai-<version>.zip` from the [latest release](https://github.com/ccxt/ccxt-plugins/releases) at platform.openai.com/plugins. It is built by `scripts/build-release.py`, which leaves out `.app.json` and the `"apps"` line (OpenAI refuses packages with app references) and keeps only the `ccxt` usage skill. `.app.json` links the installed plugin to the CCXT app registered in the CCXT OpenAI organization, so ChatGPT serves the tools through that app.
