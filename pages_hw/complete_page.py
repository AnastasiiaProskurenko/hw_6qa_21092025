import os
from selenium.webdriver.common.by import By
from dotenv import load_dotenv

# Загружаем переменные окружения из .env файла
load_dotenv()


class CompletePage:

    CHECK_ORDER_SUCCESS= (By.XPATH, "//h2[text()='Thank you for your order!']")
    BACK_HOME=(By.XPATH, '//*[@id="back-to-products"]')

    def __init__(self, driver):
        self.driver = driver

    def get_current_url(self):
        return self.driver.current_url

    def check_order_success(self):
        return self.driver.find_element(*self.CHECK_ORDER_SUCCESS).is_displayed

    def click_back_home(self):
        self.driver.find_element(*self.BACK_HOME).click()