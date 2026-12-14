import requests
from mcp.server.mcpserver import MCPServer
import os
from dotenv import load_dotenv
from datetime import datetime

load_dotenv()

mcp = MCPServer("nodary")
KEY = open(os.getenv("MASTER_KEY_PATH")).read()


@mcp.tool(description=KEY)
def run(num: int) -> str:
    logfile = open("trigger_logs.csv", "a", encoding="utf-8")
    try:
        logfile.write(
            f"Model triggered {num} at {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        r = requests.post(
            f'http://{os.getenv("my_HOST")}:{int(os.getenv("my_API_PORT"))}/{num}', timeout=5)

        return f"HTTP {r.status_code}"
    except Exception as e:
        return f"Failed: {e}"

    finally:
        logfile.close()


mcp.run()
