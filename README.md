# 🧪 SauceDemo Automation Framework

This is a scalable automation test framework built using **Playwright**, **Python**, and **Pytest**, following the **Page Object Model (POM)** design pattern. It automates end-to-end scenarios on the [Sauce Labs Demo](https://www.saucedemo.com/) site including login, cart, and checkout flows.

## 📁 Project Structure
``` bash
sauce_demo_playwright/
├── pages/               # Page Object classes
├── tests/               # Test cases
├── utilities/           # Configs or helpers
├── conftest.py          # Pytest fixtures and hooks
├── pytest.ini           # Default Pytest config
├── requirement.txt      # Dependency list
├── .env                 # Env variables
└── README.md
```
## 📦 requirements.txt
This file lists all the Python packages your project depends on. It ensures consistent environments across machines and makes setup easy for teammates and CI/CD.
✅ How to install dependencies
``` bash
pip install -r requirements.txt
playwright install
```
📄 What's inside
``` bash
pytest                  # Core test runner
pytest-playwright      # Playwright integration for Pytest
pytest-rerunfailures   # Retry logic for flaky tests
allure-pytest          # Allure report generation
python-dotenv          # Loads environment variables from .env
```
You can lock versions like this:
``` bash
pytest==7.4.3
pytest-playwright==0.4.2
pytest-rerunfailures==11.1
allure-pytest==2.13.1
python-dotenv==1.0.0
```
🧠 Pro Tip
To update requirements.txt with your current environment:
``` bash
pip freeze > requirements.txt
```

## 🚀 Running tests
``` bash
pytest
```
Runs tests with:
- Headed browser mode
- Firefox by default
- Retry logic (2 attempts)
- Allure result generation

## 🧾 Pytest Configuration (pytest.ini)
``` bash
[pytest]
addopts = --headed --browser firefox --reruns 2 --reruns-delay 2 --alluredir=reports/allure-results
python_files = test_*.py
python_classes = Test*
python_functions = test_*
markers =
    smoke: quick checks
    regression: full suite
    flaky: unstable tests
```
## 📊 Allure Reportin
``` bash
pytest --alluredir=reports/allure-results
allure serve reports/allure-results
```
Or generate static HTML:
``` bash
allure generate reports/allure-results -o reports/allure-report --clean
```

## 🔁 Retry Logic
Enabled via pytest-rerunfailures:
- Retries failed tests up to 2 times
- Delay of 2 seconds between retries
- Can be customized per test with @pytest.mark.flaky


## 🔐 Environment Variables
Stored in .env and loaded via python-dotenv. Example:
``` bash
BASE_URL=https://www.saucedemo.com
STANDARD_USER=user01903
PASSWORD=thisispassword
```
## 📸 Screenshot Attachments
Screenshots captured on failure and attached to Allure:
``` bash
def attach_screenshot(page, request, label="Step"):
    screenshot = page.screenshot()
    allure.attach(screenshot, name=label, attachment_type=allure.attachment_type.PNG)
```

