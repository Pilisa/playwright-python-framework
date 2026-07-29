from playwright.sync_api import expect


def test_page_title(open_saucedemo):
    expect(open_saucedemo).to_have_title("Swag Labs")


def test_username_field(open_saucedemo):
    expect(open_saucedemo.locator("#user-name")).to_be_visible()


def test_password_field(open_saucedemo):
    expect(open_saucedemo.locator("#password")).to_be_visible()