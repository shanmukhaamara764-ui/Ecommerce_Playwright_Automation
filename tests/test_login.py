
import pytest
from playwright.sync_api import Page, expect

from pages.login_pages import LoginPage


@pytest.mark.parametrize(
    "username,password,expected_result",
    [
        ("standard_user", "secret_sauce", "success"),
        ("locked_out_user", "secret_sauce", "error"),
        ("wrong_user", "wrong_password", "error"),
        ("standard_user", "wrong_password", "error"),
        ("", "", "error")
    ]
)
def test_login_scenarios(
    page: Page, username, password, expected_result
):

    login = LoginPage(page)

    login.open_website()
    login.enter_username(username)
    login.enter_password(password)
    login.click_login()

    if expected_result == "success":

        expect(page).to_have_url(
            "https://www.saucedemo.com/inventory.html"
        )

    else:

        expect(login.get_error_message()).to_be_visible()
