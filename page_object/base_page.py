import time
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium.common.exceptions import (
    ElementClickInterceptedException,
    StaleElementReferenceException,
    NoSuchElementException,
    TimeoutException,
)


class BasePage:
    # Дефолтний шлях для сторінок (перевизначається у класах-наслідниках)
    PATH = ""

    # Додаємо base_url зі значенням за замовчуванням
    def __init__(self, driver, base_url: str = "", timeout: int = 15):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)
        self.base_url = base_url

    @property
    def url(self) -> str:
        """Формує правильний URL, уникаючи подвійних слешів."""
        return f"{self.base_url.rstrip('/')}/{self.PATH.lstrip('/')}"

    def open(self):
        """Відкриває сторінку за її URL та чекає на завантаження."""
        self.driver.get(self.url)
        self.wait_page_ready()


    def wait_page_ready(self):
        """Базове очікування завантаження DOM-дерева."""
        self.wait.until(lambda d: d.execute_script("return document.readyState") == "complete")

    def get_clickable(self, locator, offset: int = -100):
        """Скрол до елемента + повертає клікабельний WebElement."""
        el = self.wait.until(EC.visibility_of_element_located(locator))
        self.driver.execute_script(
            "arguments[0].scrollIntoView({block:'center'});", el
        )
        if offset:
            self.driver.execute_script(f"window.scrollBy(0,{offset});")
        return self.wait.until(EC.element_to_be_clickable(locator))

    def safe_click(self, locator):
        """Клікає на елемент, якщо перекрито - використовує JS клік."""
        el = self.get_clickable(locator)
        try:
            el.click()
        except ElementClickInterceptedException:
            self.driver.execute_script("arguments[0].click();", el)

    def get_visible(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    def get_present(self, locator):
        """Елемент є в DOM (може бути невидимий). Ідеально для <input type='file'>."""
        if isinstance(locator, str):
            locator = (By.XPATH, locator)
        return self.wait.until(EC.presence_of_element_located(locator))

    def switch_to_frame(self, locator):
        frame = self.get_visible(locator)
        self.driver.switch_to.frame(frame)

    def switch_default(self):
        self.driver.switch_to.default_content()

    def wait_until(
            self,
            condition,
            timeout: int = 10,
            poll_frequency: float = 0.2
    ):
        """
        Кастомне очікування для специфічних умов.
        condition: callable, який приймає driver і повертає True/об'єкт.
        """
        ignored = (StaleElementReferenceException, NoSuchElementException)

        try:
            return WebDriverWait(
                self.driver,
                timeout=timeout,
                poll_frequency=poll_frequency,
                ignored_exceptions=ignored,
            ).until(lambda d: condition(d))
        except TimeoutException as e:
            raise TimeoutError(f"wait_until timeout={timeout}s") from e