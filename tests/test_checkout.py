import pytest
from playwright.sync_api import expect
from pages.shop import CartPage, CheckoutPage, BASE_URL


@pytest.fixture
def checkout(page, inventory):
    inventory.add_backpack()
    inventory.open_cart()
    CartPage(page).checkout()
    return CheckoutPage(page)


def test_complete_order(page, checkout):
    checkout.fill_details("Demo", "Tester", "12345")
    checkout.continue_order()
    expect(checkout.element("inventory-item-name")).to_have_text("Sauce Labs Backpack")
    checkout.finish()
    expect(page).to_have_url(BASE_URL + "checkout-complete.html")
    expect(checkout.element("complete-header")).to_have_text("Thank you for your order!")


@pytest.mark.parametrize("first,last,postal,message", [
    ("", "Tester", "12345", "First Name is required"),
    ("Demo", "", "12345", "Last Name is required"),
    ("Demo", "Tester", "", "Postal Code is required"),
])
def test_required_checkout_fields(page, checkout, first, last, postal, message):
    checkout.fill_details(first, last, postal)
    checkout.continue_order()
    expect(checkout.element("error")).to_contain_text(message)
    expect(page).to_have_url(BASE_URL + "checkout-step-one.html")
