import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.firefox.options import Options as FirefoxOptions
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
from webdriver_manager.chrome import ChromeDriverManager

from api.stellar_api import StellarApi
from config import CONSTRUCTOR_URL
from locators.main_page_locators import MainPageLocators
from pages.login_page import LoginPage
from pages.main_page import MainPage


def pytest_addoption(parser):
    parser.addoption(
        "--headless",
        action="store_true",
        default=False,
        help="Запуск браузера в headless-режиме",
    )


def _create_driver(browser: str, headless: bool):
    if browser == "chrome":
        options = ChromeOptions()
        if headless:
            options.add_argument("--headless=new")
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")
        return webdriver.Chrome(
            service=ChromeService(ChromeDriverManager().install()),
            options=options,
        )

    if browser == "firefox":
        options = FirefoxOptions()
        if headless:
            options.add_argument("-headless")
        return webdriver.Firefox(options=options)

    raise ValueError(f"Браузер '{browser}' не поддерживается")


@pytest.fixture(params=["chrome", "firefox"])
def driver(request):
    browser = request.param
    headless = request.config.getoption("--headless")
    browser_instance = _create_driver(browser, headless)
    browser_instance.set_window_size(1920, 1080)
    browser_instance.get(CONSTRUCTOR_URL)

    yield browser_instance

    browser_instance.quit()


@pytest.fixture
def registered_user():
    api = StellarApi()
    user = api.register_user()
    yield user
    try:
        api.delete_user(user["access_token"])
    except Exception:
        pass


@pytest.fixture
def logged_in_driver(driver, registered_user):
    login_page = LoginPage(driver)
    main_page = MainPage(driver)
    main_page.close_order_modal_if_present()
    login_page.open()
    main_page.close_order_modal_if_present()
    login_page.login(registered_user["email"], registered_user["password"])
    WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located(MainPageLocators.PLACE_ORDER_BUTTON)
    )
    main_page.close_order_modal_if_present()
    yield driver
