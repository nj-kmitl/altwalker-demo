import time

from playwright.sync_api import sync_playwright

from tests.pages.base import BasePage
from tests.pages.home import HomePage
from tests.pages.cart import CartPage
from tests.pages.product import ProductPage


HEADLESS = False
BASE_URL = "https://altwalker.github.io/jekyll-ecommerce/"

# Global references for Playwright
playwright_context = None
playwright_instance = None
browser = None
page = None


def setUpRun():
    """Setup the Playwright browser."""
    global playwright_context, playwright_instance, browser, page

    print("Create a new Playwright Firefox session")
    playwright_context = sync_playwright()
    playwright_instance = playwright_context.start()

    browser = playwright_instance.firefox.launch(headless=HEADLESS)
    
    # You can set viewport sizes here if needed. 
    # Example: browser.new_context(viewport={"width": 1280, "height": 720})
    context = browser.new_context()
    page = context.new_page()
    
    page.set_default_timeout(15000) 
    
    viewport = page.viewport_size
    if viewport:
        print(f"Window size: {viewport['width']}x{viewport['height']}")


def tearDownRun():
    """Close the Playwright browser."""
    global playwright_instance, browser

    print("Close the Playwright session")
    if browser:
        browser.close()
    
    if playwright_instance:
        playwright_instance.stop()


class BaseModel:
    """Contains common methods for all models."""

    def setUpModel(self):
        global page
        print(f"Set up for: {type(self).__name__}")
        self.page = page

    def afterStep(self):
        time.sleep(1) # Delays for 1 second

    def v_homepage(self):
        home_page = HomePage(self.page)

        assert home_page.is_cart_button_present, "Cart button should be present."
        assert home_page.is_products_list_present, "Products list should be present."

    def v_cart_open_and_not_empty(self):
        cart_page = CartPage(self.page)
        cart_page.wait_for_snipcart()

        print(f"Items in cart: {cart_page.total_items_in_cart}")

        assert cart_page.is_cart_open, "Cart should be open."
        assert cart_page.is_content_next_button_present, "Content next step button should be present."
        assert cart_page.total_items_in_cart > 0, "Should have at least one item in cart."

    def e_do_nothing(self):
        pass


class NavigationModel(BaseModel):

    def v_product_page(self):
        product_page = ProductPage(self.page)

        print(f"Product: {product_page.product_name}")

        assert product_page.is_product_present, "Product should be present."

    def v_homepage_cart_open(self):
        base_page = BasePage(self.page)
        assert base_page.is_cart_open, "Cart should be open."

    def v_product_page_cart_open(self):
        base_page = BasePage(self.page)
        assert base_page.is_cart_open, "Cart should be open."

    def e_load_home_page(self):
        print(f"Load the e-commerce homepage from: {BASE_URL}")
        home_page = HomePage(self.page, BASE_URL)
        home_page.open()

    def e_add_to_cart_from_homepage(self):
        home_page = HomePage(self.page)
        home_page.add_to_cart_random_product()
        home_page.wait_for_cart_reload()

        print(f"Items in cart: {home_page.total_items_in_cart}")

    def e_go_to_product_page(self):
        home_page = HomePage(self.page)
        home_page.click_random_product()

    def e_close_cart(self):
        base_page = BasePage(self.page)
        base_page.click_close_cart_button()

    def e_go_to_homepage(self):
        base_page = BasePage(self.page)
        base_page.click_home_button()

    def e_add_to_cart_from_product_page(self):
        product_page = ProductPage(self.page)
        product_page.click_add_to_cart()
        product_page.wait_for_cart_reload()

    def e_open_cart(self):
        base_page = BasePage(self.page)
        base_page.click_cart_button()

    def e_close_cart_and_go_to_homepage(self):
        base_page = BasePage(self.page)
        base_page.click_close_cart_button()
        base_page.click_home_button()


class CheckoutModel(BaseModel):

    def v_billing_address(self):
        cart_page = CartPage(self.page)
        cart_page.wait_for_snipcart()

        assert cart_page.is_billing_next_button_present, "Billing next step button should be present."

    def v_payment_method(self):
        cart_page = CartPage(self.page)
        cart_page.wait_for_snipcart()

        assert cart_page.is_payment_next_button_present, "Payment next step button should be present."

    def v_order_confirmation(self):
        cart_page = CartPage(self.page)
        cart_page.wait_for_snipcart()

        assert cart_page.is_order_confirmation_present, "Order next step button should be present."

    def v_order_confirmed(self):
        base_page = BasePage(self.page)
        base_page.wait_for_snipcart()

    def e_go_to_billing_address(self):
        cart_page = CartPage(self.page)
        cart_page.click_content_cart_next_step_button()

    def e_fill_billing_and_go_to_payment(self):
        cart_page = CartPage(self.page)
        cart_page.fill_in_billing_adress_form(
            name="Altwalker", 
            city="Cluj-Napoca", 
            email="hello@test.test",
            postal_code="42012", 
            street_address1="42 Cloud Street"
        )
        cart_page.click_billing_addres_next_step_button()

    def e_fill_payment_and_go_to_confirmation(self):
        cart_page = CartPage(self.page)
        cart_page.click_payment_next_step_button()

    def e_place_order(self):
        cart_page = CartPage(self.page)
        cart_page.click_order_confirmation_place_order_button()

    def e_go_to_homepage(self):
        base_page = BasePage(self.page)
        base_page.click_close_cart_button()
        base_page.click_home_button()