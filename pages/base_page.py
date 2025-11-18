# pages/base_page.py
class BasePage:
    def __init__(self, page):
        self.page = page

    def goto(self, url: str):
        self.page.goto(url)

    def click(self, selector: str):
        self.page.locator(selector).click()

    def fill(self, selector: str, text: str):
        self.page.locator(selector).fill(text)

    def get_text(self, selector: str) -> str:
        return self.page.locator(selector).text_content()

    def is_visible(self, selector: str) -> bool:
        return self.page.locator(selector).is_visible()

    def wait_for_element(self, selector: str, timeout: int = 5000):
        self.page.locator(selector).wait_for(timeout=timeout)

    def scroll_to(self, selector: str):
        self.page.locator(selector).scroll_into_view_if_needed()