
from playwright.sync_api import expect

from pages.products_pages import ProductsPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage


def test_complete_checkout(logged_in_page):

    # Add product
    products = ProductsPage(logged_in_page)

    products.add_product_to_cart("Sauce Labs Backpack")

    products.open_cart()

    # Verify cart
    cart = CartPage(logged_in_page)

    expect(cart.cart_items).to_have_count(1)

    assert "Sauce Labs Backpack" in cart.get_cart_products()

    # Checkout
    cart.click_checkout()

    checkout = CheckoutPage(logged_in_page)

    checkout.enter_customer_details(
        "Amara",
        "Shan",
        "560001"
    )

    checkout.continue_checkout()

    expect(checkout.total_price).to_be_visible()

    checkout.finish_order()

    expect(checkout.complete_header).to_have_text(
        "Thank you for your order!"
    )
