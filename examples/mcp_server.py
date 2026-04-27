"""Run Lodestar as an MCP server.

This is equivalent to `lodestar serve --mcp` from the CLI. Use this if
you want to embed the server in another Python process.

To connect from Claude Desktop, add an entry to your MCP config like:

    {
      "mcpServers": {
        "lodestar": {
          "command": "lodestar",
          "args": ["serve", "--mcp"]
        }
      }
    }
"""
from lodestar.adapters.mcp_server import run_mcp_server

if __name__ == "__main__":
    run_mcp_server()
