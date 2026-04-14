# Jokes MCP Server

A simple [Model Context Protocol](https://modelcontextprotocol.io/) server that exposes 100 jokes from a local text file.

## Requirements

- Python 3.10+

## Setup

```bash
pip install -r requirements.txt
```

## Running the server

```bash
python server.py
```

The server uses **stdio transport**, which is the standard for local MCP servers consumed by clients like Claude Desktop.

## Available tools

| Tool | Description |
|---|---|
| `get_random_joke()` | Returns a random joke |
| `get_joke_by_index(index)` | Returns the joke at the given 0-based index |
| `list_jokes(start, count)` | Returns a slice of jokes (default: first 10) |
| `joke_count()` | Returns the total number of jokes |

## Connecting to Claude Desktop

Add the following to your `claude_desktop_config.json` (usually at `~/Library/Application Support/Claude/claude_desktop_config.json` on macOS):

```json
{
  "mcpServers": {
    "jokes": {
      "command": "python",
      "args": ["/Users/lukasz.grzesik/IdeaProjects/mcp-test/server.py"]
    }
  }
}
```

Replace `/absolute/path/to/server.py` with the actual path to `server.py` on your machine.

## Testing with the MCP CLI

```bash
npx @modelcontextprotocol/inspector /Users/lukasz.grzesik/IdeaProjects/mcp-test/.venv/bin/python3 /Users/lukasz.grzesik/IdeaProjects/mcp-test/server.py
```

This opens an interactive inspector in your browser where you can call each tool manually.
