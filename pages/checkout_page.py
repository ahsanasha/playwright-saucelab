# pages/checkout_page.py
import allure
from pages.base_page import BasePage
class CheckoutPage(BasePage):
    @allure.step("Complete the checkout info")
    def fill_checkout_info(self, first_name, last_name, postal_code):
        self.fill("#first-name", first_name)
        self.fill("#last-name", last_name)
        self.fill("#postal-code", postal_code)
        self.click("#continue")

    @allure.step("Clicking on finish button")
    def finish_checkout(self):
        self.click("#finish")

    @allure.step("Ensure the checkout process is completed success")
    def get_confirmation(self):
        return self.get_text(".complete-header")