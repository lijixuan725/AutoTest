from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait



class Base:
    # 初始化
    def __init__(self,driver):
        self.driver = driver
    # 查找元素方法
    def base_find_element(self,loc, timeout = 30, poll = 0.5):
        return WebDriverWait(self.driver, timeout, poll).until(lambda d: d.find_element(*loc))

    # 点击
    def base_click(self,loc):
        self.base_find_element(loc).click()

    # 输入
    def base_input(self, loc, value):
        element = self.base_find_element(loc)
        element.clear()
        element.send_keys(value)
    # 获取文本
    def base_get_text(self, loc):
        return self.base_find_element(loc).text

    # 截图
    def base_get_shot(self):
        self.driver.get_screenshot_as_file("../image/error.png")
        pass