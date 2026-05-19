from selenium.webdriver.common.by import By


class MainPageLocators:
    ASSEMBLE_BURGER_HEADING = (By.XPATH, "//h1[contains(text(),'Соберите бургер')]")
    INGREDIENT_R2_D3 = (By.XPATH, "//img[@alt='Флюоресцентная булка R2-D3']")
    INGREDIENT_POPUP_IMAGE = (
        By.XPATH,
        "//img[@src='https://code.s3.yandex.net/react/code/bun-01.png']",
    )
    INGREDIENT_POPUP_TITLE = (By.XPATH, "//h2[text()='Детали ингредиента']")
    CLOSE_POPUP_BUTTON = (By.XPATH, "//button[contains(@class,'Modal_modal__close')]")
    BUN_DROP_ZONE = (By.XPATH, "//span[contains(text(),'Перетяните булочку')]")
    INGREDIENT_COUNTER = (
        By.XPATH,
        "//img[@alt='Флюоресцентная булка R2-D3']/ancestor::a"
        "//p[contains(@class,'counter_counter__num')]",
    )
    PLACE_ORDER_BUTTON = (By.XPATH, "//button[contains(.,'Оформить заказ')]")
    LOGIN_BUTTON = (By.XPATH, "//button[contains(.,'Войти в аккаунт')]")
    ORDER_NUMBER = (By.XPATH, "//h2[contains(@class,'text_type_digits-large')]")
    ORDER_MODAL_OVERLAY = (By.XPATH, "//motion.div[contains(@class,'Modal_modal_overlay')]")
