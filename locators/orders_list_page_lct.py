from selenium.webdriver.common.by import By

class OrderListPageLocators():
    ORDERS_LIST_TITLE = (By.XPATH, '//h1[text()="Лента заказов"]')
    ORDER_STRUCTURE = By.XPATH, '//p[text()="Cостав"]'
    ORDER = By.XPATH, '//*[contains(@class, "OrderHistory_link")]'
    HISTORY_ORDERS = (By.XPATH, "//div[contains(@class, 'OrderHistory_textBox__3lgbs')]/p[contains(@class, ""'text_type_digits-default')]")
    FEED_ORDERS = (By.XPATH, ".//div[@class='OrderHistory_textBox__3lgbs mb-6']//p[@class='text ""text_type_digits-default']")
    NUMBER_IN_PROGRESS = (By.XPATH, ".//ul[@class='OrderFeed_orderListReady__1YFem ""OrderFeed_orderList__cBvyi']/li[@class='text text_type_digits-default mb-2']")
    TOTAL_ORDER_COUNT = (By.XPATH, "//p[text()='Выполнено за все время:']/following-sibling::p")
    DAILY_ORDER_COUNT = (By.XPATH, "//p[text()='Выполнено за сегодня:']/following-sibling::p")