import allure
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait

TIMEOUT = 10


class BasePage:
    def __init__(self, driver):
        self.driver = driver

    @property
    def current_url(self) -> str:
        return self.driver.current_url

    @allure.step("Открыть URL: {url}")
    def open_url(self, url: str):
        self.driver.get(url)

    @allure.step("Дождаться видимости элемента")
    def wait_until_visible(self, locator, timeout=TIMEOUT):
        return WebDriverWait(self.driver, timeout).until(
            EC.visibility_of_element_located(locator)
        )

    @allure.step("Дождаться кликабельности элемента")
    def wait_until_clickable(self, locator, timeout=TIMEOUT):
        return WebDriverWait(self.driver, timeout).until(
            EC.element_to_be_clickable(locator)
        )

    @allure.step("Кликнуть по элементу")
    def click(self, locator, timeout=TIMEOUT):
        self.wait_until_clickable(locator, timeout).click()

    @allure.step("Ввести текст в поле")
    def fill(self, locator, text: str, timeout=TIMEOUT):
        element = self.wait_until_visible(locator, timeout)
        element.clear()
        element.send_keys(text)

    @allure.step("Получить текст элемента")
    def get_text(self, locator, timeout=TIMEOUT) -> str:
        return self.wait_until_visible(locator, timeout).text

    def find_element(self, locator, timeout=TIMEOUT):
        return WebDriverWait(self.driver, timeout).until(
            EC.presence_of_element_located(locator)
        )

    def find_elements(self, locator, timeout=TIMEOUT):
        WebDriverWait(self.driver, timeout).until(
            EC.presence_of_element_located(locator)
        )
        return self.driver.find_elements(*locator)

    @allure.step("Дождаться исчезновения элемента")
    def wait_until_invisible(self, locator, timeout=TIMEOUT):
        return WebDriverWait(self.driver, timeout).until(
            EC.invisibility_of_element_located(locator)
        )

    @allure.step("Перетащить элемент")
    def drag_and_drop(self, source_locator, target_locator, timeout=TIMEOUT):
        source = self.wait_until_visible(source_locator, timeout)
        target = self.wait_until_visible(target_locator, timeout)
        if self.driver.name == "firefox":
            self._drag_and_drop_with_js(source, target)
            return
        ActionChains(self.driver).drag_and_drop(source, target).perform()

    def _drag_and_drop_with_js(self, source, target):
        self.driver.execute_script(
            """
            const dataTransfer = new DataTransfer();
            source.dispatchEvent(
                new DragEvent('dragstart', { bubbles: true, dataTransfer })
            );
            target.dispatchEvent(
                new DragEvent('dragenter', { bubbles: true, dataTransfer })
            );
            target.dispatchEvent(
                new DragEvent('dragover', { bubbles: true, dataTransfer })
            );
            target.dispatchEvent(
                new DragEvent('drop', { bubbles: true, dataTransfer })
            );
            source.dispatchEvent(
                new DragEvent('dragend', { bubbles: true, dataTransfer })
            );
            """,
            source,
            target,
        )

    @allure.step("Дождаться, что текст элемента изменится")
    def wait_text_not_equal(self, locator, text: str, timeout=TIMEOUT):
        WebDriverWait(self.driver, timeout).until(
            lambda driver: driver.find_element(*locator).text.strip() != text
        )

    @allure.step("Проверить наличие текста среди элементов")
    def is_text_in_elements(self, locator, text: str, timeout=TIMEOUT) -> bool:
        return WebDriverWait(self.driver, timeout).until(
            lambda driver: any(
                text in element.text for element in driver.find_elements(*locator)
            )
        )

    @allure.step("Закрыть модальное окно, если оно открыто")
    def close_modal_if_present(self, close_locator, overlay_locator, timeout=3):
        try:
            WebDriverWait(self.driver, timeout).until(
                EC.visibility_of_element_located(overlay_locator)
            )
            self.click_with_js(close_locator)
            self.wait_until_invisible(overlay_locator, timeout)
        except TimeoutException:
            pass

    @allure.step("Кликнуть по элементу через JavaScript")
    def click_with_js(self, locator, timeout=TIMEOUT):
        element = WebDriverWait(self.driver, timeout).until(
            EC.presence_of_element_located(locator)
        )
        self.driver.execute_script("arguments[0].click();", element)

    @allure.step("Получить значение атрибута элемента")
    def get_attribute(self, locator, attribute: str, timeout=TIMEOUT) -> str:
        element = self.find_element(locator, timeout)
        return element.get_attribute(attribute) or ""
