import pytest
import allure
from utils.config_loader import TestConfig

@allure.feature("Сторінка Авторизації/Реєстрації")
class TestAuthorization:

    # --- Допоміжний метод для зменшення дублювання коду ---
    def _get_credentials(self, user_type, user_factory):
        """Повертає (username, password) залежно від типу користувача."""
        if user_type == "new":
            user = user_factory()
            return user["username"], user["password"]
        return TestConfig.EXISTING_USER, TestConfig.EXISTING_PASS

    # ==================== SIGN UP ====================
    @allure.title("Реєстрація користувача (Sign up) - {test_id}")
    @pytest.mark.parametrize(
        "user_type, expected_alert, test_id",
        [
            ("new", "Sign up successful.", "Позитивний кейс (новий юзер)"),
            ("existing", "This user already exist.", "Негативний кейс (існуючий юзер)")
        ],
        ids=["positive", "negative"]
    )
    def test_signup(self, auth_page, user_factory, user_type, expected_alert, test_id):
        username, password = self._get_credentials(user_type, user_factory)

        with allure.step(f"Заповнення форми реєстрації даними: логін='{username}'"):
            auth_page.open_sign_up_modal()
            auth_page.fill_sign_up_form(username, password)
            auth_page.click_sign_up_button()

        with allure.step(f"Перевірка алерта: очікуємо '{expected_alert}'"):
            assert auth_page.get_alert_text_and_accept() == expected_alert

    # ==================== LOG IN ====================
    @allure.title("Успішна авторизація (Sign in)")
    def test_successful_signin(self, auth_page):
        username = TestConfig.EXISTING_USER
        password = TestConfig.EXISTING_PASS

        with allure.step(f"Заповнення форми авторизації існуючим юзером: '{username}'"):
            auth_page.open_log_in_modal()
            auth_page.fill_log_in_form(username, password)
            auth_page.click_log_in_button()

        with allure.step("Перевірка алерта"):
            alert_message = auth_page.get_alert_text_and_accept()
            assert alert_message == "Login successful.", f"Очікували 'Login successful.', але отримали '{alert_message}'"

        with allure.step("Перевірка успішного входу (відображення імені в хедері)"):
            actual_username = auth_page.get_logged_in_username()
            assert actual_username == f"Welcome {username}"

    @allure.title("Неуспішна авторизація (Sign in) - Неіснуючий клієнт")
    def test_unsuccessful_signin(self, auth_page, user_factory):
        username, password = self._get_credentials("new", user_factory)

        with allure.step(f"Спроба авторизації неіснуючим юзером: '{username}'"):
            auth_page.open_log_in_modal()
            auth_page.fill_log_in_form(username, password)
            auth_page.click_log_in_button()

        with allure.step("Перевірка алерта про помилку"):
            assert auth_page.get_alert_text_and_accept() == "User does not exist."

    # ==================== VALIDATION ====================
    @allure.title("Валідація пустих полів: {action_type} - {test_id}")
    @pytest.mark.parametrize(
        "action_type, username, password, test_id",
        [
            ("signup", "", "", "Обидва поля пусті"),
            ("signup", "test", "", "Пустий пароль"),
            ("signup", "", "test", "Пустий логін"),
            ("login", "", "", "Обидва поля пусті"),
            ("login", "test", "", "Пустий пароль"),
            ("login", "", "test", "Пустий логін")
        ],
        ids=["signup_both", "signup_no_pass", "signup_no_user", "login_both", "login_no_pass", "login_no_user"]
    )
    def test_empty_fields_validation(self, auth_page, action_type, username, password, test_id):
        expected_alert = "Please fill out Username and Password."

        with allure.step(f"Відправка пустої форми '{action_type}' (user='{username}', pass='{password}')"):
            if action_type == "signup":
                auth_page.open_sign_up_modal()
                auth_page.fill_sign_up_form(username, password)
                auth_page.click_sign_up_button()
            else:
                auth_page.open_log_in_modal()
                auth_page.fill_log_in_form(username, password)
                auth_page.click_log_in_button()

        with allure.step("Перевірка алерта валідації"):
            assert auth_page.get_alert_text_and_accept() == expected_alert