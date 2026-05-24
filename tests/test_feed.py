import allure

from api.stellar_api import StellarApi
from pages.feed_page import FeedPage
from pages.header_page import HeaderPage
from pages.main_page import MainPage


@allure.feature("Лента заказов")
class TestFeed:
    @allure.title("Клик по заказу открывает попап с деталями")
    def test_order_popup_opens_on_click(self, driver):
        feed_page = FeedPage(driver)
        feed_page.open()
        feed_page.click_first_order()

        assert "/feed/" in feed_page.current_url
        assert feed_page.wait_order_details_popup().is_displayed()

    @allure.title("Заказы пользователя отображаются в ленте")
    def test_user_orders_visible_on_feed(self, logged_in_driver, registered_user):
        api = StellarApi()
        order = api.create_order(registered_user["access_token"])
        order_number = str(order["number"])

        feed_page = FeedPage(logged_in_driver)
        feed_page.open()

        assert feed_page.is_order_on_feed(order_number)

    @allure.title("Счётчик «Выполнено за всё время» увеличивается при создании заказа")
    def test_total_done_counter_increases(self, logged_in_driver):
        main_page = MainPage(logged_in_driver)
        feed_page = FeedPage(logged_in_driver)
        header_page = HeaderPage(logged_in_driver)

        header_page.go_to_feed()
        total_before = feed_page.get_total_done_count()

        header_page.go_to_constructor()
        main_page.create_order_and_get_number()
        main_page.close_order_modal()

        header_page.go_to_feed()
        total_after = feed_page.get_total_done_count()

        assert total_after > total_before

    @allure.title("Счётчик «Выполнено за сегодня» увеличивается при создании заказа")
    def test_today_done_counter_increases(self, logged_in_driver):
        main_page = MainPage(logged_in_driver)
        feed_page = FeedPage(logged_in_driver)
        header_page = HeaderPage(logged_in_driver)

        header_page.go_to_feed()
        today_before = feed_page.get_today_done_count()

        header_page.go_to_constructor()
        main_page.create_order_and_get_number()
        main_page.close_order_modal()

        header_page.go_to_feed()
        today_after = feed_page.get_today_done_count()

        assert today_after > today_before

    @allure.title("Номер заказа появляется в разделе «В работе»")
    def test_order_appears_in_progress_section(self, logged_in_driver):
        main_page = MainPage(logged_in_driver)
        feed_page = FeedPage(logged_in_driver)
        header_page = HeaderPage(logged_in_driver)

        main_page.open()
        order_number = main_page.create_order_and_get_number()
        main_page.close_order_modal()

        header_page.go_to_feed()

        assert feed_page.is_order_in_progress(order_number)
