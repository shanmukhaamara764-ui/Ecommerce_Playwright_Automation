
from playwright.sync_api import Page


class ProductsPage:

    def __init__(self, page: Page):
        self.page = page

        # Locators
        self.page_title = page.locator(".title")
        self.product_items = page.locator(".inventory_item")
        self.product_names = page.locator(".inventory_item_name")
        self.product_prices = page.locator(".inventory_item_price")
        self.cart_icon = page.locator(".shopping_cart_link")
        self.sort_dropdown = page.locator(".product_sort_container")

    def get_product_count(self):
        return self.product_items.count()

    def get_product_names(self):
        return self.product_names.all_text_contents()

    def get_product_prices(self):
        return self.product_prices.all_text_contents()

    def add_product_to_cart(self, product_name):
        product = self.page.locator(".inventory_item").filter(
            has_text=product_name
        )

        product.get_by_role("button", name="Add to cart").click()

    def remove_product_from_cart(self, product_name):
        product = self.page.locator(".inventory_item").filter(
            has_text=product_name
        )

        product.get_by_role("button", name="Remove").click()

    def open_cart(self):
        self.cart_icon.click()

    def sort_products(self, value):
        self.sort_dropdown.select_option(value)
