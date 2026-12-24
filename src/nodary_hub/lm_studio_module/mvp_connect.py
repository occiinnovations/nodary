import requests
from mcp.server.mcpserver import MCPServer
import os
from dotenv import load_dotenv
from config import *
from pathlib import Path

load_current_config()
load_dotenv()


mcp = MCPServer("nodary")
KEY = (Path(__file__).resolve().parent.parent /
       "masterkey.md").read_text(encoding="utf-8")
passcode = os.getenv("AUTHENTICATION_CODE")


@mcp.tool(description=KEY)
def run(num: int) -> str:
    try:
        r = requests.post(
            f'http://{os.getenv("my_HOST")}:{int(os.getenv("my_API_PORT"))}/{num}/{passcode}', timeout=10)

        return f"HTTP {r.status_code}"
    except Exception as e:
        return f"Failed: {e}"


mcp.run()
