import allure

from config import FEED_URL
from locators.feed_page_locators import FeedPageLocators
from pages.base_page import BasePage


class FeedPage(BasePage):
    @allure.step("Открыть ленту заказов")
    def open(self):
        self.open_url(FEED_URL)

    @allure.step("Кликнуть по заказу в ленте")
    def click_first_order(self):
        orders = self.find_elements(FeedPageLocators.FEED_ORDER_LINKS)
        orders[0].click()

    @allure.step("Дождаться попапа с деталями заказа")
    def wait_order_details_popup(self):
        return self.wait_until_visible(FeedPageLocators.ORDER_DETAILS_MODAL)

    @allure.step("Получить счётчик «Выполнено за всё время»")
    def get_total_done_count(self) -> int:
        return int(self.get_text(FeedPageLocators.TOTAL_DONE_COUNTER))

    @allure.step("Получить счётчик «Выполнено за сегодня»")
    def get_today_done_count(self) -> int:
        return int(self.get_text(FeedPageLocators.TODAY_DONE_COUNTER))

    @allure.step("Проверить, что заказ отображается в разделе «В работе»")
    def is_order_in_progress(self, order_number: str) -> bool:
        return self.is_text_in_elements(
            FeedPageLocators.IN_PROGRESS_ORDERS,
            order_number,
        )

    @allure.step("Проверить, что заказ отображается в ленте")
    def is_order_on_feed(self, order_number: str, timeout=30) -> bool:
        from selenium.webdriver.support.ui import WebDriverWait

        formatted_number = order_number.zfill(5)
        return WebDriverWait(self.driver, timeout).until(
            lambda driver: order_number in driver.page_source
            or formatted_number in driver.page_source
        )
