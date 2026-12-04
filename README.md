# MCP portfolio

## Goal

Build an MCP (Model Context Protocol) server that exposes my skills, projects, and experience as tools an AI assistant can call.

## Implementation

1. Setup

```sh
uv init portfolio-mcp
cd portfolio-mcp
uv venv
source .venv/bin/activate
uv add "mcp[cli]"
```

2. Create `data/skills.json` and add data

```sh
{
  "skills": [
    {"name": "Cooking", "category": "food", "level": "advanced", "years": 3},
    {"name": "Painting", "category": "art", "level": "beginner", "years": 1},
  ]
}
```

```sh
nano server.py
```

```py
import json
from pathlib import Path
# New version does not use FastMCP anymore
from mcp.server.mcpserver import MCPServer

mcp = MCPServer("portfolio")
DATA = Path(__file__).parent / "data" / "skills.json"

@mcp.tool()
def list_skills(category: str | None = None) -> list[dict]:
    """List my skills, optionally filtered by category (e.g. 'languages', 'devops')."""
    skills = json.loads(DATA.read_text())["skills"]
    if category:
        skills = [s for s in skills if s["category"].lower() == category.lower()]
    return skills

if __name__ == "__main__":
    mcp.run()  # stdio by default
```

3. Run server and access the inspector

```sh
uv run mcp dev server.py
```

4. Connect the mcp server to a coding agent (e.g., Pi)

```sh
pi mcp add portfolio -- uv run --directory /path/portfolio-mcp python server.py

pi mcp list

# Run pi and ask questions like, `Using my portfolio server, what are my advanced skills?`
pi
```

## Outcome

A user connects it to their coding agents, like Pi, OpenCode, Claude Code, Codex, etc., asks "what has this person built with Python?", and gets answers drawn from  data.
