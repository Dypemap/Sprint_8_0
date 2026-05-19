import allure

from config import CONSTRUCTOR_URL, FEED_URL
from pages.header_page import HeaderPage
from pages.main_page import MainPage


@allure.feature("Основной функционал")
class TestMainFunctionality:
    @allure.title("Переход в конструктор")
    def test_go_to_constructor(self, driver):
        header_page = HeaderPage(driver)
        main_page = MainPage(driver)

        header_page.go_to_feed()
        header_page.go_to_constructor()

        assert main_page.is_constructor_visible()
        assert driver.current_url.rstrip("/") == CONSTRUCTOR_URL.rstrip("/")

    @allure.title("Переход в ленту заказов")
    def test_go_to_feed(self, driver):
        header_page = HeaderPage(driver)

        header_page.go_to_feed()

        assert driver.current_url == FEED_URL

    @allure.title("Клик по ингредиенту открывает попап с деталями")
    def test_ingredient_popup_opens(self, driver):
        main_page = MainPage(driver)
        main_page.open()
        main_page.click_ingredient()

        assert main_page.wait_ingredient_popup().is_displayed()

    @allure.title("Попап ингредиента закрывается по крестику")
    def test_ingredient_popup_closes(self, driver):
        main_page = MainPage(driver)
        main_page.open()
        main_page.click_ingredient()
        main_page.close_ingredient_popup()

        assert main_page.is_ingredient_popup_closed()

    @allure.title("Счётчик ингредиента увеличивается при добавлении в заказ")
    def test_ingredient_counter_increases(self, driver):
        main_page = MainPage(driver)
        main_page.open()
        main_page.add_bun_to_order()

        assert main_page.get_ingredient_counter() == "2"

    @allure.title("Залогиненный пользователь может оформить заказ")
    def test_logged_in_user_can_place_order(self, logged_in_driver):
        main_page = MainPage(logged_in_driver)
        main_page.open()

        assert main_page.is_place_order_button_visible()
        order_number = main_page.create_order_and_get_number()

        assert order_number.isdigit()
