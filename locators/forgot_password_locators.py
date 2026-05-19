from selenium.webdriver.common.by import By


class ForgotPasswordLocators:
    EMAIL_INPUT = (By.CSS_SELECTOR, "input[name='name']")
    RESTORE_BUTTON = (By.XPATH, "//button[contains(.,'Восстановить')]")
    PASSWORD_INPUT = (By.CSS_SELECTOR, "div.input_type_password input")
    PASSWORD_VISIBILITY_ICON = (
        By.XPATH,
        "//input[@name='Введите новый пароль']"
        "/following-sibling::*[contains(@class,'input__icon-action')]",
    )
    PASSWORD_FIELD_CONTAINER = (
        By.XPATH,
        "//input[@name='Введите новый пароль']/parent::div",
    )
