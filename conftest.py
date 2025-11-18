
import os, shutil, pytest, allure
from pages.login_page import LoginPage
from utilities import config_reader

# Fixture to log in as a standard user before test starts
@pytest.fixture
def login_as_standard_user(page):
    login = LoginPage(page)
    login.goto(config_reader.BASE_URL)
    login.login(config_reader.SAUCE_USERNAME, config_reader.SAUCE_PASSWORD)

# Fixture to set browser viewport size (simulate full window)
@pytest.fixture(scope="session")
def browser_context_args():
    return {
        "viewport": {"width": 1920, "height": 1080}
    }

# Hook to capture screenshot on test failure and attach to Allure report
@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()

    if rep.when == "call" and rep.failed:
        # Try to get the Playwright page object from test context
        page = item.funcargs.get("page", None)
        if page:
            screenshot = page.screenshot()
            allure.attach(screenshot, name="Failure", attachment_type=allure.attachment_type.PNG) # Attach screenshot to Allure report

# Hook to clean and recreate report folders before test run
def pytest_configure(config):
    folders = ["reports", "reports/screenshots"]
    for folder in folders:
        # Delete folder if it exists
        if os.path.exists(folder):
            shutil.rmtree(folder)
        os.makedirs(folder, exist_ok=True) # Recreate folder to ensure clean test artifacts


