from mcp.server.fastmcp import FastMCP

mcp = FastMCP("Weather")

@mcp.tool()
def get_weather(location:str)->str:
    """
    Get the location of the weather.
    """
    return f"Very hot in {location}."

if __name__ == "__main__":
    mcp.run(transport="streamable-http")