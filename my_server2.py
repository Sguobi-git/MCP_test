from prefab_ui.app import PrefabApp
from prefab_ui.components import Column, Heading, Badge, Row, Text
from fastmcp import FastMCP

mcp = FastMCP("My second MCP Server")

@mcp.tool(app=True)
def greet(name: str) -> PrefabApp:
    with Column(gap=4, css_class="p-6") as view:
        Heading(f"Hello, {name}!")
        with Row(gap=2, align="center"):
            Text("Status")
            Badge("Greeted", variant="success")
    return PrefabApp(view=view)

if __name__ == "__main__":
    mcp.run(transport="http", port=8000)