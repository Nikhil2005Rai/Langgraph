from mcp.server.fastmcp import FastMCP

mcp = FastMCP("Math") #gave server name

@mcp.tool()
def add(a:int, b:int) -> int:
    """_summary_
    Add two numbers
    """
    return a+b

@mcp.tool()
def multiply(a:int, b:int) -> int:
    """
    Multiply two numbers
    """ 
    return a*b

"""
The transport="studio" arguments tell the server to:
Use standard input/output (stdin and stdout) to recieve and respond to the tool function calls
"""

if __name__ == "__main__":
    mcp.run(transport="stdio")