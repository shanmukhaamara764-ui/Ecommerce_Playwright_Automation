
from playwright.sync_api import expect

from pages.products_pages import ProductsPage


def test_verify_products(logged_in_page):

    products = ProductsPage(logged_in_page)

    expect(products.page_title).to_have_text("Products")

    assert products.get_product_count() == 6


def test_product_names(logged_in_page):

    products = ProductsPage(logged_in_page)

    names = products.get_product_names()

    print(names)

    assert len(names) == 6


def test_add_product_to_cart(logged_in_page):

    products = ProductsPage(logged_in_page)

    products.add_product_to_cart("Sauce Labs Backpack")

    expect(
        logged_in_page.locator(".shopping_cart_badge")
    ).to_have_text("1")


def test_remove_product_from_cart(logged_in_page):

    products = ProductsPage(logged_in_page)

    products.add_product_to_cart("Sauce Labs Backpack")

    products.remove_product_from_cart("Sauce Labs Backpack")

    expect(
        logged_in_page.locator(".shopping_cart_badge")
    ).to_have_count(0)


def test_sort_products(logged_in_page):

    products = ProductsPage(logged_in_page)

    products.sort_products("lohi")

    prices = products.get_product_prices()

    numeric_prices = [
        float(price.replace("$", ""))
        for price in prices
    ]

    assert numeric_prices == sorted(numeric_prices)
