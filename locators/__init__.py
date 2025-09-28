from locators.main_page_lct import MainPageLocators
from locators.auth_page_lct import AuthPageLocators
from locators.orders_list_page_lct import OrderListPageLocators
from locators.profile_page_lct import UserProfileLocators
from locators.recovery_password_page_lct import RecoveryPasswordLocators


class UIWorkerLocators(
    MainPageLocators,
    AuthPageLocators,
    RecoveryPasswordLocators,
    OrderListPageLocators,
    UserProfileLocators
):
    pass