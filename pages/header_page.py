import allure

from locators.header_locators import HeaderLocators
from pages.base_page import BasePage


class HeaderPage(BasePage):
    @allure.step("Перейти в Конструктор")
    def go_to_constructor(self):
        self.click(HeaderLocators.CONSTRUCTOR_LINK)

    @allure.step("Перейти в Ленту заказов")
    def go_to_feed(self):
        self.click(HeaderLocators.FEED_LINK)

    @allure.step("Перейти в Личный кабинет")
    def go_to_personal_account(self):
        self.click(HeaderLocators.PERSONAL_ACCOUNT_LINK)
