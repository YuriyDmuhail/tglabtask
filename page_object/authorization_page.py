import allure
from selenium.webdriver.support import expected_conditions as EC
from locators.authorization_locators import AuthorizationLocators
from page_object.base_page import BasePage

class AuthorizationPage(BasePage):

    # PATH = "/autorization" - наприклад такий шлях до авторизації
    PATH = ""


    # ---------------- Sign up ------------------
    @allure.step("Відкрити модальне вікно реєстрації")
    def open_sign_up_modal(self):
        self.safe_click(AuthorizationLocators.GET_SIGN_UP_BUTTON.value)

    @allure.step("Заповнити форму реєстрації: логін '{username}', пароль '{password}'")
    def fill_sign_up_form(self, username, password):
        # Використовуємо .value, щоб дістати кортеж (By.ID, "...") з Enum
        self.get_visible(AuthorizationLocators.SIGN_UP_USERNAME.value).send_keys(username)
        self.get_visible(AuthorizationLocators.SIGN_UP_PASSWORD.value).send_keys(password)

    @allure.step("Натиснути кнопку Sign up")
    def click_sign_up_button(self):
        self.safe_click(AuthorizationLocators.SIGN_UP_BUTTON.value)

    # ---------------- Log in ------------------
    @allure.step("Відкрити модальне вікно авторизації")
    def open_log_in_modal(self):
        self.safe_click(AuthorizationLocators.GET_LOG_IN_BUTTON.value)

    @allure.step("Заповнити форму авторизації: логін '{username}', пароль '{password}'")
    def fill_log_in_form(self, username, password):
        self.get_visible(AuthorizationLocators.LOG_IN_USERNAME.value).send_keys(username)
        self.get_visible(AuthorizationLocators.LOG_IN_PASSWORD.value).send_keys(password)

    @allure.step("Натиснути кнопку Log in")
    def click_log_in_button(self):
        self.safe_click(AuthorizationLocators.LOG_IN_BUTTON.value)

    # ---------------- Спільні дії ------------------
    @allure.step("Закрити модальне вікно")
    def close_modal(self):
        self.safe_click(AuthorizationLocators.CLOSE_BUTTON.value)

    @allure.step("Отримати текст з алерта та закрити його")
    def get_alert_text_and_accept(self) -> str:
        """Чекає на появу JS алерта, забирає з нього текст і натискає OK."""
        alert = self.wait.until(EC.alert_is_present())
        alert_text = alert.text
        alert.accept()
        return alert_text

    @allure.step("Отримати ім'я авторизованого користувача з хедера")
    def get_logged_in_username(self) -> str:
        return self.get_visible(AuthorizationLocators.LOGGED_IN_USER_NAME.value).text