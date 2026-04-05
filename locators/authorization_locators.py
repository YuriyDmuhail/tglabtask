from enum import Enum
from selenium.webdriver.common.by import By



class AuthorizationLocators(Enum):
    """
    сторінки: авторизація та реєстрація
    """
    CLOSE_BUTTON = (By.CSS_SELECTOR, "button[data-dismiss='modal']")
    #---------------- Sign up------------------
    GET_SIGN_UP_BUTTON = (By.ID, "signin2")
    SIGN_UP_USERNAME = (By.ID, "sign-username")
    SIGN_UP_PASSWORD = (By.ID, "sign-password")
    SIGN_UP_BUTTON = (By.XPATH, "//button[@onclick='register()']")


    #---------------- Log in------------------
    GET_LOG_IN_BUTTON = (By.ID, "login2")
    LOG_IN_USERNAME = (By.ID, "loginusername")
    LOG_IN_PASSWORD = (By.ID, "loginpassword")
    LOG_IN_BUTTON = (By.XPATH, "//button[@onclick='logIn()']")

    LOGGED_IN_USER_NAME = (By.ID, "nameofuser")





