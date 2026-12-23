from dataclasses import dataclass

from selenium.webdriver.common.by import By

from .base_page import BasePage
from .confirmation_page import ConfirmationPage


@dataclass(frozen=True)
class BookingDetails:
    passenger: str
    address: str
    city: str
    state: str
    zip_code: str
    card_type: str
    card_number: str
    month: str
    year: str
    cardholder: str


class PurchasePage(BasePage):
    NAME = (By.ID, "inputName")
    ADDRESS = (By.ID, "address")
    CITY = (By.ID, "city")
    STATE = (By.ID, "state")
    ZIP_CODE = (By.ID, "zipCode")
    CARD_TYPE = (By.ID, "cardType")
    CARD_NUMBER = (By.ID, "creditCardNumber")
    MONTH = (By.ID, "creditCardMonth")
    YEAR = (By.ID, "creditCardYear")
    CARDHOLDER = (By.ID, "nameOnCard")
    PURCHASE = (By.CSS_SELECTOR, "input[value='Purchase Flight']")

    def fill_details(self, details: BookingDetails):
        self.replace_text(self.NAME, details.passenger)
        self.replace_text(self.ADDRESS, details.address)
        self.replace_text(self.CITY, details.city)
        self.replace_text(self.STATE, details.state)
        self.replace_text(self.ZIP_CODE, details.zip_code)
        self.select_text(self.CARD_TYPE, details.card_type)
        self.replace_text(self.CARD_NUMBER, details.card_number)
        self.replace_text(self.MONTH, details.month)
        self.replace_text(self.YEAR, details.year)
        self.replace_text(self.CARDHOLDER, details.cardholder)

    @property
    def passenger_name(self) -> str:
        return self.visible(self.NAME).get_property("value")

    def purchase(self) -> ConfirmationPage:
        self.click(self.PURCHASE)
        return ConfirmationPage(self.driver)
