from .base import BasePage


class CartPage(BasePage):
    """Interact with elements on the cart page."""

    _content_cart_next_step_button_locator = "#snipcart-main-content #snipcart-actions a"
    _billing_addres_next_step_button_locator = "#snipcart-next"
    _payment_next_step_button_locator = "#snipcart-paymentmethod-pay"
    _order_confirmation_place_order_button_locator = "a.js-submit"
    _billing_address_form_locator = "#snipcart-billingaddress-form"

    _billing_name_locator = "#snip-name"
    _billing_city_locator = "#snip-city"
    _billing_email_locator = "#snip-email"
    _billing_street_address1_locator = "#snip-address1"
    _billing_postal_code_locator = "#snip-postalCode"

    def __init__(self, page, base_url=None, timeout=10, **url_kwargs):
        super().__init__(page, base_url=base_url, timeout=timeout, **url_kwargs)

    @property
    def is_content_next_button_present(self):
        return self.page.locator(self._content_cart_next_step_button_locator).is_visible()

    @property
    def is_billing_next_button_present(self):
        return self.page.locator(self._billing_addres_next_step_button_locator).is_visible()

    @property
    def is_payment_next_button_present(self):
        return self.page.locator(self._payment_next_step_button_locator).is_visible()

    @property
    def is_order_confirmation_present(self):
        return self.page.locator(self._order_confirmation_place_order_button_locator).is_visible()

    def click_content_cart_next_step_button(self):
        self.wait_for_snipcart()
        self.page.locator(self._content_cart_next_step_button_locator).click()

    def click_billing_addres_next_step_button(self):
        self.wait_for_snipcart()
        self.page.locator(self._billing_addres_next_step_button_locator).click()

    def click_payment_next_step_button(self):
        self.wait_for_snipcart()
        self.page.locator(self._payment_next_step_button_locator).click()

    def click_order_confirmation_place_order_button(self):
        self.wait_for_snipcart()
        self.page.locator(self._order_confirmation_place_order_button_locator).click()

    def fill_in_billing_adress_form(self, name="", city="", email="", street_address1="", postal_code=""):
        print("Fill Billing Form")

        if name != "":
            self.page.locator(self._billing_name_locator).fill(str(name))
        if city != "":
            self.page.locator(self._billing_city_locator).fill(str(city))
        if email != "":
            self.page.locator(self._billing_email_locator).fill(str(email))
        if street_address1 != "":
            self.page.locator(self._billing_street_address1_locator).fill(str(street_address1))
        if postal_code != "":
            self.page.locator(self._billing_postal_code_locator).fill(str(postal_code))