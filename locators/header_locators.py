from selenium.webdriver.common.by import By


class HeaderLocators:
    CONSTRUCTOR_LINK = (By.XPATH, "//a[.//p[contains(text(),'Конструктор')]]")
    FEED_LINK = (By.XPATH, "//a[@href='/feed']")
    PERSONAL_ACCOUNT_LINK = (By.XPATH, "//a[.//p[contains(text(),'Личный')]]")
