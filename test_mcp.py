
import asyncio
import os
import sys

from autogen_ext.tools.mcp import (
    StdioServerParams,
    mcp_server_tools
)


async def main():

    print("Connecting to AR FASHIONS & GIFTS MCP Server...")

    server_params = StdioServerParams(
        command=sys.executable,
        args=[os.path.abspath("mcp_server.py")]
    )

    tools = await mcp_server_tools(server_params)

    print("\nMCP CONNECTION SUCCESSFUL!")
    print("\nAvailable MCP Tools:")

    for tool in tools:
        print("-", tool.name)

    print("\nTotal MCP Tools:", len(tools))


asyncio.run(main())
