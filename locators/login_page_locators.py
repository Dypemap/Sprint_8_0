from selenium.webdriver.common.by import By


class LoginPageLocators:
    EMAIL_INPUT = (By.CSS_SELECTOR, "input[name='name']")
    PASSWORD_INPUT = (By.NAME, "Пароль")
    LOGIN_BUTTON = (By.XPATH, "//button[contains(.,'Войти')]")
    FORGOT_PASSWORD_LINK = (By.LINK_TEXT, "Восстановить пароль")
