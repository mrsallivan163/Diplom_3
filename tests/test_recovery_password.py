import allure


@allure.suite('Stellar Burger. "Восстановление пароля"')
class TestRecoveryPassword:

    @allure.title('Переход на страницу восстановления пароля по кнопке «Восстановить пароль»')
    def test_click_password_reset_button(self, pages):
        pages.click_profile_button()
        pages.click_password_reset_button()
        pages.check_go_to_forgot_page()

    @allure.title('Ввод почты и клик по кнопке «Восстановить»')
    def test_enter_email_and_click_reset(self, pages):
        pages.click_profile_button()
        pages.reset_password()
        pages.check_go_to_reset_password_page()

    @allure.title('Клик по кнопке показать/скрыть пароль делает поле активным — подсвечивает его.')
    def test_make_field_active(self, pages):
        pages.click_profile_button()
        pages.reset_password()
        pages.click_on_show_password_button()
        assert pages.find_input_active()