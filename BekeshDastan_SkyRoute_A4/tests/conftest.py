"""Browser lifecycle and screenshot reporting for Assignment 4."""
import os
from time import sleep

import pytest
import pytest_html
from selenium import webdriver
from selenium.common.exceptions import WebDriverException
from selenium.webdriver.edge.service import Service


def pytest_addoption(parser):
    parser.addoption("--headed", action="store_true", help="Show Edge")
    parser.addoption("--demo", action="store_true",
                     help="Show Edge and pause briefly after each screenshot")


def pytest_html_report_title(report):
    report.title = "Bekesh Dastan | Assignment 4 | Page Object Model"


@pytest.fixture
def driver(request):
    options = webdriver.EdgeOptions()
    show_window = request.config.getoption("--headed") or request.config.getoption("--demo")
    if not show_window:
        options.add_argument("--headless=new")
    options.add_argument("--window-size=1180,915" if show_window else "--window-size=1180,1650")
    options.add_argument("--lang=en-US")
    options.add_experimental_option("prefs", {
        "credentials_enable_service": False,
        "profile.password_manager_enabled": False,
        "autofill.credit_card_enabled": False,
    })
    browser = webdriver.Edge(service=Service(os.getenv("EDGE_DRIVER")), options=options)
    try:
        browser.set_page_load_timeout(40)
        yield browser
    finally:
        browser.quit()


@pytest.fixture
def capture(driver, extras, request):
    def save(label):
        extras.append(pytest_html.extras.png(driver.get_screenshot_as_base64(), name=label))
        print(f"{label} | {driver.title} | {driver.current_url}")
        if request.config.getoption("--demo"):
            sleep(2)  # Give the audience time to read an already verified screen.
    return save


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    result = (yield).get_result()
    if result.failed and "driver" in item.funcargs:
        try:
            image = item.funcargs["driver"].get_screenshot_as_base64()
        except WebDriverException:
            return
        result.extras = getattr(result, "extras", []) + [
            pytest_html.extras.png(image, name="Failure screen")
        ]
