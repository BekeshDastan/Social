from selenium.webdriver.common.by import By

from .base_page import BasePage


class ConfirmationPage(BasePage):
    HEADING = (By.TAG_NAME, "h1")
    ID_CELL = (By.XPATH, "//td[normalize-space()='Id']/following-sibling::td[1]")

    @property
    def heading(self) -> str:
        return self.visible(self.HEADING).text

    @property
    def reservation_id(self) -> str:
        return self.visible(self.ID_CELL).text.strip()
