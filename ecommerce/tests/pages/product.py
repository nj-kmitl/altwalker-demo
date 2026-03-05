from .base import BasePage


class ProductPage(BasePage):
    """Interact with elements on product page."""

    _product_details_locator = ".product-details"
    _product_name_locator = ".product-description p:first-child"
    _add_to_cart_button_locator = ".product-details button.snipcart-add-item"

    @property
    def is_product_present(self):
        return self.page.locator(self._product_details_locator).is_visible()

    @property
    def product_name(self):
        # Playwright uses the .inner_text() method instead of the .text property
        return self.page.locator(self._product_name_locator).inner_text()

    def click_add_to_cart(self):
        self.page.locator(self._add_to_cart_button_locator).click()