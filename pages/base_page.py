import logging
"""
调试与排查：当测试失败时，详细的日志能让你清晰地看到测试执行到哪一步、发生了什么、页面上有什么元素、得到了什么响应，
而不是一个干巴巴的 AssertionError。这是排查问题的第一手资料。
监控测试执行：即使测试成功，日志也能让你了解测试的完整流程。
生成报告：结构化的日志可以很容易地被解析并集成到测试报告中。"""
from selenium.webdriver.common.action_chains import ActionChains
"""个用于模拟复杂用户交互的类，比如鼠标悬停、拖放、右键点击、按住某个键等组合操作。"""
from selenium.webdriver.common.keys import Keys
"""一个类，提供了键盘上所有特殊键的常量，如 RETURN（回车）、ESCAPE（退出）、CONTROL（Ctrl）、ARROW_DOWN（向下箭头）等。"""
from selenium.webdriver.support.ui import WebDriverWait
"""WebDriverWait：一个等待类，它会周期性地（默认每0.5秒）检查某个条件是否成立，直到条件成立（返回True）或超时（抛出异常）。"""
from selenium.webdriver.support import expected_conditions as EC
"""一个包含大量预期条件的模块。这些是预定义好的函数，用来判断等待的目标状态，如“元素可见”、“元素可点击”、“页面标题包含某文字”等。"""
from selenium.common.exceptions import TimeoutException, NoSuchElementException

"""当 WebDriverWait 在指定时间内未等到条件满足时抛出的异常。"""
class BasePage:
    def __init__(self,driver):#构造函数
        self.driver=driver
        self.timeout = 10 #默认等待超时时间（秒）
    def open_url(self,url):#查找单个元素（使用显式等待）
        self.driver.get(url)
    def find_element(self,locator,timeout=None):
# locator元素定位器的意思等同于 driver.find_element(By.方法,"值")
# 若为 None（默认），则使用类中预先设置的 self.timeout（通常在 __init__ 中定义，如 self.timeout = 10）。
         if timeout is None:
           timeout=self.timeout
         try:
             wait=WebDriverWait(self.driver,timeout)
             return  wait.until(EC.presence_of_element_located(locator))
         except TimeoutException:
             raise

    def find_elements(self, locator):
        """
        查找多个元素
        Args:
            locator (tuple): 元素定位器，格式为(By.策略, 定位值)
        Returns:
            list: 找到的页面元素列表，如果未找到则返回空列表
            """
        try:
            return self.driver.find_elements(*locator)
        except NoSuchElementException:
            return[]
    def click(self,locator,timeout=None):
        if timeout is None:
          timeout=self.timeout
          try:
           wait=WebDriverWait(self.driver,timeout)
           element=wait.until(EC.presence_of_element_located(locator))
           element.click()
          except TimeoutException:
              print(f"元素不可点击: {locator}")
              raise
    def input_text(self,locator,text,timeout=None):
            try:
               element=self.find_element(locator,timeout)
               element.clear()
               element.send_keys(text)
            except Exception as e:
                print(f"输入文本失败: {locator}, 错误: {str(e)}")
                raise

    def  get_text(self,locator,timeout=None):
            try:
                element=self.find_element(locator,timeout)
                text=element.text
                return  text
            except Exception as e:
                print(f"获取文本失败: {locator}, 错误: {str(e)}")
                raise
    def get_page_title(self):
        """获取页面标题"""
        title = self.driver.title
        print(f"页面标题: {title}")
        return title

    def is_element_visible(self, locator, timeout=10):
        """
        检查元素是否可见

        Args:
            locator (tuple): 元素定位器
            timeout (int): 等待超时时间，默认为10秒

        Returns:
            bool: 如果元素在超时时间内可见返回True，否则返回False
        """
        try:
            WebDriverWait(self.driver, timeout).until(
                EC.visibility_of_element_located(locator)
            )
            return True
        except TimeoutException:
            return False