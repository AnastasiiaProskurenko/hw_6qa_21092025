import os
from selenium.webdriver.common.by import By
from dotenv import load_dotenv

load_dotenv()

class LoginPage:
    USERNAME_INPUT=(By.ID,"user-name")
    PASSWORD_INPUT= (By.ID, "password")
    LOGIN_BUTTON=(By.ID, "login-button")

    def __init__(self,driver):
        self.driver = driver

    def set_username(self):
        self.driver.find_element(*self.USERNAME_INPUT).send_keys(os.getenv("T_USERNAME"))

    def set_password(self):
        self.driver.find_element(*self.PASSWORD_INPUT).send_keys(os.getenv("T_PASSWORD"))

    def click_login(self):
        self.driver.find_element(*self.LOGIN_BUTTON).click()

    def get_current_url(self):
        return self.driver.current_url



