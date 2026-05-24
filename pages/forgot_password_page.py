import allure

from config import FORGOT_PASSWORD_URL, RESET_PASSWORD_URL
from locators.forgot_password_locators import ForgotPasswordLocators
from pages.base_page import BasePage


class ForgotPasswordPage(BasePage):
    @allure.step("Открыть страницу восстановления пароля")
    def open(self):
        self.open_url(FORGOT_PASSWORD_URL)

    @allure.step("Ввести email и отправить форму восстановления")
    def submit_email(self, email: str):
        self.fill(ForgotPasswordLocators.EMAIL_INPUT, email)
        self.click(ForgotPasswordLocators.RESTORE_BUTTON)
        self.wait_until_visible(ForgotPasswordLocators.PASSWORD_INPUT)

    @allure.step("Проверить переход на страницу смены пароля")
    def is_reset_password_page_opened(self) -> bool:
        return RESET_PASSWORD_URL in self.current_url

    @allure.step("Кликнуть по иконке показать/скрыть пароль")
    def toggle_password_visibility(self):
        self.click(ForgotPasswordLocators.PASSWORD_VISIBILITY_ICON)

    @allure.step("Получить класс контейнера поля пароля")
    def get_password_field_class(self) -> str:
        return self.get_attribute(
            ForgotPasswordLocators.PASSWORD_FIELD_CONTAINER,
            "class",
        )
