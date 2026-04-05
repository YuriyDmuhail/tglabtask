import requests
import allure

class ApiClient:
    def __init__(self, base_url: str):
        self.base_url = base_url
        self.session = requests.Session()

    def _log_request(self, payload=None):
        if payload:
            allure.attach(str(payload), name="Request Payload", attachment_type=allure.attachment_type.JSON)

    def _log_response(self, response: requests.Response):
        allure.attach(response.text, name="Response Body", attachment_type=allure.attachment_type.TEXT)

    @allure.step("Відправляємо POST запит на {path}")
    def post(self, path: str, payload: dict = None) -> requests.Response:
        url = f"{self.base_url}{path}"
        self._log_request(payload)

        response = self.session.post(url, json=payload)
        self._log_response(response)
        return response

    @allure.step("Відправляємо GET запит на {path}")
    def get(self, path: str, params: dict = None) -> requests.Response:
        url = f"{self.base_url}{path}"
        self._log_request(params)

        response = self.session.get(url, params=params)
        self._log_response(response)
        return response