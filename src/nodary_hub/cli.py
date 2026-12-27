import os
import sys
import requests
from config import *

load_current_config()
pastlogscount = int(os.getenv("PAST_LOGS_COUNT", "20"))


def hub():

    load_current_config()

    if len(sys.argv) > 1 and sys.argv[1] == "on":
        import main

    elif len(sys.argv) > 1 and sys.argv[1] == "off":
        load_current_config()
        host = os.getenv("my_HOST")
        port = os.getenv("my_API_PORT")
        password = os.getenv("AUTHENTICATION_CODE")
        requests.post(f"http://{host}:{port}/off/{password}")

    elif len(sys.argv) > 1 and sys.argv[1] == "config":
        edit_config_cli()
        return

    elif len(sys.argv) > 1 and sys.argv[1] == "logs":
        if not os.path.exists("trigger_logs.csv"):
            print("No logs found yet.")
            return
        with open("trigger_logs.csv", "r", encoding="utf-8") as f:
            lines = f.readlines()
            for line in lines[-pastlogscount:]:
                print(line.strip())
        return

    elif len(sys.argv) > 1 and sys.argv[1] == "mcp":
        from lm_studio_module import mvp_connect
        return


def send():
    load_current_config()
    host = os.getenv("my_HOST")
    port = os.getenv("my_API_PORT")
    password = os.getenv("AUTHENTICATION_CODE")
    timeout_time = os.getenv('TIMEOUT_LEN')

    # Extracts the integer from the command name (e.g. "nodary-9.exe" -> "9")
    cmd = os.path.basename(sys.argv[0]).replace(".exe", "")
    num = cmd.split("-")[-1]

    requests.post(
        f"http://{host}:{port}/{num}/{password}", timeout=int(timeout_time))
