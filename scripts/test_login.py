import json
import os

import parameterized
import pytest
from selenium.webdriver.support.wait import WebDriverWait

import page
from page.page_login import PageLogin
from base.get_driver import GetDriver

def get_data():
    # 获取项目根目录（假设当前文件在项目的子目录中）
    root_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    # 拼接到 data/login_data.json
    json_path = os.path.join(root_dir, "data", "login.json")
    with open(json_path, "r", encoding="utf-8") as f:
        data_dict = json.load(f)
        # 遍历外层字典的 value，生成 pytest 参数格式
        return [(v["username"], v["code"]) for v in data_dict.values()]


class TestLogin:
    @classmethod
    def setup_class(cls):
        cls.driver = GetDriver().get_driver()
        # 实例化，获取页面对象
        cls.login = PageLogin(cls.driver)

    @classmethod
    def teardown_class(cls):
        GetDriver.quit_driver()

    @classmethod
    @pytest.mark.parametrize("username,code", get_data())
    def test_login(cls,username,code):
        # 调用登录方法
        cls.login.page_login(username,code)
        # 断言
        try:
            WebDriverWait(cls.login.driver, 10).until(lambda d: "index.html" in d.current_url)
            assert "index.html" in cls.login.driver.current_url, "登录失败：未跳转到首页"
        except AssertionError:
            cls.login.page_get_shot()

