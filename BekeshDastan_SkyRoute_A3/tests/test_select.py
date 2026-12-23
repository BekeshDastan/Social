"""TC05 exercises both native dropdowns without booking a flight."""
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select, WebDriverWait


def test_05_select_route(driver, capture):
    driver.get("https://blazedemo.com/")
    wait = WebDriverWait(driver, 15)
    origin = Select(wait.until(EC.element_to_be_clickable((By.NAME, "fromPort"))))
    destination = Select(driver.find_element(By.NAME, "toPort"))

    # Check an index-based choice, then change the route using text and value.
    origin.select_by_index(1)
    assert origin.first_selected_option == origin.options[1]
    print(f"Origin at index 1: {origin.first_selected_option.text}")
    origin.select_by_visible_text("Boston")
    destination.select_by_value("London")
    assert origin.first_selected_option.text == "Boston"
    assert destination.first_selected_option.text == "London"
    capture("Boston and London selected in native dropdowns")

    driver.find_element(By.CSS_SELECTOR, "input[value='Find Flights']").click()
    heading = wait.until(EC.visibility_of_element_located((By.TAG_NAME, "h3")))
    assert "Flights from Boston to London" in heading.text
    rows = wait.until(EC.visibility_of_all_elements_located(
        (By.CSS_SELECTOR, "table tbody tr")))
    assert rows and all(row.find_elements(By.CSS_SELECTOR, "input[type='submit']") for row in rows)
    print(f"Flight rows: {len(rows)}")
    capture("Results match the selected route")
