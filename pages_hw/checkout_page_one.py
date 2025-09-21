import os
from selenium.webdriver.common.by import By
from dotenv import load_dotenv

load_dotenv()


class CheckoutPageOne:

    FIRST_NAME_INPUT=(By.XPATH, '//*[@id="first-name"]')
    LAST_NAME_INPUT=(By.XPATH, '//*[@id="last-name"]')
    POSTAL_CODE_INPUT=(By.XPATH, '//*[@id="postal-code"]')
    CONTINUE_BUTTON= (By.XPATH, '//*[@id="continue"]')

    def __init__(self, driver):
        self.driver = driver

    def set_first_name(self):
        self.driver.find_element(*self.FIRST_NAME_INPUT).send_keys(os.getenv("FIRST_NAME"))

    def set_last_name(self):
        self.driver.find_element(*self.LAST_NAME_INPUT).send_keys(os.getenv("LAST_NAME"))

    def set_postal_code(self):
        self.driver.find_element(*self.POSTAL_CODE_INPUT).send_keys(os.getenv("POSTAL_CODE"))

    def click_continue(self):
        self.driver.find_element(*self.CONTINUE_BUTTON).click()

    def get_current_url(self):
        return self.driver.current_url