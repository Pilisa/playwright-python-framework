import pytest
@pytest.fixture
def open_saucedemo(page):
    page.goto("https://www.saucedemo.com/")
    yield page
    page.screenshot(path="screenshots/final-state.png")


@pytest.fixture
def api_request(playwright):
    request = playwright.request.new_context()
    yield request
    request.dispose()