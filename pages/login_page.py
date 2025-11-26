# 登录页面
from selenium.webdriver.common.by import By
from pages.base_page import  BasePage


class LoginPage(BasePage):
    Username = (By.ID, "user-name")
    Pass = (By.ID, "password")
    Butt = (By.ID, "login-button")

    def __init__(self, driver):
        super().__init__(driver)

    def login(self,username,password):
        self.input_text(self.Username,username)
        self.input_text(self.Pass,password)
        self.click(self.Butt)
