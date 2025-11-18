# pages/cart_page.py
import allure
from pages.base_page import BasePage
class CartPage(BasePage):
    @allure.step("Clciking check out button")
    def click_checkout(self):
        self.click("#checkout")