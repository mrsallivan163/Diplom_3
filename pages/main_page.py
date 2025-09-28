import allure
import time
from locators.main_page_lct import MainPageLocators
from locators.orders_list_page_lct import OrderListPageLocators
from config import Url
from pages.base_page import BasePage


class MainPage(BasePage):

    @allure.step('Клик на кнопку "Личный кабинет"')
    def click_profile_button(self):
        self.element_is_clickable(MainPageLocators.PROFILE_BUTTON)
        self.click_on_element(MainPageLocators.PROFILE_BUTTON)

    @allure.step('Клик на кнопку "Лента заказов"')
    def click_orders_tape_list_button(self):
        self.click_on_element(MainPageLocators.TAPE_ORDERS)
        self.check_element_displayed(OrderListPageLocators.ORDERS_LIST_TITLE)

    @allure.step('Проверка url после клика по кноке "Лента заказа"')
    def check_go_to_main_after_click_tape_orders_button(self):
        self.check_current_url(Url.FEED)

    @allure.step('Клик на кнопку "Конструктор"')
    def click_constructor_button(self):
        self.click_on_element(MainPageLocators.CONSTRUCTOR_BUTTON)
        self.check_element_displayed(MainPageLocators.MAIN_PAGE_TITLE)

    @allure.step('Проверка url после клика по кноке "Конструктор"')
    def check_go_to_main_after_click_constructor_button(self):
        self.check_current_url(Url.MAIN)

    @allure.step('Клик на первый ингредиент в списке')
    def click_on_first_ingredient(self):
        self.check_element_displayed(MainPageLocators.FIRST_INGREDIENT)
        self.click_on_element(MainPageLocators.FIRST_INGREDIENT)

    @allure.step('Открытие попапа с игредиентами')
    def check_open_popup(self):
        self.check_element_displayed(MainPageLocators.INGREDIENT_DETAILS_POPUP)
        assert self.find_element_text(MainPageLocators.INGREDIENT_DETAILS_POPUP) == 'Детали ингредиента'

    @allure.step('Закрытие попапа с игредиентами')
    def check_close_popup_ingredient(self):
        self.click_on_element(MainPageLocators.CLOSE_BUTTON)
        self.check_element_not_displayed(MainPageLocators.INGREDIENT_DETAILS_POPUP)

    @allure.step("Закрыть попап создания заказа")
    def click_close_popup_order(self):
        self.element_is_clickable(MainPageLocators.CLOSE_MODAL_ORDER)
        self.click_on_element(MainPageLocators.CLOSE_MODAL_ORDER)

    @allure.step('Добавить ингредиент в заказ')
    def add_ingredient_in_order(self):
        self.element_is_clickable(MainPageLocators.FIRST_INGREDIENT)
        self.drag_and_drop_on_element(MainPageLocators.FIRST_INGREDIENT, MainPageLocators.ORDER)

    @allure.step('Значение каунтера')
    def get_counter_value(self):
        return self.find_element_text(MainPageLocators.INGREDIENT_COUNTER)

    @allure.step('Нажать на кнопку "Оформить заказ"')
    def click_confirm_button(self):
        self.click_on_element(MainPageLocators.CREATE_ORDER_BUTTON)

    @allure.step('Проверка, что заказ оформлен. Получаем номер заказа')
    def check_orders_create_success_and_return_order_id(self, timeout=10):
        self.check_element_displayed(MainPageLocators.ORDER_IDENTIFICATE)
        start_time = time.time()
        while True:
            order_id = self.find_element_text(MainPageLocators.ORDER_ID)
            if order_id != '9999':
                return order_id
            if time.time() - start_time > timeout:
                raise Exception(f"Order ID did not update from '9999' within {timeout} seconds.")

    @allure.step("Создание заказа")
    def create_order(self):
        self.add_ingredient_in_order()
        self.click_confirm_button()
        order_id = self.check_orders_create_success_and_return_order_id()
        self.click_close_popup_order()
        return order_id
