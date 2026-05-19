import allure

from config import LOGIN_URL
from locators.login_page_locators import LoginPageLocators
from pages.base_page import BasePage


class LoginPage(BasePage):
    @allure.step("Открыть страницу входа")
    def open(self):
        self.open_url(LOGIN_URL)

    @allure.step("Авторизоваться")
    def login(self, email: str, password: str):
        self.fill(LoginPageLocators.EMAIL_INPUT, email)
        self.fill(LoginPageLocators.PASSWORD_INPUT, password)
        try:
            self.click(LoginPageLocators.LOGIN_BUTTON)
        except Exception:
            self.click_with_js(LoginPageLocators.LOGIN_BUTTON)

    @allure.step("Перейти на страницу восстановления пароля")
    def go_to_forgot_password(self):
        self.click(LoginPageLocators.FORGOT_PASSWORD_LINK)
