from selenium.webdriver.common.by import By

class MainPageLocators():
    LOGO_BURGER = (By.XPATH, ".//div[@class='AppHeader_header__logo__2D0X2']")
    CONSTRUCTOR_BUTTON = (By.XPATH, "//p[text()='Конструктор']")
    PROFILE_BUTTON = By.XPATH, ".//p[text()='Личный Кабинет']"
    MAIN_PAGE_TITLE = By.XPATH, "//h1[text()='Соберите бургер']"
    ORDER_LIST_TITLE = By.XPATH, "//h1[text()='Лента заказов']"
    TAPE_ORDERS = By.XPATH, '//p[text()="Лента Заказов"]'
    FIRST_INGREDIENT = (By.XPATH, ".//a[@class='BurgerIngredient_ingredient__1TVf6 ml-4 mr-4 mb-8']")
    INGREDIENT_DETAILS_POPUP = (By.XPATH, '//h2[text()="Детали ингредиента"]')
    CLOSE_BUTTON = By.XPATH, '//button[contains(@class,"close")]'
    INGREDIENT_COUNTER = (By.XPATH, '//ul[1]/a[1]//p[contains(@class, "num")]')
    ORDER = (By.XPATH, "//span[@class='constructor-element__text' and text()='Перетяните булочку сюда (низ)']")
    CREATE_ORDER_BUTTON = By.XPATH, '//button[text()="Оформить заказ"]'
    ORDER_IDENTIFICATE = (By.XPATH, '//p[text()="идентификатор заказа"]')
    ORDER_ID = (By.XPATH, ".//h2[@class='Modal_modal__title_shadow__3ikwq Modal_modal__title__2L34m text text_type_digits-large mb-8']")
    LOADING_CHECK_BOX = (By.XPATH, ".//img[@alt='tick animation']")
    ORDER_STATUS_TEXT = By.XPATH, "//p[text()='Ваш заказ начали готовить']"
    CLOSE_MODAL_ORDER = (By.XPATH, "//button[contains(@class, 'Modal_modal__close')][1]")

