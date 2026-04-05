import allure

class ApiVerifier:
    """Зручні перевірки та отримання API-відповідей на базі NetSniffer."""

    def __init__(self, sniff):
        self.sniff = sniff

    def _wait(self, endpoint, timeout=None):
        """Внутрішній метод для очікування запиту та парсингу відповіді."""
        if timeout is None:
            timeout = 10

        req = self.sniff.wait_contract(endpoint, timeout=timeout)
        resp = self.sniff.response_json(req)
        return req, resp

    @allure.step("Отримуємо JSON відповідь від бекенду")
    def resp(self, endpoint, timeout=None) -> dict:
        """
        Спрощений метод, який чекає на запит за контрактом
        і повертає лише розпарсений JSON відповіді.
        """
        _, response_json = self._wait(endpoint, timeout)
        return response_json
