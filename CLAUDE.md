# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

# Context
Python project implementing a simple MCP (Model Context Protocol) server that exposes jokes from a local text file.

# Task
1. Implement a simple MCP server that exposes data from a local text file
2. The file is a list of lines with jokes (generate a 100-joke file)
3. Add a README describing how to run the server locally

# Project Structure (once implemented)
- `server.py` — MCP server entry point, exposes joke tools/resources
- `jokes.txt` — 100 jokes, one per line
- `README.md` — setup and usage instructions
- `pyproject.toml` or `requirements.txt` — dependencies

# Key Dependencies
- `mcp` — the MCP Python SDK (`pip install mcp`)
- Python 3.10+

# Running the Server
```bash
# Install dependencies
pip install mcp

# Run the server (stdio transport, for use with MCP clients like Claude Desktop)
python server.py
```

# MCP Server Design
- Use `stdio` transport (standard for local MCP servers)
- Expose jokes via MCP **tools** (e.g., `get_random_joke`, `get_joke_by_index`, `list_jokes`)
- Read `jokes.txt` at startup; one joke per line
- Tool definitions use the `@mcp.tool()` decorator pattern from the MCP SDK
