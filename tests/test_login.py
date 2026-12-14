"""Login tests for the public SauceDemo training application."""
import pytest
from playwright.sync_api import Page, expect

BASE_URL = "https://www.saucedemo.com/"
DEMO_PASSWORD = "secret_sauce"  # Public training credential, not a private secret.


def login(page: Page, username: str, password: str) -> None:
    page.goto(BASE_URL)
    page.locator("[data-test='username']").fill(username)
    page.locator("[data-test='password']").fill(password)
    page.locator("[data-test='login-button']").click()


def test_valid_login(page: Page):
    login(page, "standard_user", DEMO_PASSWORD)
    expect(page).to_have_url("https://www.saucedemo.com/inventory.html")
    expect(page.locator("[data-test='inventory-container']")).to_be_visible()


@pytest.mark.parametrize("username,password,message", [
    ("standard_user", "incorrect_password", "Username and password do not match"),
    ("locked_out_user", DEMO_PASSWORD, "Sorry, this user has been locked out"),
    ("", DEMO_PASSWORD, "Username is required"),
    ("standard_user", "", "Password is required"),
])
def test_invalid_login(page: Page, username: str, password: str, message: str):
    login(page, username, password)
    error = page.locator("[data-test='error']")
    expect(error).to_be_visible()
    expect(error).to_contain_text(message)
    expect(page).to_have_url(BASE_URL)
