# RecursiveIntell Semantic Memory for Claude Code

Local-first persistent memory for Claude Code. The plugin configuration declares four
MCP servers (`semantic-memory`, `semantic-memory-admin`, `context-governor`, and
`claim-ledger`) and the SessionStart, UserPromptSubmit, PreCompact, and Stop hooks.

## What it runs

- `.mcp.json` configures `semantic-memory` and `semantic-memory-admin` through
  `scripts/run-server.sh` and `scripts/run-server-admin.sh`, plus
  `scripts/context-governor-mcp.py` and `scripts/claim-ledger-mcp.py`.
- `hooks/memory-primer.sh` runs at SessionStart, `hooks/memory-recall.sh` at
  UserPromptSubmit, and `hooks/memory-capture-nudge.sh` at PreCompact and Stop.
  A separate PreCompact entry runs `scripts/context-governor-compact.py`.
- The `semantic-memory-mcp` binary is not bundled. Install it first with
  `cargo install semantic-memory-mcp`, or point `SEMANTIC_MEMORY_MCP_BIN` at a
  verified executable.

## Data and network

The checked-in configuration sets `~/.local/share/semantic-memory` as the default
store and selects the Candle embedder. Setup documentation says the model is downloaded
and cached on first use. The checked-in plugin configuration does not set a remote
memory endpoint; the launcher accepts optional endpoint-related overrides. The plugin
sets HTTP ports to `0`; the launcher supports optional HTTP and Mnemes settings.

## Install

If the plugin is listed in the Claude plugin directory, install it there. Until then,
run `claude/install.sh` from the repository for manual hook and MCP wiring.

Restart Claude Code after installation. The `/memory-setup` command checks for the
binary and checks the store and hook paths.

## License

Apache-2.0. See `LICENSE`.
