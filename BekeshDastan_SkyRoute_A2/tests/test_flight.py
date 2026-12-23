"""TC03 • Complete a simulated booking on BlazeDemo."""

from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select


def test_book_flight(driver, wait, capture):
    driver.get("https://blazedemo.com/")
    wait.until(EC.title_is("BlazeDemo"))
    origin, destination = "Boston", "London"
    Select(driver.find_element(By.NAME, "fromPort")).select_by_visible_text(origin)
    Select(driver.find_element(By.NAME, "toPort")).select_by_visible_text(destination)
    driver.find_element(By.CSS_SELECTOR, "input[value='Find Flights']").click()

    route = wait.until(EC.visibility_of_element_located((By.TAG_NAME, "h3")))
    assert f"Flights from {origin} to {destination}" in route.text
    choose = wait.until(EC.element_to_be_clickable((
        By.XPATH, "//table//tr[1]//input[@value='Choose This Flight']"
    )))
    capture("Available flights from Boston to London")
    choose.click()

    # These are fictitious values only for the training application.
    wait.until(EC.visibility_of_element_located((By.ID, "inputName")))
    fields = {
        "inputName": "Demo Passenger",
        "address": "10 Example Street",
        "city": "Boston",
        "state": "MA",
        "zipCode": "02108",
        "creditCardNumber": "0000000000000000",
        "creditCardMonth": "12",
        "creditCardYear": "2032",
        "nameOnCard": "Demo Passenger",
    }
    Select(driver.find_element(By.ID, "cardType")).select_by_visible_text("Visa")
    for field_id, value in fields.items():
        field = driver.find_element(By.ID, field_id)
        field.clear()
        field.send_keys(value)
    driver.find_element(By.CSS_SELECTOR, "input[value='Purchase Flight']").click()

    # Title checkpoint on the final page, followed by two content checks.
    wait.until(EC.title_is("BlazeDemo Confirmation"))
    assert driver.title == "BlazeDemo Confirmation"
    assert driver.find_element(By.TAG_NAME, "h1").text == "Thank you for your purchase today!"
    booking_id = driver.find_element(
        By.XPATH, "//td[normalize-space()='Id']/following-sibling::td[1]"
    ).text.strip()
    assert booking_id, "The confirmation must include a reservation ID"
    print(f"Reservation ID: {booking_id}")
    capture("Reservation confirmation and ID")
