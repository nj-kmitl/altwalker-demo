class BasePage:
    """Interact with elements common on every page."""

    # Playwright uses plain string selectors instead of (By.CSS_SELECTOR, "...")
    _home_button_locator = "header .site-title"
    _cart_button_locator = "header .snipcart-checkout"
    _cart_locator = "#snipcart-main-content"
    _cart_close_button_locator = "#snipcart-close"
    _total_items_in_cart_locator = ".snipcart-total-items"
    _cart_items_list_holder_locator = "#snipcart-sub-content"

    def __init__(self, page, base_url=None, timeout=30, **url_kwargs):
        # We replace the pypom super() call with standard assignments
        self.page = page
        self.base_url = base_url
        self.timeout = timeout * 1000  # Playwright uses milliseconds, converting from seconds

    @property
    def is_cart_button_present(self):
        return self.page.locator(self._cart_button_locator).is_visible()

    @property
    def is_cart_open(self):
        return self.page.locator(self._cart_locator).is_visible()

    @property
    def total_items_in_cart(self):
        # Playwright allows chaining locators to search within a parent element
        text = self.page.locator(self._cart_button_locator).locator(self._total_items_in_cart_locator).inner_text()
        return int(text)
    
    def open(self):
        """Navigates to the base_url."""
        if self.base_url:
            self.page.goto(self.base_url, timeout=self.timeout)
        else:
            raise ValueError("Cannot open page: No base_url was provided.")

    def wait_for_snipcart(self, timeout=10):
        # page.wait_for_function replaces the custom Selenium class and WebDriverWait entirely
        js_condition = "() => typeof Snipcart !== 'undefined' && typeof Snipcart._initialized !== 'undefined' && typeof Snipcart.ready !== 'undefined' && Snipcart._initialized && Snipcart.ready"
        self.page.wait_for_function(js_condition, timeout=timeout * 1000)

    def wait_for_cart_reload(self, timeout=10):
        # wait_for(state="visible") replaces EC.visibility_of_element_located
        self.page.locator(self._cart_items_list_holder_locator).wait_for(state="visible", timeout=timeout * 1000)

    def click_cart_button(self):
        self.wait_for_snipcart()
        self.page.locator(self._cart_button_locator).click()

    def click_close_cart_button(self):
        self.page.locator(self._cart_close_button_locator).click()

    def click_home_button(self):
        self.page.locator(self._home_button_locator).click()