import  pytest
from selenium import webdriver
from selenium.webdriver.edge.service import Service
from selenium.webdriver.edge.options import Options
@pytest.fixture(scope="function")
def driver(request):
  driver_path = "D:\Python\msedgedriver.exe"
  service=Service(executable_path=driver_path)
  driver=webdriver.Edge(service=service)
  driver.maximize_window()
  request.cls.driver=driver
  # 将driver传递给测试用例
  #request 是 pytest fixtures 中的一个特殊参数，用于获取当前测试的上下文信息（如测试函数、测试类、参数等）。
#request.cls 表示当前测试用例所在的测试类（仅当测试用例是类方法时有效）。
  yield driver
  driver.quit()
