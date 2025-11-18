import allure
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from pages.inventory_page import InventoryPage
from utilities.screenshot import Screenshot
from utilities.random_data import RandomData

class TestCheckout:    
    @allure.title("Verify checkout process with an item")
    @allure.description("Verifies that a user can successfully complete the checkout process and reach " \
    "the confirmation page with the message 'Thank you for your order!'")
    def test_checkout_flow(page, request, login_as_standard_user):
        # login already done
        inventory = InventoryPage(page)
        cart = CartPage(page)
        checkout = CheckoutPage(page)
        inventory.add_item_to_cart("add-to-cart-sauce-labs-bolt-t-shirt")
        inventory.go_to_cart()
        cart.click_checkout()
        checkout.fill_checkout_info(RandomData.get_first_name_random(), RandomData.get_last_name_random(), RandomData.get_post_code_random())
        checkout.finish_checkout()
        assert checkout.get_confirmation() == "Thank you for your order!" # Assert confirmation message is correct
        Screenshot.attach_screenshot(page, request, label="Checkout Confirmation") # Attach screenshot to Allure report for visual confirmation