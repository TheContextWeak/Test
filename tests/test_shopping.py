import time, random
from selenium.webdriver.support import expected_conditions as EC
import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from pages.Cart_page import CartPage
from pages.CheckptCom_page import CompletePage
from pages.CheckptStepOne_page import CheckoutPage
from pages.CheckptStepTwo_page import CheckptTwo
from pages.home_page import HomePage
from pages.login_page import LoginPage
def random_wait():
    time.sleep(random.randint(3, 5))
class TestShopping:
    @pytest.fixture(scope="function")
    def setup(self):
        self.driver=webdriver.Edge()
        self.driver.maximize_window()
        self.login_page=LoginPage(self.driver)
        self.Home_page=HomePage(self.driver)
        self.Cart_page=CartPage(self.driver)
        self.Check_page=CheckoutPage(self.driver)
        self.CheckT_page=CheckptTwo(self.driver)
        self.Complete_page=CompletePage(self.driver)
        self.login_page.open_url("https://www.saucedemo.com/")
        self.login_page.login("standard_user","secret_sauce")
        assert "inventory.html" in self.driver.current_url
        yield
        self.driver.quit()


    def test_complet_shopping(self, setup):

      product_name=self.Home_page.add_product(0)
      print(f"Added product: {product_name}")
      random_wait()
      wait = WebDriverWait(self.driver, 10)
      wait.until(EC.text_to_be_present_in_element((By.CLASS_NAME, "shopping_cart_badge"), "1"))
      self.Home_page.click_cart()
      random_wait()
      cartnum = self.Cart_page.get_cartnum()
      assert cartnum>0,"购物车中应该有至少一个商品"
      print(f"购物车中有 {cartnum} 个商品")
      random_wait()
      if cartnum==0:
          print("购物车数量为0，尝试直接进入购物车页面检查")
          self.Home_page.click_cart()
          newcont=self.Cart_page.get_cartnum()
          print(f"购物车中的商品数量: {newcont}")
          if newcont>0:
              print("购物车中有商品，继续测试流程")
          else:
              pytest.fail("购物车中没有商品，商品添加失败")
      else:
          assert cartnum  > 0, "购物车中应该有至少一个商品"
          print(f"购物车中有 {cartnum} 个商品")
      self.Cart_page.click_check()
      random_wait()
      assert "checkout-step-one.html" in self.driver.current_url
      self.Check_page.input_code("筱","天","369")
      random_wait()
      self.Check_page.clickContinue1()
      random_wait()
      assert "checkout-step-two.html" in self.driver.current_url
      itemtotal=self.CheckT_page.get_item_total()
      tax=self.CheckT_page.get_Tax()
      total=self.CheckT_page.get_total()
      print(f"商品总价: {itemtotal}")
      print(f"税费: {tax}")
      print(f"订单总价: {total}")
      random_wait()
      self.CheckT_page.finish_order()
      random_wait()
      assert "checkout-complete.html" in self.driver.current_url
      complete_header=self.Complete_page.get_complete_header()
      complete_text=self.Complete_page.get_complete_text()
      assert "Thank you for your order!" in complete_header
      self.Complete_page.back_to_home()
      random_wait()
      assert "inventory.html" in self.driver.current_url
      print("完整的购物流程测试通过!")