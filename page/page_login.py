import page
from base.base import Base

class PageLogin(Base):

    # 点击登录页面
    def page_click_login(self):
        self.base_click(page.login_link)

    # 输入用户名
    def page_input_username(self,username):
        self.base_input(page.login_username, username)

    # 点击发送验证码按钮
    def page_click_code_btn(self):
        self.base_click(page.login_verify_code_btn)

    # 输入验证码
    def page_input_verify_code(self, code):
        self.base_input(page.login_verify_code, code)

    # 点击已阅读条款
    def page_click_read_btn(self):
        self.base_click(page.login_read_btn)

    # 点击登录按钮
    def page_click_login_btn(self):
        self.base_click(page.login_btn)

    def page_get_shot(self):
        self.base_get_shot()

    # 组合业务方法
    def page_login(self, username,code):
        self.page_click_login()
        self.page_input_username(username)
        self.page_click_code_btn()
        self.page_input_verify_code(code)
        self.page_click_read_btn()
        self.page_click_login_btn()