from selenium.webdriver.common.by import By
from pages.base_page import  BasePage
class CheckoutPage(BasePage):
    Fristname=(By.ID,"first-name")
    LastName=(By.ID,"last-name")
    PostalCode=(By.ID,"postal-code")
    CancelButton=(By.ID,"cancel")
    Continue1Button=(By.ID,"continue")
    def __init__(self,driver):
        super().__init__(driver)
    def clickCancel(self):
        self.click(self.CancelButton)
    def clickContinue1(self):
        self.click(self.Continue1Button)
    def input_code(self,fristname,lastname,postalcode):
        self.input_text(self.Fristname,fristname)
        self.input_text(self.LastName, lastname)
        self.input_text(self.PostalCode, postalcode)

