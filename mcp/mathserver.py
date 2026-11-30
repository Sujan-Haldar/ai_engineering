from mcp.server.fastmcp import FastMCP

mcp = FastMCP("MATH")

@mcp.tool()
def add_number(a:int,b:int)->int:
    """
    Add two numer
    """
    return a+b;
@mcp.tool()
def multiple(a:int,b:int)->int:
    """
    Multiply two number
    """
    return a*b;

if __name__ == "__main__":
    mcp.run(transport="stdio")