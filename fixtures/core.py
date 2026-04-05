import pytest
from page_object.authorization_page import AuthorizationPage
from page_object.store_page import StorePage
from faker import Faker
import time
from utils.config_loader import TestConfig
from utils.sniff import NetSniffer
from utils.api_verifier import ApiVerifier
from api.client import ApiClient
from api.booker.authorization_booker import BookerAuth
from api.booker.booking import BookerBooking

@pytest.fixture(scope="session")
def api_url(request):
    """Визначає базовий URL для API на основі параметра --env"""
    env = request.config.getoption("--env")
    url = TestConfig.API_URLS.get(env)
    if not url:
        raise ValueError(f"Не знайдено API URL для середовища: {env}")
    return url

@pytest.fixture(scope="session")
def base_url(request):
    """
    Зчитує параметр --env з командного рядка
    і бере відповідний URL з конфігурації.
    """
    env = request.config.getoption("--env")
    # Беремо URL з нашого конфігу
    url = TestConfig.ENV_URLS.get(env)

    if not url:
        raise ValueError(f"Конфігурацію URL для середовища '{env}' не знайдено!")

    return url

@pytest.fixture(scope="function")
def auth_page(browser, base_url):
    """
    Ініціалізує AuthorizationPage, передаючи їй драйвер та базовий URL,
    після чого автоматично відкриває її шлях.
    """
    # 1. Створюємо об'єкт сторінки (передаємо і browser, base_url)
    page = AuthorizationPage(browser, base_url)

    # 2. Викликаємо метод навігації з BasePage
    page.open()

    # 3. Повертаємо готову до роботи сторінку
    return page

@pytest.fixture(scope="function")
def store_page(browser, base_url):
    """Відкриває головну сторінку магазину."""
    page = StorePage(browser, base_url)
    page.open()
    return page

fake = Faker()

@pytest.fixture
def user_factory():
    """Фабрика для створення унікальних даних користувача."""
    def _make_user(prefix="test_"):
        # Додаємо таймштамп для 100% унікальності
        timestamp = int(time.time())
        username = f"{prefix}{fake.user_name()}_{timestamp}"
        return {
            "username": username,
            "password": fake.password(length=12),
            "email": fake.email()
        }
    return _make_user


@pytest.fixture(scope="function")
def sniff(browser, api_url):
    """
    Ініціалізує NetSniffer для перехоплення мережевого трафіку.
    Важливо: фікстура browser МАЄ використовувати драйвер з selenium-wire!
    """
    return NetSniffer(browser, api_url)

@pytest.fixture(scope="function")
def api_check(sniff):
    """
    Ініціалізує ApiVerifier для зручного отримання JSON з перехоплених запитів.
    """
    return ApiVerifier(sniff)



@pytest.fixture(scope="session")
def api_client(api_url):
    """
    Ініціалізує чистий API-клієнт (без браузера)
    з базовим URL для поточного середовища (--env).
    """
    return ApiClient(base_url=api_url)


@pytest.fixture
def booker_auth():
    return BookerAuth()

@pytest.fixture
def booker_api():
    return BookerBooking()