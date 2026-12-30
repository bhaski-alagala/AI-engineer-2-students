"""Lab 14: a to-do list offered to AI apps through MCP (Model Context Protocol)."""
import json, pathlib
from mcp.server.fastmcp import FastMCP

FILE = pathlib.Path(__file__).parent / "todo.json"
mcp = FastMCP("todo")

@mcp.tool()
def list_tasks() -> list[str]:
    """List all tasks."""
    return json.loads(FILE.read_text()) if FILE.exists() else []

@mcp.tool()
def add_task(task: str) -> str:
    """Add one task."""
    FILE.write_text(json.dumps(list_tasks() + [task.strip()[:200]]))
    return "Added"

if __name__ == "__main__":
    mcp.run()
