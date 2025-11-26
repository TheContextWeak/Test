import pytest
from  selenium import  webdriver
from  pages.login_page import LoginPage

class TestLogin:
    @pytest.fixture(scope="function")
    def setup(self):
        self.driver=webdriver.Edge()
        self.driver.maximize_window()
        self.login_page=LoginPage(self.driver)
        yield
        self.driver.quit()
    def test_login_su(self,setup):
        self.login_page.open_url("https://www.saucedemo.com/")
        self.login_page.login("standard_user","secret_sauce")
        assert "inventory.html" in self.driver.current_url
        print("登录成功,测试通过")
    # def test_login_fa(self,setup):
    #     self.login_page.open_url("https://www.saucedemo.com/")
    #     self.login_page.login("user-name", "password")
    #     assert "inventory.html" in self.driver.current_url
    #     print("登录失败,测试通过")