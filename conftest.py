
import pytest
from pages.login_pages import LoginPage


@pytest.fixture
def logged_in_page(page):

    login = LoginPage(page)

    login.open_website()
    login.enter_username("standard_user")
    login.enter_password("secret_sauce")
    login.click_login()

    return page
