# pages/inventory_page.py
import allure
from pages.base_page import BasePage
class InventoryPage(BasePage):
    @allure.step("Adding item to the cart: {item_name}")
    def add_item_to_cart(self, item_name):
        # self.click(f"text={item_name}")
        self.click(f"data-test={item_name}")
        # self.click("button:has-text('Add to cart')")
    @allure.step("Clicking on the cart button")
    def go_to_cart(self):
        self.click(".shopping_cart_link")