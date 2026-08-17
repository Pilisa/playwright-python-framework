import pytest
from playwright.sync_api import expect
from pages.login_page import LoginPage
from utils.json_reader import load_users

# Load users from JSON
users = [
    (
        user["username"],
        user["password"],
        user["should_login"]
    )
    for user in load_users()
]



@pytest.mark.parametrize("username,password,should_login", users)
def test_login(page, username, password, should_login):

    login_page = LoginPage(page)

    login_page.open()
    login_page.login(username, password)

    if should_login:
        expect(page).to_have_url("https://www.saucedemo.com/inventory.html")
    else:
        expect(login_page.error_message).to_be_visible()