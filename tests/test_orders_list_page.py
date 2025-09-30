import allure
import pytest
from locators import OrderListPageLocators


class TestOrderListPage():

    @allure.title('Если кликнуть на заказ, откроется всплывающее окно с деталями')
    def test_get_order_popup(self, pages):
        pages.click_orders_tape_list_button()
        pages.click_on_order()
        assert pages.check_order_structure()

    @allure.title('Заказы пользователя из раздела «История заказов» отображаются на странице «Лента заказов»')
    def test_matches_order_with_list(self, pages, logged_in_pages):
        order_id = pages.create_order()
        pages.click_profile_button()
        pages.click_orders_history_button()
        order_id_history = pages.order_id_found_in_history_orders(order_id)
        pages.click_orders_tape_list_button()
        order_id_feed = pages.order_id_found_in_feed(order_id)
        assert order_id_history == order_id_feed

    @allure.title('При создании заказа, происходит увеличения значения счетчиков заказов "Выполнено за все время"/"Выполнено за сегодня"')
    @pytest.mark.parametrize('counter', [OrderListPageLocators.TOTAL_ORDER_COUNT, OrderListPageLocators.DAILY_ORDER_COUNT])
    def test_today_orders_counter(self, pages, logged_in_pages, counter):
        pages.click_orders_tape_list_button()
        default_value = pages.get_total_order_count(counter)
        pages.click_constructor_button()
        pages.create_order()
        pages.click_orders_tape_list_button()
        current_value = pages.get_total_order_count(counter)
        assert current_value > default_value

    @allure.title('Проверка отображения номера заказа в разделе "В работе')
    def test_new_order_appears_in_work_list(self, pages, logged_in_pages):
        order_id_success = pages.create_order()
        pages.click_orders_tape_list_button()
        order_id_processing = pages.get_user_order_in_processing()
        assert order_id_success == order_id_processing
