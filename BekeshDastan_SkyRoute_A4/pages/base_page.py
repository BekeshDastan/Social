from selenium.webdriver import Edge
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select, WebDriverWait


class BasePage:
    """Common browser operations. Each page uses the same driver session."""

    def __init__(self, driver: Edge):
        self.driver = driver
        self.wait = WebDriverWait(driver, 20)

    @property
    def title(self) -> str:
        return self.driver.title

    def visible(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    def click(self, locator):
        self.wait.until(EC.element_to_be_clickable(locator)).click()

    def select_text(self, locator, text: str):
        Select(self.visible(locator)).select_by_visible_text(text)

    def replace_text(self, locator, value: str):
        field = self.visible(locator)
        field.clear()
        field.send_keys(value)
