import requests
from dotenv import load_dotenv
import os
from datetime import datetime

load_dotenv()

saved_password = os.getenv("AUTHENTICATION_CODE")


while True:
    num = input("Enter integer to trigger: ")
    if num.lower() == 'exit':
        break

    # This automatically shoots the number to the main server
    requests.post(
        f'http://{os.getenv("my_HOST")}:{os.getenv("my_API_PORT")}/{num}/{saved_password}')
