import requests
import allure
from utils.config_loader import TestConfig

class BookerAuth:
    def __init__(self):
        self.url = f"{TestConfig.BOOKER_URL}/auth"

    @allure.step("Booker API: Отримання токена")
    def get_token(self, username="admin", password="password123"):
        payload = {"username": username, "password": password}
        response = requests.post(self.url, json=payload)
        # Додамо логування прямо тут, оскільки ми не маємо api_client
        allure.attach(response.text, name="Auth Response", attachment_type=allure.attachment_type.TEXT)
        return response.json().get("token")