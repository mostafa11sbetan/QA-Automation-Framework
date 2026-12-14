from playwright.sync_api import expect
from pages.shop import CartPage


def test_add_product_to_cart(page, inventory):
    inventory.add_backpack()
    expect(inventory.element("shopping-cart-badge")).to_have_text("1")
    inventory.open_cart()
    cart = CartPage(page)
    expect(cart.element("inventory-item-name")).to_have_text("Sauce Labs Backpack")


def test_remove_product_from_cart(page, inventory):
    inventory.add_backpack()
    inventory.open_cart()
    cart = CartPage(page)
    cart.remove_backpack()
    expect(cart.element("inventory-item")).to_have_count(0)
    expect(cart.element("shopping-cart-badge")).to_have_count(0)
