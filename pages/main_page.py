import allure

from config import CONSTRUCTOR_URL
from locators.main_page_locators import MainPageLocators
from pages.base_page import BasePage


class MainPage(BasePage):
    @allure.step("Открыть главную страницу")
    def open(self):
        self.open_url(CONSTRUCTOR_URL)

    @allure.step("Проверить отображение заголовка конструктора")
    def is_constructor_visible(self) -> bool:
        return self.wait_until_visible(
            MainPageLocators.ASSEMBLE_BURGER_HEADING
        ).is_displayed()

    @allure.step("Кликнуть по ингредиенту")
    def click_ingredient(self):
        self.click(MainPageLocators.INGREDIENT_R2_D3)

    @allure.step("Дождаться попапа с деталями ингредиента")
    def wait_ingredient_popup(self):
        self.wait_until_visible(MainPageLocators.INGREDIENT_POPUP_TITLE)
        return self.wait_until_visible(MainPageLocators.INGREDIENT_POPUP_IMAGE)

    @allure.step("Закрыть попап ингредиента")
    def close_ingredient_popup(self):
        self.click(MainPageLocators.CLOSE_POPUP_BUTTON)

    @allure.step("Проверить, что попап ингредиента закрыт")
    def is_ingredient_popup_closed(self) -> bool:
        return self.wait_until_invisible(MainPageLocators.INGREDIENT_POPUP_TITLE)

    @allure.step("Добавить булку в заказ")
    def add_bun_to_order(self):
        self.drag_and_drop(
            MainPageLocators.INGREDIENT_R2_D3,
            MainPageLocators.BUN_DROP_ZONE,
        )

    @allure.step("Получить значение счётчика ингредиента")
    def get_ingredient_counter(self) -> str:
        return self.get_text(MainPageLocators.INGREDIENT_COUNTER)

    @allure.step("Оформить заказ")
    def place_order(self):
        self.click(MainPageLocators.PLACE_ORDER_BUTTON)

    @allure.step("Получить номер оформленного заказа")
    def get_order_number(self) -> str:
        number = self.get_text(MainPageLocators.ORDER_NUMBER)
        if number == "9999":
            self.wait_text_not_equal(MainPageLocators.ORDER_NUMBER, "9999")
            number = self.get_text(MainPageLocators.ORDER_NUMBER)
        return number

    @allure.step("Создать заказ и получить его номер")
    def create_order_and_get_number(self) -> str:
        self.add_bun_to_order()
        self.place_order()
        return self.get_order_number()

    @allure.step("Закрыть модальное окно заказа")
    def close_order_modal(self):
        self.click_with_js(MainPageLocators.CLOSE_POPUP_BUTTON)
        self.wait_until_invisible(MainPageLocators.ORDER_MODAL_OVERLAY)

    @allure.step("Закрыть модальное окно заказа, если оно открыто")
    def close_order_modal_if_present(self):
        self.close_modal_if_present(
            MainPageLocators.CLOSE_POPUP_BUTTON,
            MainPageLocators.ORDER_MODAL_OVERLAY,
        )

    @allure.step("Проверить, что кнопка оформления заказа доступна")
    def is_place_order_button_visible(self) -> bool:
        return self.wait_until_visible(
            MainPageLocators.PLACE_ORDER_BUTTON
        ).is_displayed()
