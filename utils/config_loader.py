import os
from dotenv import load_dotenv

load_dotenv()

class TestConfig:
    EXISTING_USER = os.getenv("PROD_USER_LOGIN", "default_user")
    EXISTING_PASS = os.getenv("PROD_USER_PASSWORD", "default_pass")

    # --- Налаштування середовищ ---
    ENV_URLS = {
        "dev1": "https://dev1.demoblaze.com",
        "dev2": "https://dev2.demoblaze.com",
        "preprod": "https://pre.demoblaze.com",
        "prod": "https://www.demoblaze.com"
    }

    API_URLS = {
        "dev1": "https://api-dev1.demoblaze.com",
        "dev2": "https://api-dev2.demoblaze.com",
        "preprod": "https://api-pre.demoblaze.com",
        "prod": "https://api.demoblaze.com"
    }

    BOOKER_URL = "https://restful-booker.herokuapp.com"