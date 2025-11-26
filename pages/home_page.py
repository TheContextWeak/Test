from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import  BasePage
class HomePage(BasePage):
    Title=(By.CLASS_NAME,"title")
    pnme=(By.CLASS_NAME,"inventory_item_name")
    addButt=(By.XPATH,"//button[contains(text(),'Add to cart')]")
    aherf=(By.CLASS_NAME,"shopping_cart_link")
    cartxs=(By.CLASS_NAME,"shopping_cart_badge")
    def __init__(self,driver):
        super().__init__(driver)
    def get_title(self):
        self.get_title(self.Title)
    def get_proudct(self):
        return  len(self.find_elements(self.pnme))
    def add_product(self,index=0):
        products=self.find_elements(self.pnme)
        product_name=products[index].text
        add_button=self.find_elements(self.addButt)
        add_button[index].click()
        return  product_name
    def get_cartNum(self):
        wait = WebDriverWait(self.driver, 5)
        badge = wait.until(
            EC.visibility_of_element_located(self.cartxs)
        )
        return int(badge.text)
    def click_cart(self):
        self.click(self.aherf)