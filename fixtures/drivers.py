import pytest
from seleniumwire import webdriver
from selenium.webdriver.chrome.options import Options


@pytest.fixture(scope="function")
def browser(request):
    """Створює спрощений ChromeDriver для UI тестів та CI/CD."""

    # Отримуємо значення прапорця --ui з нашого conftest.py
    show_ui = request.config.getoption("--ui")

    opts = Options()
    # --------------------------- Базові налаштування ---------------------------
    opts.add_argument("--window-size=1920,1080")
    opts.add_argument("--disable-notifications")
    opts.add_argument("--ignore-certificate-errors")
    opts.add_argument("--disable-infobars")

    # --------------------------- Режим відображення ---------------------------
    if show_ui:
        opts.add_argument("--start-maximized")
    else:
        # Налаштування для стабільної роботи в Headless режимі (особливо для GitHub Actions)
        opts.add_argument("--headless=new")
        opts.add_argument("--no-sandbox")  # Обов'язково для CI/Linux
        opts.add_argument("--disable-dev-shm-usage")  # Уникаємо проблем з пам'яттю в Docker/CI
        opts.add_argument("--disable-gpu")

    # --------------------------- Створення драйвера ---------------------------
    driver = webdriver.Chrome(options=opts)

    driver.implicitly_wait(5)

    if show_ui:
        driver.maximize_window()

    yield driver

    driver.quit()