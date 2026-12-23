# Nodary

Nodary is a modular Python tool that uses a local API server to control your applications such as Webots and OBS in one spot using a variety of inputs.

This repo is designed to connect to a large amount of applications and connect them in one place. This is helpful for livestreams, repetitive simulation tests, and desktop automation tasks.

Nodary will soon be having the project [churchswap](https://github.com/occiinnovations/churchswap) integrated to a module, in which YOLO will be able to act as an input source.

## File Directory

```text
Nodary/
│
├── .github/
├── docs/
│   └── masterkey.md               # integer opcode reference key
│
├── src/nodary_hub
│   │
│   ├── lm_studio_module/
│   │   └── mvp_connect.py         # MCP 
│   │
│   ├── obs_module/
│   │   ├── __init__.py
│   │   ├── obs_controls.py        # dictionary of controls from OBS
│   │   └── obs_stuff.py           # OBS helper functions
│   │
│   ├── pyautogui_module/
│   │   ├── __init__.py
│   │   └── keyboard_auto.py       # dictionary of PyAutoGUI keyboard & hotkey controls
│   │
│   ├── webots_module/
│   │   ├── __init__.py
│   │   ├── webots_controls.py     # dictionary of Webots function integers
│   │   └── webots_functions.py    # Webots functions 
│   │
│   ├─ cli.py 
│   ├─ config.py                  # Auto-generates and updates local .env settings
│   ├─ main.py                    # central FastAPI control server
│   ├─ masterkey.md               # Integer opcode reference key
│   └─ test.py                     # manual integer input 
│
├── .env                           # Auto-generated on launch
├── .gitignore
├── LICENSE
├── pyproject.toml
├── README.md
├── requirements.txt
└── trigger_logs.csv               # Created upon first integer sent
```

## How it Works

The program runs a server using FastAPI. When another script (terminal input, eventlistener, etc) sends a single number to the server, it verifies if the integer is in a specific module dictionary and runs the associated function.

## Quick Start

### Installation

You may install straight from pip.

```bash
pip install nodary-hub
```

### Config

Run this block to open configs.

```bash
nodary-hub config
```

It follows a template similar to this. This template is also what should be used for development:

```txt
my_API_PORT= enteryourport
my_HOST= enteryourhost

OBS_HOST= enterobshost
OBS_PORT= enterobsport
OBS_PASSWORD= "enteryourobspassword"

LM_STUDIO_HOST= enterlmstudiohost 
MASTER_KEY_PATH= "docs/masterkey.md"

AUTHENTICATION_CODE = "enterapasscodeofchoice"
LLM_AUTHENTICATION_CODE = "enterapasscodeofchoice"
```

### How to Use

1. After setting desired config, run this:

   ```bash
   nodary-hub on
   ```

2. Run different integers by typing nodary-, then an integer that is valid:

   ```bash
   nodary-{int}
   ```

3. Run this to deactivate the server.

   ```bash
   nodary-hub off
   ```

### LLM Setup

Add the following entry to your client's `mcp.json` / `claude_desktop_config.json`:

```json
{
  "mcpServers": {
    "nodary": {
      "command": "python",
      "args": [
        "C:/path/to/Nodary/src/nodary_hub/lm_studio_module/mvp_connect.py"
      ],
      "cwd": "C:/path/to/Nodary"
    }
  }
}
```

Once it is added, run this:

   ```bash
   python src/lm_studio_module/mvp_connect.py
   ```

## Usage of Dictionaries

Each module in Nodary has a control dictionary of its own. This makes it easier to develop features and debug issues.

```python
PY_AUTO_GUI_CONTROL_DICT = {
    25: (lambda: pyg.press('enter'), "enter"),
    26: (lambda: pyg.press('f1'), "f1"),

    27: (lambda: pyg.press('ctrl'), "ctrl"),
    28: (lambda: pyg.press('ctrlleft'), "ctrlleft"),
    29: (lambda: pyg.press('ctrlright'), "ctrlright"),

    30: (lambda: pyg.press('alt'), "alt"),
    31: (lambda: pyg.press('shift'), "shift"),
    32: (lambda: pyg.press('win'), "win"),

    33: (lambda: pyg.press('up'), "up"),
    34: (lambda: pyg.press('down'), "down"),
    35: (lambda: pyg.press('right'), "right"),
    36: (lambda: pyg.press('left'), "left")

    ...

}
```

Each dictionary across modules is then imported by one dictionary when 'nodary-on' is entered, as so:

```python
MASTER_CONTROL_DICT = {
    **obs_module.OBS_CONTROL_DICT,
    ** webots_module.WEBOTS_CONTROL_DICT,
    ** pyautogui_module.PY_AUTO_GUI_CONTROL_DICT,
}
```

Do note that the dictionaries use the syntax described in the CSV section below.

## CSV

A feature I have decided to implement is a timestamp for every integer pushed to the main server. Furthermore, utilizing tuples as the values for the dictionaries allows for more detailed logs.

```python
# main.py partial snippet

logfile = open("trigger_logs.csv", "a", encoding="utf-8")  # Opens CSV File

...

if incoming_passcode == user_AUTH:
    logfile.write(
            f"User,{incoming_integer}{MASTER_CONTROL_DICT[incoming_integer][1]},APPROVED,{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")

            # Example Structure
            # CONTROL_DICT = { {int} : (function, "function")}

```

Using `test.py` as a control system for the user, and `mvp_connect.py` for LLMs, there are respective  timestamps indicating who sent an integer.

Nodary automatically creates a new CSV file called `trigger_logs.csv` if not yet present, and appends timestamps to prevent overwriting.

## License

This project is licensed under the **MIT License**. see the [LICENSE](LICENSE) file for details.
