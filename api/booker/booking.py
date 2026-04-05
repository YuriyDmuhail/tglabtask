import requests
import allure
from utils.config_loader import TestConfig

class BookerBooking:
    def __init__(self):
        self.base_url = f"{TestConfig.BOOKER_URL}/booking"

    @allure.step("Booker API: Створити бронювання")
    def create(self, data):
        response = requests.post(self.base_url, json=data)
        return response

    @allure.step("Booker API: Отримати бронювання #{booking_id}")
    def get_by_id(self, booking_id):
        response = requests.get(f"{self.base_url}/{booking_id}")
        return response

    @allure.step("Booker API: Оновити бронювання #{booking_id}")
    def update(self, booking_id, data, token):
        headers = {"Cookie": f"token={token}", "Content-Type": "application/json"}
        response = requests.put(f"{self.base_url}/{booking_id}", json=data, headers=headers)
        return response

    @allure.step("Booker API: Видалити бронювання #{booking_id}")
    def delete(self, booking_id, token):
        headers = {"Cookie": f"token={token}"}
        response = requests.delete(f"{self.base_url}/{booking_id}", headers=headers)
        return response