import allure
from selenium.webdriver import ActionChains
from selenium.webdriver.ie.webdriver import WebDriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class BasePage():
    def __init__(self, driver:WebDriver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    @allure.step('Переходим по ссылке')
    def go_to(self, url):
        self.driver.get(url)

    @allure.step('Закрываем браузер')
    def quit(self):
        self.driver.quit()

    @allure.step('Находим элемент по локатору')
    def find_element(self, locator):
        return self.wait.until(EC.presence_of_element_located(locator))

    @allure.step("Находим нескольких элементов")
    def find_all_elements(self, locator):
        return self.wait.until(EC.presence_of_all_elements_located(locator))

    @allure.step('Кликаем по элементу')
    def click_on_element(self, locator):
        self.driver.find_element(*locator).click()

    @allure.step('Возвращаем текст внутри элемента')
    def find_element_text(self, locator):
        element = self.find_element(locator)
        return element.text

    @allure.step('Ввод текст в поле ввода')
    def enter_text(self, locator, text):
        self.driver.find_element(*locator).send_keys(text)

    @allure.step('Проверяем полное совпадение двух текстов между собой')
    def check_text_matches(self, locator, text):
        self.wait.until(EC.visibility_of_element_located(locator))
        assert self.driver.find_element(
            *locator).text == text, f'ОЖИДАЛСЯ: "{text}", ПОЛУЧЕН: "{self.driver.find_element(*locator).text}"'

    @allure.step('Проверяем что элемент отображается на странице')
    def check_element_displayed(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    @allure.step('Проверяем что элемент НЕ отображается на странице')
    def check_element_not_displayed(self, locator):
        return self.wait.until(EC.invisibility_of_element(locator))

    @allure.step('Проверяем что элемент кликабелен')
    def element_is_clickable(self, locator):
        self.wait.until(EC.element_to_be_clickable(locator))

    @allure.step('Получаем текущий URL страницы')
    def get_current_url(self):
        current_url = self.driver.current_url
        return current_url

    @allure.step('Cравниваем текущий URL с ожидаемым')
    def check_current_url(self, url):
        assert self.driver.current_url == url

    @allure.step('Перетащить элемент 1 в элемент 2')
    def drag_and_drop_on_element(self, locator_one, locator_two):
        draggable = self.driver.find_element(*locator_one)
        droppable = self.driver.find_element(*locator_two)
        action_chains = ActionChains(self.driver)
        action_chains.drag_and_drop(draggable, droppable).perform()
