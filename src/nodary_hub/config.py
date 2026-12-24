from dotenv import load_dotenv, set_key
from pathlib import Path
import os

ENV_DIR = Path.home() / ".nodary"
ENV_DIR.mkdir(exist_ok=True)
ENV_FILE = ENV_DIR / ".env"

DEFAULTS = {
    "TIMEOUT_LEN": "10",
    "my_API_PORT": "8000",
    "my_HOST": "127.0.0.1",
    "OBS_HOST": "localhost",
    "OBS_PORT": "4455",
    "OBS_PASSWORD": "changeme",
    "LM_STUDIO_HOST": "localhost",
    "MASTER_KEY_PATH": "docs/masterkey.md",
    "AUTHENTICATION_CODE": "1234",
    "LLM_AUTHENTICATION_CODE": "5678",
}


def load_current_config():
    if not os.path.exists(ENV_FILE):
        save_config(DEFAULTS)
    load_dotenv(ENV_FILE, override=True)
    result = {}
    for env_key, placeholder in DEFAULTS.items():
        result[env_key] = os.getenv(env_key, placeholder)
    return result


def save_config(updated):
    for env_key, placeholder in updated.items():
        set_key(ENV_FILE, env_key, placeholder)


def edit_config_cli():
    current = load_current_config()
    for env_key, placeholder in current.items():
        print(f"{env_key}: {placeholder}")

    choice = input("\nEnter which one you'd like to change: ").strip()

    if choice not in current:
        print(f"'{choice}' invalid")
        return

    new_value = input(f"Enter new value for {choice}: ").strip()
    save_config({choice: new_value})
    print(f"Updated {choice}!")
