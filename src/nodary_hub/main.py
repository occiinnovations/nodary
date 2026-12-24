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

# Env Variables
logfile = open("trigger_logs.csv", "a", encoding="utf-8")  # Opens a CSV File

user_AUTH = os.getenv("AUTHENTICATION_CODE")
AI_AUTH = os.getenv("LLM_AUTHENTICATION_CODE")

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


@nodary_main.post("/off/{incoming_passcode}")
def turn_off(incoming_passcode: str):
    if incoming_passcode == user_AUTH:
        logfile.close()
        os._exit(0)


@nodary_main.post("/{incoming_integer}/{incoming_passcode}")
def catch_number(incoming_integer: int, incoming_passcode: str):

    if str(incoming_passcode) != str(user_AUTH) and str(incoming_passcode) != str(AI_AUTH):

        logfile.write(
            f"UNAUTHORIZED_INPUT,{incoming_integer},REJECTED,{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        logfile.flush()

        return "Wrong Password!"
    if str(incoming_passcode) == str(user_AUTH):
        if incoming_integer not in MASTER_CONTROL_DICT.keys():
            return f"{incoming_integer} not found!"

        logfile.write(
            f"USER,{incoming_integer},{MASTER_CONTROL_DICT[incoming_integer][1]},APPROVED,{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        logfile.flush()

    if str(incoming_passcode) == str(AI_AUTH):
        if incoming_integer not in MASTER_CONTROL_DICT.keys():
            return f"{incoming_integer} not found!"
        logfile.write(
            f"LLM,{incoming_integer},{MASTER_CONTROL_DICT[incoming_integer][1]},APPROVED,{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        logfile.flush()

    if incoming_integer in MASTER_CONTROL_DICT.keys():
        the_action = MASTER_CONTROL_DICT[incoming_integer][0]

        if callable(the_action):
            if incoming_integer in obs_module.OBS_CONTROL_DICT:
                RUNIT = the_action(obs_client)
                return RUNIT if RUNIT is not None else "Success"
            RUNIT = the_action()
            return RUNIT if RUNIT is not None else "Success"

        obs_client.call(the_action)
        return f"Success"


uvicorn.run(nodary_main, host=my_host, port=my_port, access_log=False)

logfile.close()
