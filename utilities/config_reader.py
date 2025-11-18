import os
from dotenv import load_dotenv
load_dotenv()
SAUCE_USERNAME = os.getenv("SAUCE_USERNAME")
SAUCE_PASSWORD = os.getenv("SAUCE_PASSWORD")
BASE_URL = os.getenv("BASE_URL")