"""TC01–TC04 use a disposable local Social instance."""
import json
import os
from urllib.error import HTTPError
from urllib.parse import urlparse
from urllib.request import Request, urlopen

import pytest
from selenium.common.exceptions import NoSuchElementException, StaleElementReferenceException
from selenium.webdriver import ActionChains, Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

BASE = os.getenv("SOCIAL_URL", "http://127.0.0.1:18320").rstrip("/")
USER, TARGET = "bd_a3_tester", "bd_a3_pilot"
EMAIL = f"{USER}@example.test"
PASSWORD = "LocalDemo_A3_2026"  # Disposable test data only.
SUBMIT = (By.CSS_SELECTOR, "form button[type='submit']")
PROFILE = (By.CSS_SELECTOR, "aside a[href='/profile']")


@pytest.fixture(scope="module")
def accounts():
    for username, full_name in [(USER, "Dastan Tester"), (TARGET, "Amina Pilot")]:
        payload = {"username": username, "full_name": full_name,
                   "email": f"{username}@example.test", "password": PASSWORD}
        req = Request(f"{BASE}/api/v1/auth/register", json.dumps(payload).encode(),
                      headers={"Content-Type": "application/json"})
        try:
            with urlopen(req, timeout=15) as response:
                assert response.status == 201
        except HTTPError as exc:
            if exc.code != 409:  # The two fixtures may already exist on a rerun.
                raise


@pytest.fixture(scope="module", autouse=True)
def local_only():
    url = urlparse(BASE)
    if url.scheme not in {"http", "https"} or url.hostname not in {"127.0.0.1", "localhost", "::1"}:
        pytest.fail("Use a disposable local Social instance.")


@pytest.fixture
def login_page(driver):
    driver.get(f"{BASE}/login")
    driver.execute_script("localStorage.setItem('social-theme', 'light')")
    driver.refresh()


@pytest.fixture
def signed_in(driver, accounts, login_page):
    wait = WebDriverWait(driver, 12)
    wait.until(EC.visibility_of_element_located((By.ID, "email"))).send_keys(EMAIL)
    driver.find_element(By.ID, "password").send_keys(PASSWORD)
    wait.until(EC.element_to_be_clickable(SUBMIT)).click()
    wait.until(EC.url_to_be(f"{BASE}/"))
    wait.until(EC.text_to_be_present_in_element((By.TAG_NAME, "aside"), f"@{USER}"))
    return wait


def test_01_implicit_wait_for_validation(driver, login_page, capture):
    """Find both validation messages after submitting the empty form."""
    messages = ["Email is required", "Password is required"]
    driver.implicitly_wait(5)
    try:
        driver.find_element(*SUBMIT).click()
        errors = [driver.find_element(By.XPATH, f"//form//p[normalize-space()='{msg}']")
                  for msg in messages]
    finally:
        driver.implicitly_wait(0)
    # A node may already exist while the form is still fading in.
    for error, message in zip(errors, messages):
        visible = WebDriverWait(driver, 5).until(EC.visibility_of(error))
        assert visible.text == message
    assert driver.current_url == f"{BASE}/login"
    capture("Empty form shows both required-field messages")


def test_02_explicit_wait_for_profile(driver, signed_in, capture):
    """Wait for specific UI states after login and navigation."""
    wait = signed_in
    link = wait.until(EC.element_to_be_clickable(PROFILE))
    link.click()
    wait.until(EC.url_to_be(f"{BASE}/profile"))
    title = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, "main h1")))
    assert title.text == "Dastan Tester"
    assert f"@{USER}" in driver.find_element(By.TAG_NAME, "main").text
    capture("Profile name and username match the signed-in account")


def test_03_fluent_wait_for_search(driver, signed_in, capture):
    """Use a custom polling interval and ignore transient DOM changes."""
    wait = signed_in
    wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "aside a[href='/explore']"))).click()
    search = wait.until(EC.visibility_of_element_located(
        (By.CSS_SELECTOR, "main input[placeholder^='Search people']")))
    # Remove the default suggestions before looking for a genuine result.
    unknown = "bd_a3_missing_7632"
    search.send_keys(unknown)
    wait.until(EC.text_to_be_present_in_element(
        (By.TAG_NAME, "main"), f'No people found for "{unknown}"'))
    capture("No match for the first search")
    search.clear()
    search.send_keys(TARGET)

    polls = 0

    def matching_profile(browser):
        nonlocal polls
        polls += 1
        link = browser.find_element(
            By.XPATH, f"//main//div[p[normalize-space()='@{TARGET}']]/a")
        if link.is_displayed() and link.text == "Amina Pilot":
            return link
        return False

    # Selenium Python implements fluent waiting through configurable WebDriverWait.
    fluent = WebDriverWait(driver, timeout=10, poll_frequency=0.2,
                           ignored_exceptions=(NoSuchElementException,
                                               StaleElementReferenceException))
    result = fluent.until(matching_profile, "Expected Amina Pilot in People results")
    assert result.get_attribute("href").startswith(f"{BASE}/profile/")
    assert search.get_attribute("value") == TARGET
    print(f"Fluent wait checks: {polls}")
    capture("Matching profile returned after the query changed")


def test_04_action_chains_login(driver, accounts, login_page, capture):
    """Replace an email with Ctrl+A and submit with Enter."""
    wait = WebDriverWait(driver, 12)
    email = wait.until(EC.element_to_be_clickable((By.ID, "email")))
    password = driver.find_element(By.ID, "password")
    draft = "draft@example.test"
    ActionChains(driver).move_to_element(email).click().send_keys(draft).perform()
    assert email.get_attribute("value") == draft
    capture("Draft address before keyboard correction")

    (ActionChains(driver)
        .key_down(Keys.CONTROL).send_keys("a").key_up(Keys.CONTROL)
        .send_keys(EMAIL)
        .move_to_element(password).click().send_keys(PASSWORD)
        .perform())
    assert email.get_attribute("value") == EMAIL
    assert driver.switch_to.active_element == password
    assert password.get_attribute("type") == "password"
    capture("Correct address and masked password before Enter")
    ActionChains(driver).send_keys(Keys.ENTER).perform()
    wait.until(EC.url_to_be(f"{BASE}/"))
    wait.until(EC.text_to_be_present_in_element((By.TAG_NAME, "aside"), f"@{USER}"))
    capture("Enter signed in the expected account")
