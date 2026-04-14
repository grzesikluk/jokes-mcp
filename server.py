import random
from pathlib import Path

from mcp.server.fastmcp import FastMCP

JOKES_FILE = Path(__file__).parent / "jokes.txt"

mcp = FastMCP("Jokes Server")

def _load_jokes() -> list[str]:
    return [line.strip() for line in JOKES_FILE.read_text().splitlines() if line.strip()]


@mcp.tool()
def get_random_joke() -> str:
    """Return a random joke."""
    jokes = _load_jokes()
    return random.choice(jokes)


@mcp.tool()
def get_joke_by_index(index: int) -> str:
    """Return a joke by its 0-based index.

    Args:
        index: Zero-based position of the joke (0 to 99).
    """
    jokes = _load_jokes()
    if index < 0 or index >= len(jokes):
        raise ValueError(f"Index must be between 0 and {len(jokes) - 1}, got {index}")
    return jokes[index]


@mcp.tool()
def list_jokes(start: int = 0, count: int = 10) -> list[str]:
    """Return a slice of jokes.

    Args:
        start: Starting index (default 0).
        count: Number of jokes to return (default 10, max 100).
    """
    jokes = _load_jokes()
    count = min(count, 100)
    return jokes[start : start + count]


@mcp.tool()
def joke_count() -> int:
    """Return the total number of jokes available."""
    return len(_load_jokes())


if __name__ == "__main__":
    mcp.run()
