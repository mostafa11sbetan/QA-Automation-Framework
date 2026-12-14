from playwright.sync_api import expect


def test_products_are_displayed(inventory):
    expect(inventory.element("inventory-item").first).to_be_visible()
    assert len(inventory.names()) > 0


def test_sort_name_descending(inventory):
    inventory.sort("za")
    names = inventory.names()
    assert len(names) > 1
    assert names == sorted(names, reverse=True)


def test_sort_price_ascending(inventory):
    inventory.sort("lohi")
    prices = inventory.prices()
    assert len(prices) > 1
    assert prices == sorted(prices)
