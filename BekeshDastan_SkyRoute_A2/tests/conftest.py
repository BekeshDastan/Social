"""Shared WebDriver setup and evidence for Bekesh Dastan's Assignment 2."""

import os

import pytest
import pytest_html
from selenium import webdriver
from selenium.common.exceptions import WebDriverException
from selenium.webdriver.edge.service import Service
from selenium.webdriver.support.ui import WebDriverWait


def pytest_addoption(parser):
    parser.addoption("--headed", action="store_true", help="Show the browser window")


def pytest_html_report_title(report):
    report.title = "Bekesh Dastan | Social and flight reservation | Assignment 2"


@pytest.fixture
def driver(request):
    options = webdriver.EdgeOptions()
    if not request.config.getoption("--headed"):
        options.add_argument("--headless=new")
    options.add_argument("--window-size=1440,1000")
    options.add_argument("--lang=en-US")
    options.add_experimental_option("prefs", {
        "credentials_enable_service": False,
        "profile.password_manager_enabled": False,
        "autofill.credit_card_enabled": False,
    })
    service = Service(executable_path=os.getenv("EDGE_DRIVER"))
    browser = webdriver.Edge(service=service, options=options)
    try:
        browser.set_page_load_timeout(45)
        yield browser
    finally:
        browser.quit()


@pytest.fixture
def wait(driver):
    return WebDriverWait(driver, 20)


@pytest.fixture
def capture(driver, extras):
    """Embed browser screenshots in the portable HTML report."""
    def save(label):
        image = driver.get_screenshot_as_base64()
        extras.append(pytest_html.extras.png(image, name=label))
        print(f"{label} | {driver.title} | {driver.current_url}")

    return save


@pytest.hookimpl(hookwrapper=True, tryfirst=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    if call.when == "call" and report.failed and "driver" in item.funcargs:
        try:
            image = item.funcargs["driver"].get_screenshot_as_base64()
        except WebDriverException:
            return  # Keep the original error if the browser has already exited.
        report.extras = getattr(report, "extras", []) + [
            pytest_html.extras.png(image, name="Page at failure")
        ]
