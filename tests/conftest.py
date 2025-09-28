import pytest
from selenium import webdriver
from config import Url
from locators import UIWorkerLocators
from pages import UIWorkerWeb
from utils.api_client import register_new_user_and_return_credentials, delete_user_by_auth_token


@pytest.fixture(params=['chrome', 'firefox'])
def driver(request):
    browser_name = request.param
    if browser_name == 'chrome':
        browser = webdriver.Chrome()
    elif browser_name == 'firefox':
        browser = webdriver.Firefox()
    else:
        raise ValueError(f"Unsupported browser: {browser_name}")
    browser.get(Url.MAIN)
    yield browser
    browser.quit()

@pytest.fixture(scope='function')
def pages(driver):
    return UIWorkerWeb(driver, UIWorkerLocators())

@pytest.fixture
def registered_user():
    credentials = register_new_user_and_return_credentials()
    yield credentials
    delete_user_by_auth_token(credentials['auth_token'])

@pytest.fixture(scope='function')
def logged_in_pages(pages, registered_user):
    user_data = registered_user
    pages.login(user_data['email'], user_data['password'])
    return pages
