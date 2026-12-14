import requests
from dotenv import load_dotenv
import os
from datetime import datetime

load_dotenv()


logfile = open("trigger_logs.csv", "a", encoding="utf-8")

while True:
    num = input("Enter integer to trigger: ")
    if num.lower() == 'exit':
        break

    # This automatically shoots the number to the main server
    requests.post(
        f'http://{os.getenv("my_HOST")}:{os.getenv("my_API_PORT")}/{num}')

    logfile.write(
        f"User triggered {num} at {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")

logfile.close()
