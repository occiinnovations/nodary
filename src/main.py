import uvicorn
from obswebsocket import obsws, requests
from fastapi import FastAPI
from dotenv import load_dotenv
import os
import pyautogui as pyg

from datetime import datetime

import obs_module
import pyautogui_module
import webots_module

load_dotenv()

# Initial Variables
logfile = open("trigger_logs.csv", "a", encoding="utf-8")  # Opens a CSV File

my_host = os.getenv("my_HOST")
my_port = int(os.getenv("my_API_PORT"))

obs_data_tuple = obs_module.obs_time()  # Saves OBS Connection Data
obs_client = obsws(*obs_data_tuple)

nodary_main = FastAPI()

# Combines different dictionaries into one.
MASTER_CONTROL_DICT = {
    **obs_module.OBS_CONTROL_DICT,
    ** webots_module.WEBOTS_CONTROL_DICT,
    ** pyautogui_module.PY_AUTO_GUI_CONTROL_DICT,
}


@nodary_main.post("/{incoming_integer}/{incoming_passcode}")
def catch_number(incoming_integer: int, incoming_passcode: str):

    if incoming_passcode != os.getenv("AUTHENTICATION_CODE"):
        logfile.write(
            f"User,{incoming_integer},REJECTED,{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")

        return "Wrong!"
    logfile.write(
        f"User,{incoming_integer},APPROVED,{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
    logfile.flush()
    if incoming_integer in MASTER_CONTROL_DICT.keys():
        the_action = MASTER_CONTROL_DICT[incoming_integer]

        if callable(the_action):
            if incoming_integer in obs_module.OBS_CONTROL_DICT:
                return the_action(obs_client)
            return the_action()
        obs_client.call(the_action)


uvicorn.run(nodary_main, host=my_host, port=my_port, access_log=False)

logfile.close()
