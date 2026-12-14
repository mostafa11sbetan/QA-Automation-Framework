import pytest
from playwright.sync_api import expect
from pages.shop import LoginPage, InventoryPage, DEMO_PASSWORD


@pytest.fixture
def inventory(page):
    LoginPage(page).login("standard_user", DEMO_PASSWORD)
    expect(page).to_have_url("https://www.saucedemo.com/inventory.html")
    return InventoryPage(page)
