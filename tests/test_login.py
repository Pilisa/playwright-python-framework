from playwright.sync_api import sync_playwright
from pages.login_page import LoginPage


def test_valid_login():

    with sync_playwright() as p:

        browser = p.chromium.launch(headless=False)

        page = browser.new_page()

        login = LoginPage(page)

        login.open()

        login.login("standard_user", "secret_sauce")

        page.wait_for_timeout(3000)

        browser.close()