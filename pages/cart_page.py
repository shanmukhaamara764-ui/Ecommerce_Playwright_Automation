
from playwright.sync_api import Page


class CartPage:

    def __init__(self, page: Page):
        self.page = page

        self.cart_items = page.locator(".cart_item")
        self.checkout_button = page.locator("#checkout")
        self.continue_shopping = page.locator("#continue-shopping")

    def get_cart_products(self):
        return self.cart_items.locator(".inventory_item_name").all_text_contents()

    def remove_product(self, product_name):

        product = self.cart_items.filter(has_text=product_name)

        product.get_by_role("button", name="Remove").click()

    def click_checkout(self):
        self.checkout_button.click()
