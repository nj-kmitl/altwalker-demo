import random
from playwright.sync_api import sync_playwright

BASE_URL = "https://fekmitl.pythonanywhere.com/currency"
HEADLESS = False


class CurrencyModel:
    """Test class matching the model name in CurrencyModel.json."""

    # ── Fixtures / Lifecycle ────────────────────────────────────────────

    def setUpModel(self):
        """Called once when model is loaded"""
        self.playwright = sync_playwright().start()
        self.browser = self.playwright.chromium.launch(headless=HEADLESS)
        self.page = self.browser.new_page()
        self.page.goto(BASE_URL)
        self.page.wait_for_load_state("networkidle")

        # Model variables (mirror the JSON actions)
        self.attempt = 0
        self.amount = "blank"
        self.answer = "blank"

    def tearDownModel(self):
        """Called once after all tests are done."""
        self.browser.close()
        self.playwright.stop()

    def afterStep(self):
        """Called after every step/edge action."""
        # Small delay to make test execution more observable (optional)
        self.page.wait_for_timeout(500)  # 500ms delay

    # ── Helpers ──────────────────────────────────────────────────────────

    def _get_captcha_expression(self) -> str:
        """Read the math expression from #algebra_expression."""
        return self.page.locator("#algebra_expression").inner_text().strip()

    def _solve_captcha(self) -> str:
        """Evaluate the math expression and return the correct answer."""
        expr = self._get_captcha_expression()
        try:
            return str(int(eval(expr)))
        except Exception:
            return str(eval(expr))

    def _get_wrong_captcha_answer(self) -> str:
        """Return an answer that is guaranteed to be wrong."""
        correct = self._solve_captcha()
        wrong = str(int(correct) + random.randint(1, 100))
        return wrong

    # ── Vertices (assertions / state checks) ────────────────────────────

    def v_entry_page(self):
        """Verify we are on the entry/converter page."""
        assert "/currency" in self.page.url, (
            f"Expected /currency in URL, got {self.page.url}"
        )
        # Amount input and captcha input must be visible
        assert self.page.locator("#eur_amount").is_visible(), (
            "#eur_amount input should be visible on the entry page"
        )
        assert self.page.locator("#algebra_answer").is_visible(), (
            "#algebra_answer input should be visible on the entry page"
        )
        # The math expression span must be present
        assert self.page.locator("#algebra_expression").is_visible(), (
            "#algebra_expression should be visible on the entry page"
        )

    def v_result_page(self):
        """Verify we are on the result page after a successful conversion."""
        # #thb_amount span must be visible with the converted value
        assert self.page.locator("#thb_amount").is_visible(), (
            "#thb_amount should be visible on the result page"
        )
        # #eur_amount span shows the submitted EUR value
        assert self.page.locator("#eur_amount").is_visible(), (
            "#eur_amount span should be visible on the result page"
        )
        # Back button must be present
        assert self.page.locator("#back").is_visible(), (
            "#back button should be visible on the result page"
        )

    # ── Edges (actions) ─────────────────────────────────────────────────

    def e_enter_valid_amount(self):
        """Type a valid numeric amount into #eur_amount."""
        valid_amount = str(round(random.uniform(1, 10000), 2))
        self.page.locator("#eur_amount").fill(valid_amount)
        self.amount = "valid"

    def e_enter_invalid_amount(self):
        """Type an invalid (non-numeric) value into #eur_amount."""
        invalid_values = ["abc", "!@#", "12.34.56", "--5", "two hundred"]
        chosen = random.choice(invalid_values)
        self.page.locator("#eur_amount").fill(chosen)
        self.amount = "invalid"

    def e_enter_blank_amount(self):
        """Clear the #eur_amount field."""
        self.page.locator("#eur_amount").fill("")
        self.amount = "blank"

    def e_enter_correct_answer(self):
        """Solve the captcha and enter the correct answer into #algebra_answer."""
        correct = self._solve_captcha()
        self.page.locator("#algebra_answer").fill(correct)
        self.answer = "correct"

    def e_enter_incorrect_answer(self):
        """Enter a wrong answer into #algebra_answer."""
        wrong = self._get_wrong_captcha_answer()
        self.page.locator("#algebra_answer").fill(wrong)
        self.answer = "incorrect"

    def e_enter_blank_answer(self):
        """Clear the #algebra_answer field."""
        self.page.locator("#algebra_answer").fill("")
        self.answer = "blank"

    def e_submit_okay(self):
        """Submit with valid amount + correct captcha → result page."""
        self.page.locator("button[type='submit']").click()
        self.page.wait_for_load_state("networkidle")

    def e_submit_blank_amount(self):
        """Submit when amount is blank → stay on entry page."""
        self.page.locator("button[type='submit']").click()
        self.page.wait_for_load_state("networkidle")

    def e_submit_invalid_amount(self):
        """Submit when amount is invalid → stay on entry page with #error_message."""
        self.page.locator("button[type='submit']").click()
        self.page.wait_for_load_state("networkidle")

    def e_submit_blank_answer(self):
        """Submit when captcha is blank → stay on entry page."""
        self.page.locator("button[type='submit']").click()
        self.page.wait_for_load_state("networkidle")

    def e_submit_incorrect_answer(self):
        """Submit with wrong captcha (attempt < 3) → stay on entry page, attempt++."""
        self.page.locator("button[type='submit']").click()
        self.page.wait_for_load_state("networkidle")
        self.attempt += 1

    def e_submit_incorrect_answer_too_many_attempts(self):
        """Submit after 3+ failed captcha attempts → reset."""
        self.page.locator("button[type='submit']").click()
        self.page.wait_for_load_state("networkidle")
        self.attempt = 0

    def e_back(self):
        """Click the #back button on the result page to return to entry page."""
        self.page.locator("#back").click()
        self.page.wait_for_load_state("networkidle")

        # Reset model variables (mirrors JSON actions for e_back)
        self.attempt = 0
        self.amount = "blank"
        self.answer = "blank"