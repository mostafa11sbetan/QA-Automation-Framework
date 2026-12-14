"""Page objects for the SauceDemo practice store."""
from playwright.sync_api import Page, expect

BASE_URL = "https://www.saucedemo.com/"
DEMO_PASSWORD = "secret_sauce"


class ShopPage:
    def __init__(self, page: Page):
        self.page = page

    def element(self, name: str):
        return self.page.locator(f"[data-test='{name}']")


class LoginPage(ShopPage):
    def login(self, username: str, password: str):
        self.page.goto(BASE_URL)
        self.element("username").fill(username)
        self.element("password").fill(password)
        self.element("login-button").click()


class InventoryPage(ShopPage):
    def names(self):
        return self.element("inventory-item-name").all_text_contents()

    def prices(self):
        return [float(p.replace("$", "")) for p in
                self.element("inventory-item-price").all_text_contents()]

    def sort(self, option: str):
        self.element("product-sort-container").select_option(option)

    def add_backpack(self):
        self.element("add-to-cart-sauce-labs-backpack").click()

    def open_cart(self):
        self.element("shopping-cart-link").click()


class CartPage(ShopPage):
    def remove_backpack(self):
        self.element("remove-sauce-labs-backpack").click()

    def checkout(self):
        self.element("checkout").click()


class CheckoutPage(ShopPage):
    def fill_details(self, first: str, last: str, postal: str):
        self.element("firstName").fill(first)
        self.element("lastName").fill(last)
        self.element("postalCode").fill(postal)

    def continue_order(self):
        self.element("continue").click()

    def finish(self):
        self.element("finish").click()
