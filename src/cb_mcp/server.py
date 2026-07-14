from fastmcp import FastMCP

mcp = FastMCP("cb-mcp")

@mcp.tool()
def ping() -> str:
    return "pong"

if __name__ == "__main__":
    mcp.run()
