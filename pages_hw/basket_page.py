from selenium.webdriver.common.by import By


class BasketPage:
    CHECKOUT_BUTTON = (By.XPATH, '//*[@id="checkout"]')

    def __init__(self, driver):
        self.driver = driver


    def click_checkout(self):
        self.driver.find_element(*self.CHECKOUT_BUTTON).click()

    def get_current_url(self):
        return self.driver.current_url