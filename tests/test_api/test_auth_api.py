import pytest
import allure
from api.contracts import SignUpContract, LoginContract
from api.response_verifier import ResponseVerifier
from utils.config_loader import TestConfig

@allure.feature("API: Авторизація та Реєстрація")
class TestAuthApi:

    @allure.title("Реєстрація (Sign up) - {test_id}")
    @pytest.mark.parametrize(
        "user_type, expected_msg, test_id",
        [
            ("new", "", "Позитивний кейс (новий юзер)"),
            ("existing", "This user already exist.", "Негативний кейс (існуючий юзер)")
        ]
    )
    def test_api_signup(self, api_client, user_factory, user_type, expected_msg, test_id):
        # Отримуємо креди з фабрики або конфігу
        user = user_factory() if user_type == "new" else {"username": TestConfig.EXISTING_USER,
                                                          "password": TestConfig.EXISTING_PASS}

        response = api_client.post(SignUpContract.path, payload=user)

        ResponseVerifier.assert_status(response)
        ResponseVerifier.assert_response_time(response, max_time_ms=1500)
        ResponseVerifier.assert_message_in_response(response, expected_msg)

    @allure.title("Авторизація (Log in) - {test_id}")
    @pytest.mark.parametrize(
        "user_type, expected_status, test_id",
        [
            ("existing", 200, "Успішний вхід"),
            ("new", 200, "Неуспішний вхід (неіснуючий юзер)")
        ]
    )
    def test_api_login(self, api_client, user_factory, user_type, expected_status, test_id):

        payload = user_factory() if user_type == "new" else {"username": TestConfig.EXISTING_USER,
                                                          "password": TestConfig.EXISTING_PASS}

        response = api_client.post(LoginContract.path, payload)

        ResponseVerifier.assert_status(response, expected_status)
        ResponseVerifier.assert_response_time(response, max_time_ms=1500)

        if user_type == "existing":
            ResponseVerifier.assert_auth_token_present(response)
        else:
            ResponseVerifier.assert_message_in_response(response, "User does not exist.")