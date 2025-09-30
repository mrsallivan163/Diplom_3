import allure
from pages.base_page import BasePage
from locators.profile_page_lct import UserProfileLocators
from config import Url


class UserProfilePage(BasePage):

    @allure.step('Проверяем переход на страницу профиля')
    def check_go_to_profile(self):
        self.check_element_displayed(UserProfileLocators.PROFILE_BUTTON)
        self.check_current_url(Url.PROFILE)

    @allure.step('Нажимаем кнопку «История заказов»')
    def click_orders_history_button(self):
        self.check_element_displayed(UserProfileLocators.ORDER_HISTORY_BUTTON)
        self.click_on_element(UserProfileLocators.ORDER_HISTORY_BUTTON)

    @allure.step('Проверяем переход на страницу История заказов')
    def check_go_to_order_history(self):
        self.check_element_displayed(UserProfileLocators.ENABLED_ORDER_HISTORY_BUTTON)
        self.check_current_url(Url.ORDER_HISTORY)

    @allure.step('Нажимаем кнопку «Выход»')
    def click_logout_button(self):
        self.check_element_displayed(UserProfileLocators.LOGOUT_BUTTON)
        self.click_on_element(UserProfileLocators.LOGOUT_BUTTON)
