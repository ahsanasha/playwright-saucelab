# pages/login_page.py
import allure
from pages.base_page import BasePage

class LoginPage(BasePage):
    @allure.step("Login to the saucelabs")
    def login(self, username, password):
        self.fill("#user-name", username)
        self.fill("#password", password)
        self.click("#login-button")