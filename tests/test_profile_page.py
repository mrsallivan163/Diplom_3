import allure


@allure.suite('Stellar Burger. "Личный кабинет"')
class TestProfilePage():

    @allure.title('Переход по клику на «Личный кабинет»')
    def test_go_to_profile_from_header(self, pages, logged_in_pages):
        pages.click_profile_button()
        pages.check_go_to_profile()

    @allure.title('Переход в раздел "История заказа" в ЛК"»')
    def test_go_to_order_history(self, pages, logged_in_pages):
        pages.click_profile_button()
        pages.click_orders_history_button()
        pages.check_go_to_order_history()

    @allure.title('Разлогин пользователя из раздела «Личный кабинет»')
    def test_logout_user(self, pages, logged_in_pages):
        pages.click_profile_button()
        pages.click_logout_button()
        pages.check_logout_user()
