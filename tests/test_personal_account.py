import allure

from config import LOGIN_URL, ORDER_HISTORY_URL
from pages.header_page import HeaderPage
from pages.profile_page import ProfilePage


@allure.feature("Личный кабинет")
class TestPersonalAccount:
    @allure.title("Переход в личный кабинет")
    def test_go_to_personal_account(self, logged_in_driver):
        header_page = HeaderPage(logged_in_driver)
        profile_page = ProfilePage(logged_in_driver)

        header_page.go_to_personal_account()

        assert profile_page.is_profile_opened()

    @allure.title("Переход в раздел «История заказов»")
    def test_go_to_order_history(self, logged_in_driver):
        header_page = HeaderPage(logged_in_driver)
        profile_page = ProfilePage(logged_in_driver)

        header_page.go_to_personal_account()
        profile_page.go_to_order_history()

        assert ORDER_HISTORY_URL in logged_in_driver.current_url

    @allure.title("Выход из аккаунта")
    def test_logout(self, logged_in_driver):
        header_page = HeaderPage(logged_in_driver)
        profile_page = ProfilePage(logged_in_driver)

        header_page.go_to_personal_account()
        profile_page.logout()

        assert profile_page.is_logged_out()
        assert LOGIN_URL in logged_in_driver.current_url
