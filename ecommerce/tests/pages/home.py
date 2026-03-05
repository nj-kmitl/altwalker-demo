from random import randint

from .base import BasePage

class HomePage(BasePage):
    """Interact with elements on the home page."""

    _products_locator = ".products div.product"
    _add_to_cart_button_locator = "button.snipcart-add-item"

    @property
    def is_products_list_present(self):
        # We check the first element to see if the list is present and visible
        return self.page.locator(self._products_locator).first.is_visible()

    @property
    def products_cout(self):  # Note: Kept your original spelling of 'cout'
        # .count() replaces len(find_elements(...))
        return self.page.locator(self._products_locator).count()

    def click_random_product(self):
        # Ensure we don't try to randint if count is 0
        count = self.products_cout
        if count == 0:
            raise Exception("No products found on the page to click.")
            
        product_index = randint(0, count - 1)
        return self.click_product(product_index)

    def click_product(self, product_index):
        # Playwright's .nth() method selects the element at the specific zero-based index
        product = self.page.locator(self._products_locator).nth(product_index)
        product.locator("a.product").click()

    def add_to_cart_random_product(self):
        count = self.products_cout
        if count == 0:
            raise Exception("No products found on the page to add to cart.")
            
        product_index = randint(0, count - 1)
        return self.add_to_cart_product(product_index)

    def add_to_cart_product(self, product_index):
        product = self.page.locator(self._products_locator).nth(product_index)
        product.locator(self._add_to_cart_button_locator).click()