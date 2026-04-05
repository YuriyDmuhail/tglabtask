import allure
import requests

class ResponseVerifier:
    """Клас для перевірки відповідей від прямого API-клієнта (requests)"""

    @staticmethod
    @allure.step("Перевіряємо, що статус-код дорівнює {expected_status}")
    def assert_status(response: requests.Response, expected_status: int = 200):
        actual_status = response.status_code
        assert actual_status == expected_status, \
            f"Очікували статус {expected_status}, але отримали {actual_status}. Відповідь: {response.text}"

    @staticmethod
    @allure.step("Перевіряємо, що у відповіді є повідомлення '{expected_message}'")
    def assert_message_in_response(response: requests.Response, expected_message: str):
        text = response.text
        assert expected_message in text, \
            f"Очікували знайти '{expected_message}' у відповіді, але отримали: '{text}'"

    @staticmethod
    @allure.step("Перевіряємо, що час відповіді менший за {max_time_ms} мс")
    def assert_response_time(response: requests.Response, max_time_ms: int = 2000):
        # .elapsed.total_seconds() повертає час у секундах, множимо на 1000 для мілісекунд
        actual_time_ms = response.elapsed.total_seconds() * 1000
        assert actual_time_ms < max_time_ms, \
            f"Відповідь надто повільна! Очікувалось до {max_time_ms} мс, а отримано {actual_time_ms:.2f} мс"

    @staticmethod
    @allure.step("Перевіряємо успішну авторизацію (наявність Auth_token)")
    def assert_auth_token_present(response: requests.Response):
        text = response.text
        assert "Auth_token:" in text, \
            f"Не знайдено токен авторизації у відповіді: '{text}'"