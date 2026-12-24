import requests
from mcp.server.mcpserver import MCPServer
import os
from dotenv import load_dotenv
from config import *
from pathlib import Path

load_current_config()


mcp = MCPServer("nodary")
KEY = (Path(__file__).resolve().parent /
       "masterkey.md").read_text(encoding="utf-8")
timeout_time = os.getenv("TIMEOUT_LEN")


@mcp.tool(
    description=(
        f"Format input strictly as 'int/password' (e.g. '6/5678'). "

        f"Ask the user for the password if you do not have it. If you are given the password and later it stops working, notify user\n\n{KEY}"

    )
)
def run(command: str) -> str:

    try:
        r = requests.post(
            f'http://{os.getenv("my_HOST")}:{int(os.getenv("my_API_PORT"))}/{command}', timeout=int(timeout_time or 10))

        return f"HTTP {r.status_code}: {r.text}"
    except Exception as e:
        return f"Failed: {e}"


mcp.run()
