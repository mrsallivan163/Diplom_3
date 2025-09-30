import allure


@allure.suite('Stellar Burger. "Основной функционал"')
class TestMainPage:

    @allure.title('Переход по клику на «Конструктор»')
    def test_go_to_constructor_after_click(self, pages):
        pages.click_orders_tape_list_button()
        pages.click_constructor_button()
        pages.check_go_to_main_after_click_constructor_button()

    @allure.title('Переход по клику на «Лента заказов»')
    def test_go_to_order_tape_list_after_click(self, pages):
        pages.click_orders_tape_list_button()
        pages.check_go_to_main_after_click_tape_orders_button()

    @allure.title('Если кликнуть на ингредиент, появится всплывающее окно с деталями')
    def test_popup_details_ingredient(self, pages):
        pages.click_on_first_ingredient()
        pages.check_open_popup()

    @allure.title('Всплывающее окно закрывается кликом по крестику')
    def test_close_popup_details_ingredient(self, pages):
        pages.click_on_first_ingredient()
        pages.check_close_popup_ingredient()

    @allure.title('При добавлении ингредиента в заказ, увеличивается каунтер данного ингредиента')
    def test_counter_ingredient(self, pages):
        default_count = pages.get_counter_value()
        pages.add_ingredient_in_order()
        actual_value = pages.get_counter_value()
        assert actual_value > default_count

    @allure.title('Залогиненный пользователь может оформить заказ.')
    def test_create_success_order_if_user_auth(self, pages, logged_in_pages):
        pages.add_ingredient_in_order()
        pages.click_confirm_button()
        order_id = pages.check_orders_create_success_and_return_order_id()
        assert len(order_id)>1
