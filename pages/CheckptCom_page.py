from selenium.webdriver.common.by import By
from pages.base_page import BasePage
class CompletePage(BasePage):
    COMPLETE_HEADER = (By.CLASS_NAME, "complete-header")
    COMPLETE_TEXT = (By.CLASS_NAME, "complete-text")
    BACK_HOME_BUTTON = (By.ID, "back-to-products")
    def __init__(self,driver):
        super().__init__(driver)


    def get_complete_header(self):
        return self.get_text(self.COMPLETE_HEADER)
    def get_complete_text(self):
            return self.get_text(self.COMPLETE_TEXT)
    def back_to_home(self):
            self.click(self.BACK_HOME_BUTTON)