import json
import time
import allure
from seleniumwire.utils import decode as sw_decode

class NetSniffer:
    """Клас для перехоплення мережевого трафіку через selenium-wire."""

    def __init__(self, driver, api_url):
        self.driver = driver
        self.api_url = api_url

    @allure.step("Скидаємо історію мережевих запитів (Snap)")
    def snap(self):
        """Очищає всі попередні запити, щоб ми ловили лише нові після нашої дії."""
        del self.driver.requests

    def wait_contract(self, endpoint, timeout=10):
        """
        Чекає, поки з'явиться запит, повний URL якого містить базовий URL середовища + шлях контракту,
        і який має відповідь (response).
        """
        expected_url = f"{self.api_url}{endpoint.path}"

        end_time = time.time() + timeout
        while time.time() < end_time:
            # Проходимося по всіх перехоплених запитах
            for request in self.driver.requests:
                # Шукаємо наш склеєний expected_url замість старого url_pattern
                if request.response and expected_url in request.url:
                    return request
            time.sleep(0.5)

        raise TimeoutError(f"Запит до '{expected_url}' не знайдено за {timeout} секунд!")

    def response_json(self, request) -> dict:
        """
        Дістає тіло відповіді з перехопленого запиту і перетворює його на Python словник (JSON).
        Автоматично розпаковує gzip/deflate, якщо бекенд стиснув відповідь.
        """
        raw_body = request.response.body

        content_encoding = request.response.headers.get('Content-Encoding', 'identity')

        decompressed_body = sw_decode(raw_body, content_encoding)

        body_str = decompressed_body.decode('utf-8')

        try:
            return json.loads(body_str)
        except json.JSONDecodeError:
            # Обробка для випадків, коли бекенд віддає звичайний текст замість JSON
            return {"text_response": body_str}