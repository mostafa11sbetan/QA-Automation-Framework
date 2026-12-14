from playwright.sync_api import expect
from pages.shop import CartPage, BASE_URL


def test_add_product_to_cart(page, inventory):
    inventory.add_backpack()
    expect(inventory.element("shopping-cart-badge")).to_have_text("1")
    inventory.open_cart()
    expect(page).to_have_url(BASE_URL + "cart.html")
    cart = CartPage(page)
    cart_list = cart.element("cart-list")
    expect(cart_list).to_be_visible()
    # Scope to the cart and assert the complete list, not a transient inventory DOM.
    expect(cart_list.locator("[data-test='inventory-item-name']")).to_have_text(
        ["Sauce Labs Backpack"]
    )


def test_remove_product_from_cart(page, inventory):
    inventory.add_backpack()
    inventory.open_cart()
    expect(page).to_have_url(BASE_URL + "cart.html")
    cart = CartPage(page)
    cart_list = cart.element("cart-list")
    expect(cart_list).to_be_visible()
    cart.remove_backpack()
    expect(cart_list.locator("[data-test='inventory-item']")).to_have_count(0)
    expect(cart.element("shopping-cart-badge")).to_have_count(0)
