from selenium.webdriver.common.by import By

from .base_page import BasePage
from .flights_page import FlightsPage


class HomePage(BasePage):
    URL = "https://blazedemo.com/"
    ORIGIN = (By.NAME, "fromPort")
    DESTINATION = (By.NAME, "toPort")
    FIND = (By.CSS_SELECTOR, "input[value='Find Flights']")

    def open(self) -> "HomePage":
        self.driver.get(self.URL)
        self.visible(self.ORIGIN)
        return self

    def select_route(self, origin: str, destination: str):
        self.select_text(self.ORIGIN, origin)
        self.select_text(self.DESTINATION, destination)

    def find_flights(self) -> FlightsPage:
        self.click(self.FIND)
        return FlightsPage(self.driver)
