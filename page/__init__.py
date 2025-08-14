from selenium.webdriver.common.by import By

url = "http://localhost:8080"

login_link = By.XPATH, "/html/body/div/div[4]/div[5]/div[1]/i"
login_username = By.CSS_SELECTOR, "[placeholder = '请输入手机号']"
login_verify_code = By.CSS_SELECTOR, "[placeholder = '请输入验证码']"
login_verify_code_btn = By.XPATH, "//*[text()='发送验证码']"
login_btn = By.XPATH, "//*[text()='登录']"
login_read_btn = By.XPATH, "/html/body/div/div/div[2]/div[2]/div[1]/input"