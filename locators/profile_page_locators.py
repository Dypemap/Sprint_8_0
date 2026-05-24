from selenium.webdriver.common.by import By


class ProfilePageLocators:
    ORDER_HISTORY_LINK = (By.XPATH, "//a[contains(text(),'История заказов')]")
    LOGOUT_BUTTON = (By.XPATH, "//button[contains(.,'Выход')]")
    PROFILE_HEADING = (
        By.XPATH,
        "//p[contains(text(),'В этом разделе вы можете изменить')]",
    )
