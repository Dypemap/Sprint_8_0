from selenium.webdriver.common.by import By


class FeedPageLocators:
    FEED_ORDER_LINKS = (By.CSS_SELECTOR, "a[href*='/feed/']")
    ORDER_DETAILS_MODAL = (
        By.XPATH,
        "//motion.div[contains(@class,'Modal_orderBox')]"
        " | //div[contains(@class,'Modal_orderBox')]",
    )
    ORDER_DETAILS_HEADING = (By.XPATH, "//div[contains(@class,'Modal')]//h3")
    TOTAL_DONE_COUNTER = (
        By.XPATH,
        "//p[contains(text(),'Выполнено за все время')]/following-sibling::p",
    )
    TODAY_DONE_COUNTER = (
        By.XPATH,
        "//p[contains(text(),'Выполнено за сегодня')]/following-sibling::p",
    )
    IN_PROGRESS_ORDERS = (
        By.XPATH,
        "//p[text()='В работе:']/following-sibling::ul[1]//li",
    )
