"""Positive and negative login scenarios."""
import pytest
from playwright.sync_api import expect
from pages.shop import LoginPage, BASE_URL, DEMO_PASSWORD


def test_valid_login(page):
    login = LoginPage(page)
    login.login("standard_user", DEMO_PASSWORD)
    expect(page).to_have_url(BASE_URL + "inventory.html")
    expect(login.element("inventory-container")).to_be_visible()


@pytest.mark.parametrize("username,password,message", [
    ("standard_user", "incorrect_password", "Username and password do not match"),
    ("locked_out_user", DEMO_PASSWORD, "Sorry, this user has been locked out"),
    ("", DEMO_PASSWORD, "Username is required"),
    ("standard_user", "", "Password is required"),
])
def test_invalid_login(page, username, password, message):
    login = LoginPage(page)
    login.login(username, password)
    error = login.element("error")
    expect(error).to_be_visible()
    expect(error).to_contain_text(message)
    expect(page).to_have_url(BASE_URL)
