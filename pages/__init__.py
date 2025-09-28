from pages.auth_user_page import AuthUserPage
from pages.profile_page import UserProfilePage
from pages.orders_list_page import OrderListPage
from pages.recovery_password_page import PasswordRecoveryPage
from pages.main_page import MainPage
from pages.base_page import BasePage



class UIWorkerWeb(
    MainPage,
    AuthUserPage,
    OrderListPage,
    UserProfilePage,
    PasswordRecoveryPage
):
    def __init__(self, driver, locators):
        super().__init__(driver)
        self.locators = locators