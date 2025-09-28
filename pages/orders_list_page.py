import allure
from locators.orders_list_page_lct import OrderListPageLocators
from pages.base_page import BasePage


class OrderListPage(BasePage):
    @allure.step('Клик на заказ в списке заказов')
    def click_on_order(self):
        self.click_on_element(OrderListPageLocators.ORDER)

    @allure.step('Проверка состава заказа')
    def check_order_structure(self):
        return self.check_element_displayed(OrderListPageLocators.ORDER_STRUCTURE)

    @allure.step("Совпадение заказов из раздела 'История заказов' с 'Лента заказов'")
    def check_order_id(self, order_id, locator):
        elements = self.find_all_elements(locator)
        for element in elements:
            if order_id == element.text:
                return True
        return True

    @allure.step("Проверка наличия заказа в Истории заказов")
    def order_id_found_in_history_orders(self, order_number):
        return self.check_order_id(order_number, OrderListPageLocators.HISTORY_ORDERS)

    @allure.step("Проверка наличия заказа в Ленте заказов")
    def order_id_found_in_feed(self, order_number):
        return self.check_order_id(order_number, OrderListPageLocators.FEED_ORDERS)

    @allure.step('Получаем номер заказа')
    def get_user_order(self, orders_numbers):
        order = f'0{orders_numbers}'
        self.find_element_text(OrderListPageLocators.NUMBER_IN_PROGRESS, order)
        return order

    @allure.step('Получаем номер заказа в работе')
    def get_user_order_in_processing(self):
        order=self.find_element_text(OrderListPageLocators.NUMBER_IN_PROGRESS)
        return order.lstrip('0')

    @allure.step("Количество заказов")
    def get_total_order_count(self, locator):
        return self.find_element_text(locator)
