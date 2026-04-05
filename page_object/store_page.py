import allure
from selenium.webdriver.support import expected_conditions as EC
from locators.store_locators import CategoryLocators, ProductLocators
from page_object.base_page import BasePage


class StorePage(BasePage):
    PATH = ""

    @allure.step("Обрати категорію '{category_name}'")
    def select_category(self, category_name: str):
        if category_name.lower() == "phones":
            self.safe_click(CategoryLocators.PHONES.value)
        elif category_name.lower() == "laptops":
            self.safe_click(CategoryLocators.LAPTOPS.value)
        elif category_name.lower() == "monitors":
            self.safe_click(CategoryLocators.MONITORS.value)
        else:
            raise ValueError(f"Невідома категорія: {category_name}")

    @allure.step("Отримуємо список назв товарів, що відображаються на сторінці")
    def get_displayed_product_titles(self) -> list:
        # Чекаємо, поки картки з'являться на сторінці
        self.wait.until(EC.presence_of_element_located(ProductLocators.PRODUCT_TITLES.value))

        elements = self.driver.find_elements(*ProductLocators.PRODUCT_TITLES.value)
        return [el.text.strip() for el in elements]