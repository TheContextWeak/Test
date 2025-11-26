from selenium.webdriver.common.by import By
from pages.base_page import  BasePage
class CartPage(BasePage):
    oneProdct=(By.CLASS_NAME,"cart_item")
    CheckButton=(By.ID,"checkout")
    ContinueButton=(By.ID,"continue-shopping")
    def __init__(self,driver):
        super().__init__(driver)
    def click_check(self):
     self.click(self.CheckButton)
    def click_conitue(self):
        self.click(self.ContinueButton)
    def get_cartnum(self):

        return len(self.find_elements(self.oneProdct))
    def get_cartname(self):
        items=self.find_elements(self.oneProdct)
        item_names=[]
        for item in items:
            name_element = item.find_element(By.CLASS_NAME, "inventory_item_name")
            item_names.append(name_element.text)
        return item_names