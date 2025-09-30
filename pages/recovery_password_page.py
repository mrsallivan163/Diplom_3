import allure
from locators.recovery_password_page_lct import RecoveryPasswordLocators
from locators.auth_page_lct import AuthPageLocators
from config import Url, Credentials
from pages.base_page import BasePage


class PasswordRecoveryPage(BasePage):

    @allure.step('Клик по кнопке "Восстановить пароль"')
    def click_password_reset_button(self):
        self.click_on_element(AuthPageLocators.FORGOT_PASSWORD)

    @allure.step('Проверка перехода на страницу востановления пароля /forgot-password')
    def check_go_to_forgot_page(self):
        self.check_element_displayed(RecoveryPasswordLocators.RESET_PASS_BUTTON)
        self.check_current_url(Url.FORGOT_PASS)

    @allure.step('Ввод email')
    def enter_email_for_recovery_password(self):
        self.enter_text(RecoveryPasswordLocators.INPUT_EMAIL, Credentials.EMAIL)

    @allure.step('Клик по кнопке "Восстановить"')
    def click_reset_button(self):
        self.click_on_element(RecoveryPasswordLocators.RESET_PASS_BUTTON)

    @allure.step('Проверка перехода на страницу востановления пароля /reset-password')
    def check_go_to_reset_password_page(self):
        self.check_element_displayed(RecoveryPasswordLocators.SAVE_BUTTON)
        self.check_current_url(Url.RECOVERY_PASSWORD)

    @allure.step('Клик на кнопку Показать/скрыть пароль')
    def click_on_show_password_button(self):
        self.check_element_displayed(RecoveryPasswordLocators.SAVE_BUTTON)
        self.click_on_element(RecoveryPasswordLocators.SHOW_PASSWORD_BUTTON)

    @allure.step('Найти активное поле "Пароль"')
    def find_input_active(self):
        return self.check_element_displayed(RecoveryPasswordLocators.PASSWORD_FIELD_ACTIVE)

    @allure.step('Сброс пароля')
    def reset_password(self):
        self.click_password_reset_button()
        self.enter_email_for_recovery_password()
        self.click_reset_button()
