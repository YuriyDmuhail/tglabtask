from enum import Enum
from selenium.webdriver.common.by import By


class CategoryLocators(Enum):
    """
    Бокове меню категорій на головній сторінці
    """
    CATEGORIES_TITLE = (By.ID, "cat")

    PHONES = (By.XPATH, "//a[@onclick=\"byCat('phone')\"]")
    LAPTOPS = (By.XPATH, "//a[@onclick=\"byCat('notebook')\"]")
    MONITORS = (By.XPATH, "//a[@onclick=\"byCat('monitor')\"]")

class ProductLocators(Enum):
    """
    Картки товарів на сторінці
    """
    PRODUCT_TITLES = (By.CLASS_NAME, "hrefch")