# tests/test_bulk_checkout.py
import pytest, allure
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from utilities.screenshot import Screenshot
from utilities.random_data import RandomData

class TestBulkCheckout:
    # Auto-used fixture to set up page objects before each test
    @pytest.fixture(autouse=True)
    def setup(self, page, login_as_standard_user):
        self.page = page
        self.inventory = InventoryPage(page)
        self.cart = CartPage(page)
        self.checkout = CheckoutPage(page)

    # Reusable method to perform checkout for a list of item IDs
    def checkout_items(self, item_names):
        for item in item_names:
            self.inventory.add_item_to_cart(item)
        self.inventory.go_to_cart()
        self.cart.click_checkout()
        self.checkout.fill_checkout_info(RandomData.get_first_name_random(), RandomData.get_last_name_random(), RandomData.get_post_code_random())
        self.checkout.finish_checkout()
        return self.checkout.get_confirmation()
    
    @allure.title("Verify checkout process with multiple items")
    @allure.description(
    "Verifies that a user can successfully complete the checkout process with 2 items and reach the confirmation page displaying the message 'Thank you for your order!'"
)
    def test_checkout_two_items(self, page, request):
        items = ["add-to-cart-sauce-labs-backpack", "add-to-cart-sauce-labs-bolt-t-shirt"]
        confirmation = self.checkout_items(items)
        assert confirmation == "Thank you for your order!"
        Screenshot.attach_screenshot(page, request, label="Checkout 2 items Confirmation")

    @allure.title("Verify checkout process with three items")
    @allure.description(
    "Verifies that a user can successfully complete the checkout process with 3 items and reach the confirmation page displaying the message 'Thank you for your order!'"
)
    def test_checkout_three_items(self, page, request):
        items = ["add-to-cart-sauce-labs-backpack", "add-to-cart-sauce-labs-fleece-jacket", "add-to-cart-sauce-labs-bike-light"]
        confirmation = self.checkout_items(items)
        assert confirmation == "Thank you for your order!"
        Screenshot.attach_screenshot(page, request, label="Checkout 3 items Confirmation")
    
    @allure.title("Verify checkout process with four items")
    @allure.description(
    "Verifies that a user can successfully complete the checkout process with 4 items and reach the confirmation page displaying the message 'Thank you for your order!'"
)
    def test_checkout_four_items(self, page, request):
        items = [
            "add-to-cart-sauce-labs-backpack", "add-to-cart-sauce-labs-fleece-jacket", "add-to-cart-sauce-labs-bike-light",
            "add-to-cart-sauce-labs-bolt-t-shirt"
        ]
        confirmation = self.checkout_items(items)
        assert confirmation == "Thank you for your order!"
        Screenshot.attach_screenshot(page, request, label="Checkout 4 items Confirmation")