import json
from pathlib import Path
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
