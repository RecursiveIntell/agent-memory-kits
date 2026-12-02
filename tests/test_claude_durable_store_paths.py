"""Regression coverage for Claude plugin durable-store runtime defaults.

The Claude plugin must default to a standalone store. The live canonical store
(~/.ares/semantic-memory.db) is owned by the systemd service, so defaulting a
spawned stdio server at it would create a second writer.
"""

import json
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
PLUGIN = ROOT / "claude/plugins/semantic-memory"
RUNTIME_FILES = (
    PLUGIN / ".mcp.json",
    PLUGIN / "scripts/run-server.sh",
    PLUGIN / "hooks/_resolve.sh",
    PLUGIN / "scripts/context-governor-compact.py",
    PLUGIN / "scripts/context-governor-mcp.py",
    PLUGIN / "scripts/ingest_codebase.py",
)
FORBIDDEN_RUNTIME_DEFAULTS = (
    ".hermes/semantic-memory.db",
    ".hermes/context-governor",
    ".ares/semantic-memory.db",
)


def test_claude_runtime_defaults_use_standalone_stores():
    mcp = json.loads((PLUGIN / ".mcp.json").read_text(encoding="utf-8"))
    servers = mcp["mcpServers"]

    assert servers["semantic-memory"]["env"]["SEMANTIC_MEMORY_DIR"] == "${HOME}/.local/share/semantic-memory"
    assert servers["semantic-memory-admin"]["env"]["SEMANTIC_MEMORY_DIR"] == "${HOME}/.local/share/semantic-memory"
    assert servers["context-governor"]["env"]["CONTEXT_GOVERNOR_STORE"] == "${HOME}/.local/share/context-governor"

    active_runtime = "\n".join(path.read_text(encoding="utf-8") for path in RUNTIME_FILES)
    assert "$HOME/.local/share/semantic-memory" in active_runtime
    assert ".local/share/context-governor" in active_runtime
    launcher = (PLUGIN / "scripts/run-server.sh").read_text(encoding="utf-8")
    assert "semantic-memory-launch.sh" in launcher
    assert 'mkdir -p "$SM_DIR"' not in launcher
    for forbidden in FORBIDDEN_RUNTIME_DEFAULTS:
        assert forbidden not in active_runtime
