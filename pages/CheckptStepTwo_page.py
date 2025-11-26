from selenium.webdriver.common.by import By
from pages.base_page import  BasePage
class CheckptTwo(BasePage):
    FINISH_BUTTON = (By.ID, "finish")
    CANCEL_BUTTON = (By.ID, "cancel")
    ITEM_TOTAL = (By.CLASS_NAME, "summary_subtotal_label")
    TAX = (By.CLASS_NAME, "summary_tax_label")
    TOTAL = (By.CLASS_NAME, "summary_total_label")
    def __init__(self, driver):
        super().__init__(driver)
    def get_item_total(self):
       return self.get_text(self.ITEM_TOTAL)
    def get_Tax(self):
       return self.get_text(self.TAX)

    def get_total(self):
        return self.get_text(self.TOTAL)

    def finish_order(self):
        self.click(self.FINISH_BUTTON)

    def cancel_order(self):
        self.click(self.CANCEL_BUTTON)