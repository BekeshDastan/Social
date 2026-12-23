from selenium.webdriver.common.by import By

from .base_page import BasePage
from .purchase_page import PurchasePage


class FlightsPage(BasePage):
    HEADING = (By.TAG_NAME, "h3")
    FIRST_FLIGHT = (By.XPATH, "//table/tbody/tr[1]//input[@value='Choose This Flight']")

    @property
    def route_heading(self) -> str:
        return self.visible(self.HEADING).text

    def choose_first_flight(self) -> PurchasePage:
        self.click(self.FIRST_FLIGHT)
        return PurchasePage(self.driver)
