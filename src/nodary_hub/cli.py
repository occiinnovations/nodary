import os
import sys
from dotenv import load_dotenv
import requests
from config import *

ENV_PATH = os.path.expanduser("~/.nodary.env")
cfg = load_current_config


def hub():

    load_current_config()

    if len(sys.argv) > 1 and sys.argv[1] == "on":
        import main

    elif len(sys.argv) > 1 and sys.argv[1] == "off":
        load_dotenv()
        host = os.getenv("my_HOST")
        port = os.getenv("my_API_PORT")
        password = os.getenv("AUTHENTICATION_CODE")
        requests.post(f"http://{host}:{port}/off/{password}")

    elif len(sys.argv) > 1 and sys.argv[1] == "config":
        edit_config_cli()
        return


def send():
    load_dotenv()
    host = os.getenv("my_HOST")
    port = os.getenv("my_API_PORT")
    password = os.getenv("AUTHENTICATION_CODE")

    # Extracts the integer from the command name (e.g. "nodary-9.exe" -> "9")
    cmd = os.path.basename(sys.argv[0]).replace(".exe", "")
    num = cmd.split("-")[-1]

    requests.post(f"http://{host}:{port}/{num}/{password}")
