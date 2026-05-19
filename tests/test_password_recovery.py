import allure

from config import FORGOT_PASSWORD_URL, RESET_PASSWORD_URL
from pages.forgot_password_page import ForgotPasswordPage
from pages.login_page import LoginPage


@allure.feature("Восстановление пароля")
class TestPasswordRecovery:
    @allure.title("Переход на страницу восстановления пароля")
    def test_go_to_forgot_password_page(self, driver):
        login_page = LoginPage(driver)
        login_page.open()
        login_page.go_to_forgot_password()

        assert FORGOT_PASSWORD_URL in driver.current_url

    @allure.title("Ввод email и переход к смене пароля")
    def test_submit_email_for_password_recovery(self, driver):
        forgot_password_page = ForgotPasswordPage(driver)
        forgot_password_page.open()
        forgot_password_page.submit_email("recovery@test.com")

        assert forgot_password_page.is_reset_password_page_opened()
        assert RESET_PASSWORD_URL in driver.current_url

    @allure.title("Кнопка показать/скрыть пароль подсвечивает поле")
    def test_password_visibility_toggle_highlights_field(self, driver):
        forgot_password_page = ForgotPasswordPage(driver)
        forgot_password_page.open()
        forgot_password_page.submit_email("recovery@test.com")
        forgot_password_page.toggle_password_visibility()

        field_class = forgot_password_page.get_password_field_class()

        assert "input_status_active" in field_class
