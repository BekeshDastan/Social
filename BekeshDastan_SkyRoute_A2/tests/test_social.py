"""TC01 and TC02 exercise the actual Social UI in a fresh browser per test."""

import json
import os
from urllib.error import HTTPError
from urllib.parse import urlparse
from urllib.request import Request, urlopen

import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC


BASE = os.getenv("SOCIAL_URL", "http://127.0.0.1:18320").rstrip("/")
ACCOUNT = "bd_a2_tester"
TARGET = "bd_a2_traveler"
PASSWORD = "LocalDemo_A2_2026"  # Only for disposable local fixtures.


@pytest.fixture(scope="module", autouse=True)
def sample_users():
    """Create two local fixtures once. A repeat run may find them registered."""
    assert urlparse(BASE).hostname in {"localhost", "127.0.0.1", "::1"}
    for username, full_name in [(ACCOUNT, "Dastan Test"), (TARGET, "Amina Traveler")]:
        data = {"username": username, "full_name": full_name,
                "email": f"{username}@example.test", "password": PASSWORD}
        req = Request(f"{BASE}/api/v1/auth/register", json.dumps(data).encode(),
                      headers={"Content-Type": "application/json"})
        try:
            with urlopen(req, timeout=15) as response:
                assert response.status == 201
        except HTTPError as error:
            if error.code != 409:
                raise


def sign_in(driver, wait):
    """Only fixture creation uses the API. Login always uses the browser."""
    driver.get(f"{BASE}/login")
    email = wait.until(EC.visibility_of_element_located((By.ID, "email")))
    email.send_keys(f"{ACCOUNT}@example.test")
    driver.find_element(By.ID, "password").send_keys(PASSWORD)
    driver.find_element(By.CSS_SELECTOR, "form button[type='submit']").click()
    wait.until(EC.url_to_be(f"{BASE}/"))
    name = wait.until(EC.visibility_of_element_located((
        By.XPATH, f"//aside//p[normalize-space()='@{ACCOUNT}']"
    )))
    assert name.text == f"@{ACCOUNT}"


def test_search_people(driver, wait, capture):
    sign_in(driver, wait)
    driver.find_element(By.CSS_SELECTOR, "aside a[href='/explore']").click()
    search = wait.until(EC.visibility_of_element_located((
        By.CSS_SELECTOR, "main input[placeholder^='Search people']"
    )))
    # Eliminate the initial suggested profiles before checking an actual search.
    missing = "bd_a2_none_762901"
    search.send_keys(missing)
    empty = wait.until(EC.visibility_of_element_located((
        By.XPATH, "//main//p[starts-with(normalize-space(), 'No people found for')]"
    )))
    assert missing in empty.text
    capture("No results for an unknown username")

    search.clear()
    search.send_keys(TARGET)
    result = wait.until(EC.element_to_be_clickable((
        By.XPATH, f"//main//div[p[normalize-space()='@{TARGET}']]/a"
    )))
    assert result.text == "Amina Traveler"
    profile_url = result.get_attribute("href")
    assert profile_url.startswith(f"{BASE}/profile/")
    capture("Search result for the target user")
    result.click()
    wait.until(EC.url_to_be(profile_url))
    heading = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, "main h1")))
    assert heading.text == "Amina Traveler"
    assert f"@{TARGET}" in driver.find_element(By.TAG_NAME, "main").text
    capture("Profile opened from the search result")


def test_login_logout(driver, wait, capture):
    sign_in(driver, wait)
    driver.find_element(By.CSS_SELECTOR, "aside a[href='/profile']").click()
    heading = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, "main h1")))
    assert heading.text == "Dastan Test"
    capture("Signed in to the correct profile")

    driver.find_element(By.CSS_SELECTOR, "aside button[title='Logout']").click()
    wait.until(EC.url_to_be(f"{BASE}/login"))
    wait.until(EC.visibility_of_element_located((By.ID, "email")))
    driver.get(f"{BASE}/profile")
    wait.until(EC.url_to_be(f"{BASE}/login"))
    login = wait.until(EC.visibility_of_element_located((By.ID, "password")))
    assert login.is_displayed()
    assert not driver.find_elements(By.CSS_SELECTOR, "aside button[title='Logout']")
    capture("Protected profile redirects to sign in after logout")
