import allure
from selenium.webdriver.support.ui import WebDriverWait

from config import LOGIN_URL, PROFILE_URL
from locators.profile_page_locators import ProfilePageLocators
from pages.base_page import BasePage


class ProfilePage(BasePage):
    @allure.step("Проверить открытие профиля")
    def is_profile_opened(self) -> bool:
        WebDriverWait(self.driver, 10).until(
            lambda driver: PROFILE_URL in driver.current_url
        )
        return self.wait_until_visible(
            ProfilePageLocators.PROFILE_HEADING
        ).is_displayed()

    @allure.step("Перейти в раздел «История заказов»")
    def go_to_order_history(self):
        self.click(ProfilePageLocators.ORDER_HISTORY_LINK)

    @allure.step("Проверить отображение заказа в истории")
    def is_order_in_history(self, order_number: str) -> bool:
        formatted_number = order_number.zfill(5)
        return (
            order_number in self.driver.page_source
            or formatted_number in self.driver.page_source
        )

    @allure.step("Выйти из аккаунта")
    def logout(self):
        self.wait_until_clickable(ProfilePageLocators.LOGOUT_BUTTON)
        self.click(ProfilePageLocators.LOGOUT_BUTTON)
        WebDriverWait(self.driver, 10).until(
            lambda driver: LOGIN_URL in driver.current_url
        )

    @allure.step("Проверить выход из аккаунта")
    def is_logged_out(self) -> bool:
        return LOGIN_URL in self.current_url
