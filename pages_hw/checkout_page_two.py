import os
from selenium.webdriver.common.by import By
from dotenv import load_dotenv

# Загружаем переменные окружения из .env файла
load_dotenv()


class CheckoutPageTwo:

    TOTAL_SUMM = (By.CSS_SELECTOR, "div[data-test='total-label']")
    FINISH_BUTTON = (By.XPATH, '//*[@id="finish"]')
    CHECK_ORDER_SUCCESS= (By.CSS_SELECTOR, "//h2[text()='Thank you for your order!']")

    def __init__(self, driver):
        self.driver = driver

    def get_total_summ(self):
        return self.driver.find_element(*self.TOTAL_SUMM).text

    def click_finish(self):
        self.driver.find_element(*self.FINISH_BUTTON).click()

    def get_current_url(self):
        return self.driver.current_url
