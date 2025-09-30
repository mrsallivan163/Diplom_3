import allure
from locators.auth_page_lct import AuthPageLocators
from locators.main_page_lct import MainPageLocators
from locators.profile_page_lct import UserProfileLocators
from selenium.webdriver.support import expected_conditions as EC
from config import Url
from pages.base_page import BasePage

class AuthUserPage(BasePage):

    @allure.step('Клик по кнопке "Личный кабинет" в хэдере')
    def click_profile_button(self):
        self.wait.until(EC.element_to_be_clickable(MainPageLocators.PROFILE_BUTTON)).click()
        self.wait.until(EC.element_to_be_clickable(UserProfileLocators.PROFILE_BUTTON))

    @allure.step('Заполняем поле "email"')
    def enter_email_field(self, user_email):
        self.element_is_clickable(AuthPageLocators.EMAIL_FIELD)
        self.click_on_element(AuthPageLocators.EMAIL_FIELD)
        self.enter_text(AuthPageLocators.EMAIL_FIELD, user_email)

    @allure.step('Заполняем поле "Пароль"')
    def enter_password_field(self, user_password):
        self.element_is_clickable(AuthPageLocators.PASSWORD_FIELD)
        self.click_on_element(AuthPageLocators.PASSWORD_FIELD)
        self.enter_text(AuthPageLocators.PASSWORD_FIELD, user_password)

    @allure.step('Нажимаем кнопку «Войти»')
    def click_login_button(self):
        self.element_is_clickable(AuthPageLocators.LOGIN_BUTTON)
        self.click_on_element(AuthPageLocators.LOGIN_BUTTON)

    @allure.step('Авторизация пользователя')
    def login(self, email, password):
        self.click_profile_button()
        self.enter_email_field(email)
        self.enter_password_field(password)
        self.click_login_button()
        self.wait.until(EC.visibility_of_element_located(MainPageLocators.MAIN_PAGE_TITLE))

    @allure.step('Проверяем переход на страницу Авторизации')
    def check_logout_user(self):
        self.check_element_displayed(AuthPageLocators.LOGIN_BUTTON)
        self.check_current_url(Url.LOGIN)
